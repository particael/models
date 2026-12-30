"""Classification of conjugate-vertex deviations.

Every pair whose deviation is at or above the threshold is examined further and labelled. Labels carry a kind:
  inconsistency  - the model file is not hermitian in a way that is not explained by a convention;
  convention     - the deviation is explained by a convention or a representation choice (reported as a note);
  undetermined   - the tool cannot decide (structures it has not been calibrated on).
"""
import ast
import re

from . import algebra as A
from .conjugate import THRESHOLD, PairEval
from .model import Point
from .structures import structure_names, momentum_legs

IMAG_NAME = re.compile(r"(^|_)[Ii]m(?=[A-Z0-9_]|$)|Im$|[Ii]mag")
FAMILY_RX = re.compile(r"^([A-Za-z_][A-Za-z_0-9]*?)(\d)x?(\d)$")

CLASS_TEXT = {
    "missing-conjugate-vertex": ("inconsistency", "The vertex has no conjugate partner in the model, although its tensor "
                                 "is non-zero. A hermitian Lagrangian contains both the term and its conjugate."),
    "coupling-phase": ("inconsistency", "The pair is consistent after multiplying the couplings by i: the coupling has "
                       "the wrong phase (a factor i is missing or extra), so the term is anti-hermitian."),
    "chirality": ("inconsistency", "The pair is consistent after exchanging P_L and P_R on one side. Hermitian "
                  "conjugation keeps the projector of gamma^mu P structures but exchanges it for scalar and sigma^munu "
                  "structures; here the conjugate vertex carries the wrong chirality (or one chirality is missing)."),
    "flavour-matrix": ("inconsistency", "The couplings use elements of a flavour matrix in a way that is consistent "
                       "only if that matrix were hermitian (X_ji used where conj(X_ij) is needed), or an element lacks "
                       "its complex conjugation."),
    "non-hermitian-structure": ("inconsistency", "The pair does not satisfy the conjugation relation and no simple "
                                "repair (phase, chirality, flavour matrix) explains it; read the per-term table."),
    "default-inputs": ("inconsistency", "At the model's default point, parameters declared real come out complex: the "
                       "default inputs violate a relation the model assumes. The listed couplings depend on them."),
    "phase-dependent": ("inconsistency", "Consistent at the default point but not once a phase or a parameter that is "
                        "zero by default is switched on; the deviation is caused by the listed parameters, which are "
                        "genuine inputs of the model."),
    "complex-input": ("convention", "The deviation disappears when explicit imaginary-part inputs are set to zero. A "
                      "complex coupling built from such an input (for example an absorptive part of a form factor) "
                      "is usually intended; check that it is."),
    "input-relation": ("convention", "Only at generic points that violate a relation among the inputs which the model "
                       "assumes (a quantity treated as real, or an input matrix assumed symmetric or hermitian). At "
                       "points that respect it the pair is consistent."),
    "one-sided-derivative": ("convention", "A derivative acts on one leg of a particle-antiparticle pair only: the "
                             "operator is written without its hermitian conjugate. The pair becomes consistent when "
                             "the derivative acts symmetrically. If the source writes the operator this way, the file is "
                             "faithful to it; for equal-mass on-shell pairs coupled to a conserved current the "
                             "anti-hermitian part vanishes. Compare with the source."),
    "uncalibrated-structure": ("undetermined", "The vertex contains structures the tool has not been calibrated on "
                               "(spin-3/2 or spin-2 legs, four vector legs with an epsilon tensor, or momentum-dependent "
                               "structures with a Majorana fermion, where on-shell equivalent forms are possible)."),
}


def _imag_input(p):
    return str(getattr(p, "lhablock", "")).upper().startswith("IM") or bool(IMAG_NAME.search(p.name))


def _point_from(model, label, overrides, kind="general"):
    ns, viol = model.evaluate(overrides)
    return Point(label, ns, overrides, viol, kind)


def _coupling_tokens(model, cname):
    """[(name, conjugated)] of parameter names appearing directly in a coupling expression."""
    src = model.coupling_expr.get(cname, "")
    out = []
    try:
        tree = ast.parse(src.strip(), mode="eval")
    except SyntaxError:
        return out
    conj_nodes = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("complexconjugate", "conjugate"):
            for a in ast.walk(n):
                if isinstance(a, ast.Name):
                    conj_nodes.add(id(a))
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and n.id in model.param_names:
            out.append((n.id, id(n) in conj_nodes))
    return out


def families(model):
    """Matrix families base -> {(i, j): parameter name}; only bases with at least four members."""
    fam = {}
    for p in model.parameters:
        m = FAMILY_RX.match(p.name)
        if m:
            fam.setdefault(m.group(1), {})[(int(m.group(2)), int(m.group(3)))] = p.name
    return {b: m for b, m in fam.items() if len(m) >= 4}


def _family_of(fams):
    rev = {}
    for b, m in fams.items():
        for ij, n in m.items():
            rev[n] = (b, ij[0], ij[1])
    return rev


# ---------------------------------------------------------------- flavour-matrix construction analysis
def _monomials(src, is_matrix):
    """Expand an expression into [(coef, [(name, conj)])]; None if it has other functions."""
    def ex(n, conj=False):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float, complex)):
            return [(complex(n.value), [])]
        if isinstance(n, ast.Name):
            return [(1, [(n.id, conj)])]
        if isinstance(n, ast.BinOp):
            if isinstance(n.op, (ast.Add, ast.Sub)):
                r = ex(n.right, conj)
                if r is None:
                    return None
                if isinstance(n.op, ast.Sub):
                    r = [(-c, f) for c, f in r]
                left = ex(n.left, conj)
                return None if left is None else left + r
            if isinstance(n.op, ast.Mult):
                a, b = ex(n.left, conj), ex(n.right, conj)
                if a is None or b is None:
                    return None
                return [(c1 * c2, f1 + f2) for c1, f1 in a for c2, f2 in b]
            if isinstance(n.op, ast.Div):
                a, b = ex(n.left, conj), ex(n.right, conj)
                if a is None or b is None:
                    return None
                return [(c, f + [("/", tuple(map(str, b)))]) for c, f in a]
            if isinstance(n.op, ast.Pow) and isinstance(n.right, ast.Constant) and isinstance(n.right.value, int) \
                    and 1 <= n.right.value <= 4:
                r = [(1, [])]
                for _ in range(n.right.value):
                    b = ex(n.left, conj)
                    if b is None:
                        return None
                    r = [(c1 * c2, f1 + f2) for c1, f1 in r for c2, f2 in b]
                return r
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            r = ex(n.operand, conj)
            return None if r is None else [((-c if isinstance(n.op, ast.USub) else c), f) for c, f in r]
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            if n.func.id in ("complexconjugate", "conjugate") and len(n.args) == 1:
                return ex(n.args[0], not conj)
            if n.func.id == "complex" and len(n.args) == 2:
                return [(1j, [])] if ast.unparse(n) == "complex(0, 1)" else None
        if isinstance(n, ast.Attribute):
            return [(1, [(ast.unparse(n), False)])]
        return None
    try:
        return ex(ast.parse(src.strip(), mode="eval").body)
    except SyntaxError:
        return None


def _chains(factors, i, j):
    """All orderings of matrix factors [(base, a, b, conj)] forming a chain i -> j; each chain is a tuple of
    (base, transposed, conj)."""
    out = set()
    n = len(factors)

    def go(cur, used, seq):
        if len(seq) == n:
            if cur == j:
                out.add(tuple(seq))
            return
        for k in range(n):
            if k in used:
                continue
            b, a1, a2, c = factors[k]
            for tr, (frm, to) in ((False, (a1, a2)), (True, (a2, a1))):
                if frm == cur:
                    used.add(k); seq.append((b, tr, c))
                    go(to, used, seq)
                    seq.pop(); used.discard(k)
                    if a1 == a2:
                        break
    go(i, set(), [])
    return out


def _fmt_chain(chain):
    parts = []
    for b, tr, c in chain:
        mark = "^dagger" if (tr and c) else "^T" if tr else "^*" if c else ""
        parts.append(b + mark)
    return " . ".join(parts)


def construction(model, base, members):
    """Identify how an internal matrix family is built from other matrix families."""
    fams = families(model)
    rev = _family_of(fams)
    internal = {p.name: p for p in model.internal}
    common = None
    for (i, j), name in members.items():
        p = internal.get(name)
        if p is None:
            return None
        mons = _monomials(p.value, rev)
        if mons is None:
            return None
        for coef, facs in mons:
            mf = []
            for nm, cj in facs:
                if nm in rev:
                    b, a1, a2 = rev[nm]
                    mf.append((b, a1, a2, cj))
            if len(mf) < 2:
                continue
            ch = _chains(mf, i, j)
            if not ch:
                return None
            common = ch if common is None else common & ch
            if not common:
                return None
    if not common:
        return None
    chain = sorted(common)[0]
    dagger = tuple((b, not tr, not c) for b, tr, c in reversed(chain))
    n = len(chain)
    mirrored = list(chain)
    for k in range(n // 2):
        b, tr, c = chain[n - 1 - k]
        mirrored[k] = (b, not tr, not c)
    return {"pattern": _fmt_chain(chain), "hermitian_by_construction": dagger == chain,
            "hermitian_form": None if dagger == chain else _fmt_chain(tuple(mirrored))}


def family_residual(model, base, members, pt):
    vals = {}
    for ij, n in members.items():
        try:
            vals[ij] = complex(pt.ns[n])
        except Exception:
            return None
    scale = max((abs(v) for v in vals.values()), default=0.0)
    if scale == 0:
        return None
    bad = []
    worst = 0.0
    for (i, j), v in vals.items():
        if (j, i) in vals and (i, j) <= (j, i):
            r = abs(v - vals[(j, i)].conjugate()) / scale
            worst = max(worst, r)
            if r > THRESHOLD:
                bad.append("%s%dx%d not real" % (base, i, j) if i == j else
                           "%s%dx%d vs %s%dx%d" % (base, i, j, base, j, i))
    return {"residual": worst, "elements": bad}


def flavour_analysis(model, pair, pt):
    gv, gw = pair["_eval"].gv, pair["_eval"].gw
    fams = families(model)
    rev = _family_of(fams)
    if not rev:
        return None

    def uses(g):
        out = set()
        for v, col, lor, cs in g.terms:
            for cc in cs:
                for nm, cj in _coupling_tokens(model, cc.name):
                    if nm in rev:
                        b, i, j = rev[nm]
                        out.add((b, i, j, cj))
        return out
    uv, uw = uses(gv), uses(gw)
    if not uv and not uw:
        return None
    if pair["_eval"].self_conjugate:
        res = {"transposed": [], "missing_conjugation": [], "families": {},
               "diagonal_use": sorted({"%s%dx%d" % (b, i, j) for b, i, j, cj in uv})}
        for b in sorted({t[0] for t in uv}):
            fr = family_residual(model, b, fams[b], pt)
            if fr and fr["residual"] > THRESHOLD:
                info = {"residual": fr}
                con = construction(model, b, fams[b])
                if con:
                    info["construction"] = con
                res["families"][b] = info
        res["explains"] = bool(res["families"])
        return res if res["families"] else None
    transposed, unconj = [], []
    for b, i, j, cj in uv:
        if i != j and (b, j, i, cj) in uw and (b, i, j, not cj) not in uw:
            transposed.append((b, i, j))
        if (b, i, j, cj) in uw and (b, i, j, not cj) not in uw and (b, j, i, not cj) not in uw:
            unconj.append((b, i, j))
    if not transposed and not unconj:
        return None

    def is_complex(b, i, j):
        try:
            z = complex(pt.ns[fams[b][(i, j)]])
        except Exception:
            return False
        return abs(z.imag) > 1e-12 * max(abs(z), 1e-300)
    unconj = [t for t in unconj if is_complex(*t)]
    if not transposed and not unconj:
        return None
    res = {"transposed": sorted({"%s: %s%dx%d with %s%dx%d" % (b, b, i, j, b, j, i) for b, i, j in transposed}),
           "missing_conjugation": sorted({"%s%dx%d" % (b, i, j) for b, i, j in unconj}), "families": {}}
    explains = bool(unconj)
    harmless = set()
    for b in sorted({t[0] for t in transposed}):
        fr = family_residual(model, b, fams[b], pt)
        if fr is not None and fr["residual"] <= THRESHOLD:
            harmless.add(b)          # used transposed, but hermitian at this point: not a cause
            continue
        info = {"residual": fr}
        if fr and fr["residual"] > THRESHOLD:
            explains = True
        con = construction(model, b, fams[b])
        if con:
            info["construction"] = con
        res["families"][b] = info
    res["transposed"] = [t for t in res["transposed"] if t.split(":")[0] not in harmless]
    res["explains"] = explains
    return res


# ---------------------------------------------------------------- per-pair tests
def _uncalibrated(model, gv, gw):
    why = []
    for g in (gv, gw):
        if any(p.spin in (4, 5) for p in g.parts):
            why.append("spin-3/2 or spin-2 leg")
        nvec = sum(1 for p in g.parts if p.spin == 3)
        if nvec >= 4 and any("Epsilon" in structure_names(t[2]) for t in g.terms):
            why.append("four vector legs with an epsilon tensor")
        majorana = any(p.spin == 2 and getattr(p, "selfconjugate", False) for p in g.parts)
        if majorana and any(momentum_legs(t[2]) and ("Gamma" in structure_names(t[2]) or "Sigma" in structure_names(t[2])
                                                     or "ProjM" in structure_names(t[2]) or "ProjP" in structure_names(t[2])
                                                     or "Identity" in structure_names(t[2])) for t in g.terms):
            why.append("momentum-dependent structure with a Majorana fermion")
    return sorted(set(why))


def _one_sided_legs(model, g):
    """(k, k') leg pairs of a vertex group: k and k' carry a particle and its antiparticle, momentum of k appears in the
    Lorentz structures, momentum of k' never."""
    anti = model.anti
    names = [p.name for p in g.parts]
    legs_with_p = set()
    for v, col, lor, cs in g.terms:
        legs_with_p |= momentum_legs(lor)
    out = []
    for k in range(1, len(names) + 1):
        for kk in range(1, len(names) + 1):
            if k != kk and names[kk - 1] == anti[names[k - 1]] and k in legs_with_p and kk not in legs_with_p:
                out.append((k, kk))
    return out


def _averager(pairs):
    def mod(mom):
        m = [list(r) for r in mom]
        for k, kk in pairs:
            m[k - 1] = [(a + b) / 2 for a, b in zip(mom[k - 1], mom[kk - 1])]
        return m
    return mod


def _one_sided(model, pe, pt):
    """Does acting with the derivative symmetrically on the particle-antiparticle pair make the pair consistent?"""
    lv = _one_sided_legs(model, pe.gv)
    lw = _one_sided_legs(model, pe.gw)
    if not lv and not lw:
        return None
    try:
        r = pe.run([pt], vmod=_averager(lv) if lv else None, wmod=_averager(lw) if lw else None, bound=False)
    except Exception:
        return None
    if r["points"][pt.label]["dev"] < THRESHOLD:
        k, kk = (lv or lw)[0]
        g = pe.gv if lv else pe.gw
        return {"leg": k, "partner_leg": kk, "particle": g.parts[k - 1].name}
    return None


def _term_table(model, pe, pt):
    """Self-conjugate pairs: each term alone and multiplied by i."""
    rows = []
    gv = pe.gv
    cv = pt.couplings(model)
    for ti, (v, col, lor, cs) in enumerate(gv.terms):
        val = sum((cv[c.name] for c in cs if not isinstance(cv[c.name], Exception)), 0j)
        if val == 0:
            continue
        try:
            r = pe.run([pt], vterms={ti}, wterms={ti}, bound=False)
            x = r["points"][pt.label]
            rows.append({"term": ti, "vertex": v.name, "colour": col, "lorentz": lor, "couplings": [c.name for c in cs],
                         "value": _cfmt(val), "deviation_alone": x["dev"], "deviation_times_i": x["anti_dev"]})
        except Exception as e:
            rows.append({"term": ti, "vertex": v.name, "lorentz": lor, "error": repr(e)})
    return rows


def _cfmt(z):
    z = complex(z)
    return "%.6g%+.6gj" % (z.real, z.imag)


def describe_couplings(model, g, pt):
    out = []
    cv = pt.couplings(model) if pt is not None and pt.ns is not None else {}
    for v, col, lor, cs in g.terms:
        for c in cs:
            val = cv.get(c.name)
            out.append({"vertex": v.name, "colour": col, "lorentz": lor, "coupling": c.name,
                        "expression": model.coupling_expr.get(c.name, ""),
                        "value": _cfmt(val) if isinstance(val, complex) else None})
    return out


def classify_structure(model, pair, pt):
    """Label for a pair that deviates at point pt (no input-related explanation)."""
    pe = pair["_eval"]
    info = {}
    x = pair["points"][pt.label]
    fl = flavour_analysis(model, pair, pt)
    if fl and fl.get("explains"):
        info["flavour"] = fl
        return "flavour-matrix", info
    if x["anti_dev"] < THRESHOLD:
        return "coupling-phase", info
    if pe.self_conjugate:
        table = _term_table(model, pe, pt)
        info["terms"] = table
        nonzero = [t for t in table if "deviation_alone" in t]
        bad = [t["term"] for t in nonzero if t["deviation_alone"] >= THRESHOLD and t["deviation_times_i"] < THRESHOLD]
        if bad and len(nonzero) > 1:
            try:
                r = pe.run([pt], vscale={t: 1j for t in bad}, wscale={t: 1j for t in bad}, bound=False)
                if r["points"][pt.label]["dev"] < THRESHOLD:
                    info["note"] = "coupling phase wrong on part of the terms only: " + ", ".join(
                        "%s (%s)" % (t["lorentz"], "/".join(t["couplings"])) for t in nonzero if t["term"] in bad)
                    return "coupling-phase", info
            except Exception:
                pass
    try:
        r = pe.run([pt], parity=True, bound=False)
        if r["points"][pt.label]["dev"] < THRESHOLD:
            return "chirality", info
        r = pe.run([pt], parity=True, vfactor=1j, wfactor=1j, bound=False)
        if r["points"][pt.label]["dev"] < THRESHOLD:
            info["note"] = "consistent after exchanging P_L and P_R and multiplying by i"
            return "chirality", info
    except Exception as e:
        info["parity_test_error"] = repr(e)
    if fl:
        info["flavour"] = fl
        return "flavour-matrix", info
    unc = _uncalibrated(model, pe.gv, pe.gw)
    if unc:
        info["uncalibrated"] = unc
        return "uncalibrated-structure", info
    os_ = _one_sided(model, pe, pt)
    if os_:
        info["one_sided"] = os_
        return "one-sided-derivative", info
    return "non-hermitian-structure", info


def default_point_tests(model, pair, points):
    """Explanations that apply at the default point: default inputs and explicit imaginary inputs."""
    n0 = next(p for p in points if p.label == "N0")
    deps = model.dependencies()
    gv, gw = pair["_eval"].gv, pair["_eval"].gw
    used = set()
    for g in (gv, gw):
        for v, col, lor, cs in g.terms:
            for c in cs:
                used |= set(model.coupling_names_used(c.name))
    if n0.real_violations:
        idir = model._idirect          # internal parameter -> names used directly in its expression
        closure = set(used)
        stack = list(used)
        while stack:
            u = stack.pop()
            for w in idir.get(u, ()):
                if w not in closure:
                    closure.add(w)
                    stack.append(w)
        viol = [n for n in n0.real_violations if n in closure]
        if viol:
            return "default-inputs", {"real_parameters_complex_at_default": viol}
    imag = [p for p in model.external if _imag_input(p) and float(abs(complex(p.value))) != 0.0]
    if imag:
        ext_dep = set()
        for u in used:
            ext_dep |= deps.get(u, set())
        imag = [p for p in imag if p.name in ext_dep]
        if imag:
            pt = _point_from(model, "N0-imag0", {p.name: 0.0 for p in imag}, kind="default")
            try:
                r = pair["_eval"].run([pt], bound=False, fixed_pi=pair["leg_map"])
                if r["points"][pt.label]["dev"] < THRESHOLD:
                    return "complex-input", {"imaginary_inputs": [p.name for p in imag]}
            except Exception:
                pass
    return None, {}


# ---------------------------------------------------------------- general-point-only deviations
def sensitivity(model, pairs, points, max_params=400):
    """Which single external parameter, moved alone from its default to its N1 value, produces each deviation."""
    n1 = next((p for p in points if p.label == "N1" and p.ns is not None), None)
    if n1 is None:
        return None
    params = [p for p in model.external if p.name in n1.external and n1.external[p.name] != p.value]
    if len(params) > max_params:
        return {"skipped": "%d external parameters (limit %d)" % (len(params), max_params)}
    out = {id(r): [] for r in pairs}
    for p in params:
        try:
            pt = _point_from(model, "S", {p.name: n1.external[p.name]})
        except Exception:
            continue
        if pt.real_violations:
            continue
        for r in pairs:
            try:
                res = r["_eval"].run([pt], fixed_pi=r["leg_map"])
            except Exception:
                continue
            x = res["points"]["S"]
            if x["dev"] >= THRESHOLD and not (x["ratio"] is not None and x["ratio"] <= 1e-12):
                out[id(r)].append(p.name)
    return out


def _treated_real(model, p):
    if not str(getattr(p, "lhablock", "")).upper().startswith("IM") or float(abs(complex(p.value))) != 0.0:
        return False
    rx = re.compile(r"(?<![\w.])%s(?![\w])" % re.escape(p.name))
    fed = [q for q in model.internal if q.type == "complex" and rx.search(q.value)]
    if not fed:
        return False
    for q in fed:
        rxa = re.compile(r"(?<![\w.])%s(?![\w])" % re.escape(q.name))
        rxc = re.compile(r"complexconjugate\(\s*%s\s*\)" % re.escape(q.name))
        plain = conj = 0
        for cv in model.coupling_expr.values():
            na = len(rxa.findall(cv))
            nc = len(rxc.findall(cv))
            conj += nc
            plain += na - nc
        if plain and conj:
            return False
    return True


def _matrix_block(p):
    code = getattr(p, "lhacode", None)
    if isinstance(code, (list, tuple)) and len(code) == 2:
        return str(getattr(p, "lhablock", "")).upper(), (int(code[0]), int(code[1]))
    return None


def matrix_relation(model, pair, causes, n1):
    """Do the causing parameters belong to input matrices whose symmetrisation (hermitian projection) removes it?"""
    blocks = {}
    for p in model.external:
        mb = _matrix_block(p)
        if mb:
            blocks.setdefault(mb[0], {})[mb[1]] = p
    ext = {p.name: p for p in model.external}
    used = set()
    for name in causes:
        mb = _matrix_block(ext[name])
        if not mb:
            return False
        used.add(mb[0])
    over = {n: n1.external[n] for n in causes}
    vals = {p.name: over.get(p.name, p.value) for p in model.external}
    for blk in used:
        ents = blocks[blk]
        imag = blk.startswith("IM")
        for (i, j), p in ents.items():
            if (j, i) in ents and (i, j) < (j, i):
                q = ents[(j, i)]
                if imag:
                    a = 0.5 * (vals[p.name] - vals[q.name])
                    over[p.name], over[q.name] = a, -a
                else:
                    m = 0.5 * (vals[p.name] + vals[q.name])
                    over[p.name] = over[q.name] = m
            elif i == j and imag:
                over[p.name] = 0.0
    try:
        pt = _point_from(model, "S", over)
        r = pair["_eval"].run([pt], fixed_pi=pair["leg_map"])
        x = r["points"]["S"]
        return x["dev"] < THRESHOLD or (x["ratio"] is not None and x["ratio"] <= 1e-12)
    except Exception:
        return False


def classify(model, pairs, points, k_info):
    """Turn flagged pairs into labelled items."""
    items = []
    general_only = []
    pt_by = {p.label: p for p in points}
    for r in pairs:
        if r.get("partner") is None:
            if r["deviation_unconstrained"] >= THRESHOLD or r["deviation"] >= THRESHOLD:
                items.append(_item(model, r, "missing-conjugate-vertex", {"points": r["significant_points"]},
                                   pt_by.get("N0")))
            continue
        if r["deviation_unconstrained"] < THRESHOLD:
            continue
        if r["at_default"]:
            n0 = pt_by["N0"]
            label, info = default_point_tests(model, r, points)
            if label is None:
                label, info = classify_structure(model, r, n0)
            items.append(_item(model, r, label, info, n0))
        elif r["deviation"] < THRESHOLD:
            info = {"held_at_zero": sorted(k_info.get("k1_held_at_zero", {})),
                    "hermitian_families": k_info.get("k2_hermitian_families", [])}
            items.append(_item(model, r, "input-relation", info, _worst_point(r, points, ("general",))))
        else:
            general_only.append(r)
    if general_only:
        sens = sensitivity(model, general_only, points)
        n1 = pt_by.get("N1")
        for r in general_only:
            wp = _worst_point(r, points, ("constrained", "general"))
            if sens is None or "skipped" in (sens or {}):
                label, info = classify_structure(model, r, wp)
                info["sensitivity"] = "not run: " + (sens or {}).get("skipped", "no generic point")
                items.append(_item(model, r, "phase-dependent", info, wp, sub=label))
                continue
            causes = sens.get(id(r), [])
            ext = {p.name: p for p in model.external}
            info = {"caused_by": causes}
            if causes and all(_imag_input(ext[c]) and not str(getattr(ext[c], "lhablock", "")).upper().startswith("IM")
                              for c in causes):
                items.append(_item(model, r, "complex-input", dict(info, imaginary_inputs=causes), wp))
                continue
            if causes:
                real_treated = [c for c in causes if _treated_real(model, ext[c])]
                rest = [c for c in causes if c not in real_treated]
                if not rest or matrix_relation(model, r, rest, n1):
                    info["treated_as_real"] = real_treated
                    info["matrix_relation"] = rest
                    items.append(_item(model, r, "input-relation", info, wp))
                    continue
            sub, sinfo = classify_structure(model, r, wp)
            info.update(sinfo)
            if not causes:
                info["note"] = "no single parameter reproduces the deviation"
            items.append(_item(model, r, "phase-dependent", info, wp, sub=sub))
    return aggregate(items)


def aggregate(items):
    """One note per cause for input-relation and complex-input notes (they can be numerous in large models)."""
    out, groups = [], {}
    for it in items:
        if it["class"] not in ("input-relation", "complex-input"):
            out.append(it)
            continue
        d = it.get("details") or {}
        key = (it["class"], tuple(d.get("held_at_zero") or []), tuple(d.get("hermitian_families") or []),
               tuple(sorted(d.get("caused_by") or [])), tuple(sorted(d.get("imaginary_inputs") or [])))
        g = groups.get(key)
        if g is None:
            g = dict(it)
            g["pairs"] = []
            groups[key] = g
            out.append(g)
        g["pairs"].append({"vertices": it["vertices"], "particles": it["particles"], "partner": it.get("partner"),
                           "partner_particles": it.get("partner_particles"), "per_point": it.get("per_point")})
    for g in groups.values():
        g["pair_count"] = len(g["pairs"])
        if g["pair_count"] > 1:
            for k in ("vertices", "particles", "partner", "partner_particles", "per_point", "couplings",
                      "partner_couplings", "floored_points"):
                g.pop(k, None)
            g["deviation"] = None
    return out


def _worst_point(r, points, kinds):
    best, bl = -1.0, None
    for p in points:
        if p.ns is None or p.kind not in kinds or p.label not in r["points"]:
            continue
        if p.label in r.get("floored", {}):
            continue
        d = r["points"][p.label]["dev"]
        if d > best:
            best, bl = d, p
    return bl


def _item(model, r, label, info, pt, sub=None):
    kind, text = CLASS_TEXT[label]
    if label == "phase-dependent" and sub in ("uncalibrated-structure",):
        kind = "undetermined"
    pe = r.get("_eval")
    item = {"class": label, "kind": kind, "explanation": text, "vertices": r["vertices"], "particles": r["particles"],
            "partner": r.get("partner"), "partner_particles": r.get("partner_particles"),
            "self_conjugate": r.get("self_conjugate", False), "deviation": r.get("deviation"),
            "deviation_unconstrained": r.get("deviation_unconstrained"),
            "per_point": {k: round(v["dev"], 12) for k, v in r.get("points", {}).items()} if r.get("points") else
            {k: v for k, v in r.get("missing_scale", {}).items()},
            "floored_points": r.get("floored", {}), "evaluated_at": pt.label if pt is not None else None,
            "details": info}
    if sub:
        item["structure_label"] = sub
        item["structure_explanation"] = CLASS_TEXT[sub][1]
    if pe is not None:
        item["couplings"] = describe_couplings(model, pe.gv, pt)
        item["partner_couplings"] = describe_couplings(model, pe.gw, pt) if not pe.self_conjugate else []
        item["reversed_fermion_order"] = pe.reversed
    else:
        g = None
        try:
            from .structures import VertexGroup
            g = VertexGroup([v for v in model.vertices if v.name in r["vertices"]])
        except Exception:
            pass
        item["couplings"] = describe_couplings(model, g, pt) if g is not None else []
    return item
