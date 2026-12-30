"""Conjugate-vertex consistency (hermiticity of the interaction Lagrangian).

If the Lagrangian is hermitian, every vertex V = [X1 ... Xn] has a conjugate vertex W = [anti(X1) ... anti(Xn)]
(possibly in another order) and the full vertex tensors (coupling x colour x Lorentz, all indices numerical) satisfy

    T_W(pi; p) = - Gamma0 (x) conj( T_V(-p) )

pi maps the k-th leg of V to the leg of W carrying anti(X_k) (for fermions psi <-> psibar), p are conserved off-shell
real momenta, Gamma0 acts with gamma^0 on every spinor index. The relation is independent of the number of momentum
factors (Feynman rule = i x coefficient, d -> -ip). A self-conjugate vertex (W = V) must satisfy it with its own leg
map: a reality condition. When the conjugate vertex writes its fermions in the opposite order, the expected tensor is
transformed with the charge-conjugation matrix (psibar_a G psi_b = psibar^c_b (C G^T C^-1) psi^c_a), two-fermion
vertices only.

Deviation = max|T_W - rhs| / max(max|T_W|, max|T_V|) over three momentum sets; 0 is consistent, 2 is fully
anti-hermitian. It is computed at the model's default point N0, at two generic points N1, N2 and at constrained
generic points N1k, N2k (see `constraints`). A point is ignored for a pair when the difference is within the forward
rounding bound of the coupling expressions (|diff| <= 1e-12 (B_V + B_W)) or when the vertex itself is a numerical zero
there (scale below 1e-12 times the median pair scale).
"""
import re
import statistics

from . import algebra as A
from .structures import VertexGroup, Unsupported, momentum_legs

KAPPA = 1e-12
THRESHOLD = 1e-9
MAX_MAPPINGS = 48


def leg_maps(pv, pw, anti, same_parity=False, limit=720):
    """Leg maps pi (V leg k -> W leg); names must match anti(); fermions odd<->even (same_parity: odd<->odd)."""
    n = len(pv)
    out = []

    def go(k, used, pi):
        if len(out) >= limit:
            return
        if k == n:
            out.append(list(pi))
            return
        for j in range(n):
            if j in used or pw[j].name != anti[pv[k].name]:
                continue
            if pv[k].spin in (2, 4) and ((k % 2) == (j % 2)) != same_parity:
                continue
            pi.append(j); used.add(j)
            go(k + 1, used, pi)
            used.discard(j); pi.pop()
    go(0, set(), [])
    return out


def axis_perm(axes_v, axes_w, pi):
    starts, i = [], 0
    for b in axes_w:
        starts.append(i)
        i += len(b)
    perm = []
    for k, b in enumerate(axes_v):
        j = pi[k]
        if len(axes_w[j]) != len(b):
            raise ValueError("leg axis count mismatch")
        perm += [starts[j] + t for t in range(len(b))]
    return perm


def flat_axes(axes):
    return [e for b in axes for e in b]


def gamma0_remap(t, axes):
    """Apply gamma^0 (chiral basis: index v -> v+2 mod 4, entries 1) on every spinor axis."""
    pos = [i for i, e in enumerate(flat_axes(axes)) if e[0] == "s"]
    if not pos:
        return dict(t)
    out = {}
    for k, v in t.items():
        kk = list(k)
        for p in pos:
            kk[p] = (kk[p] + 2) % 4
        out[tuple(kk)] = v
    return out


def c_flip(t, axes):
    pos = [i for i, e in enumerate(flat_axes(axes)) if e[0] == "s"]
    if len(pos) != 2:
        raise Unsupported("conjugate with reversed fermion order: only two-fermion vertices are handled")
    t = A.apply_matrix(t, pos[0], A.mat_transpose(A.CINV))
    return A.apply_matrix(t, pos[1], A.CMAT)


def parity_transform(t, axes):
    """gamma0 X gamma0 on spinor axes and a metric sign per Lorentz axis (with X evaluated at parity momenta):
    flips gamma5 (P_L <-> P_R) and keeps vector and tensor structures."""
    fa = flat_axes(axes)
    spos = [i for i, e in enumerate(fa) if e[0] == "s"]
    lpos = [i for i, e in enumerate(fa) if e[0] == "l"]
    out = {}
    for k, v in t.items():
        kk = list(k)
        for p in spos:
            kk[p] = (kk[p] + 2) % 4
        s = 1.0
        for p in lpos:
            s *= A.METRIC[k[p]]
        out[tuple(kk)] = v * s
    return out


class PairEval:
    """Evaluate the conjugate relation for a pair of vertex groups."""

    def __init__(self, model, gv, gw):
        self.model = model
        self.gv, self.gw = gv, gw
        anti = model.anti
        pis = leg_maps(gv.parts, gw.parts, anti)
        self.reversed = False
        if not pis:
            pis = leg_maps(gv.parts, gw.parts, anti, same_parity=True)
            self.reversed = bool(pis)
        self.pis = pis
        self.n = len(gv.parts)
        self.moms = A.momentum_sets(self.n)
        self.self_conjugate = gv.names == gw.names
        self.has_momentum = gv.has_momentum or gw.has_momentum

    def run(self, points, vfactor=1, wfactor=1, vterms=None, wterms=None, vscale=None, wscale=None, parity=False,
            vmod=None, wmod=None, bound=True, fixed_pi=None):
        """Returns dict: pi, per-point {dev, scale, diff, ratio, anti_dev} for the leg map with the smallest worst-point
        deviation (or the given fixed_pi)."""
        if not self.pis:
            raise Unsupported("no valid leg map between the vertex and its conjugate")
        gv, gw = self.gv, self.gw
        model = self.model
        tv_cache = {}
        results = []
        pis = [fixed_pi] if fixed_pi is not None else self.pis[:MAX_MAPPINGS]
        for pi in pis:
            perm = axis_perm(gv.axes, gw.axes, pi)
            per = {}
            for pt in points:
                if pt.ns is None:
                    continue
                cv = pt.couplings(model)
                dev = scale = diff = bnd = anti_dev = 0.0
                tw_static = None
                evaluated = []
                for mi, mom in enumerate(self.moms):
                    base = mom
                    key = (pt.label, mi)
                    if key not in tv_cache:
                        neg = [[-x for x in row] for row in base]
                        if vmod:
                            neg = vmod(neg)
                        tv_cache[key] = (gv.tensor(cv, neg, terms=vterms, factor=vfactor, scale_terms=vscale), neg)
                    tv, neg = tv_cache[key]
                    momw = [None] * self.n
                    for k, j in enumerate(pi):
                        momw[j] = base[k]
                    if wmod:
                        momw = wmod(momw)
                    if parity:
                        momw_eval = [[r[0], -r[1], -r[2], -r[3]] for r in momw]
                    else:
                        momw_eval = momw
                    if not self.has_momentum and tw_static is not None:
                        tw = tw_static
                    else:
                        raw = gw.tensor(cv, momw_eval, terms=wterms, factor=wfactor, scale_terms=wscale)
                        if parity:
                            raw = parity_transform(raw, gw.axes)
                        tw = A.permute_axes(raw, perm)
                        if not self.has_momentum:
                            tw_static = tw
                    rhs = {k: -v.conjugate() for k, v in gamma0_remap(tv, gv.axes).items()}
                    if self.reversed:
                        rhs = c_flip(rhs, gv.axes)
                    s = max(A.max_abs(tw), A.max_abs(tv))
                    d = A.diff_max(tw, rhs)
                    scale = max(scale, s)
                    diff = max(diff, d)
                    evaluated.append((neg, momw_eval))
                    if s > 0:
                        dev = max(dev, d / s)
                        anti_dev = max(anti_dev, A.diff_max(tw, rhs, sign=1) / s)
                ratio = None
                if bound and dev >= THRESHOLD:
                    # forward rounding bound, needed only where a deviation is seen
                    cb = pt.bounds(model)
                    try:
                        for neg, mw in evaluated:
                            bnd = max(bnd, gv.bound(cb, neg) + gw.bound(cb, mw))
                    except Exception:
                        bnd = float("inf")
                    ratio = (diff / bnd) if bnd > 0 else (0.0 if diff == 0 else float("inf"))
                per[pt.label] = {"dev": dev, "scale": scale, "diff": diff, "ratio": ratio, "anti_dev": anti_dev}
            worst = max((x["dev"] for x in per.values()), default=0.0)
            results.append((worst, pi, per))
            if worst < 1e-13:
                break      # an exact match: no other leg map can do better
        best = min(results, key=lambda r: r[0])
        return {"pi": best[1], "points": best[2], "n_maps": len(self.pis), "canonical_worst": results[0][0]}


def missing_partner_scale(model, g, points):
    mx = {}
    moms = A.momentum_sets(len(g.parts))
    for pt in points:
        if pt.ns is None:
            continue
        cv = pt.couplings(model)
        m = 0.0
        for mom in moms:
            m = max(m, A.max_abs(g.tensor(cv, mom)))
        mx[pt.label] = m
    return mx


# ---------------------------------------------------------------- constrained generic points
def constraints(model):
    """Parameter relations a generic point should respect:
    (k1) an external parameter in a block whose name starts with IM, zero at the default point, is held at zero when
         every complex internal parameter it feeds appears in the couplings in one form only (only plain or only inside
         complexconjugate) and only in self-conjugate vertices: the model treats that quantity as real;
    (k2) a family X<i>x<j> of complex internal parameters built as R + i*I from external R, I and never conjugated in the
         couplings is projected on a hermitian matrix (R symmetric, I antisymmetric): the conjugate vertex uses X_ji."""
    cpl = model.coupling_expr
    self_conj = {}
    for v in model.vertices:
        key = tuple(sorted(p.name for p in v.particles))
        w = tuple(sorted(model.anti[p.name] for p in v.particles))
        for c in v.couplings.values():
            for cc in (c if isinstance(c, list) else [c]):
                self_conj[cc.name] = self_conj.get(cc.name, True) and key == w

    def usage(q):
        plain = conj = 0
        only_self = True
        seen = False
        rx_all = re.compile(r"(?<![\w.])%s(?![\w])" % re.escape(q))
        rx_c = re.compile(r"complexconjugate\(\s*%s\s*\)" % re.escape(q))
        for cn, cv in cpl.items():
            n_all = len(rx_all.findall(cv))
            if not n_all:
                continue
            seen = True
            n_c = len(rx_c.findall(cv))
            conj += n_c
            plain += n_all - n_c
            only_self = only_self and self_conj.get(cn, False)
        return seen, plain, conj, only_self

    held = {}
    for p in model.external:
        if not str(getattr(p, "lhablock", "")).upper().startswith("IM") or float(p.value) != 0.0:
            continue
        rx = re.compile(r"(?<![\w.])%s(?![\w])" % re.escape(p.name))
        fed = [q for q in model.internal if q.type == "complex" and rx.search(q.value)]
        if not fed:
            continue
        ok = True
        why = []
        for q in fed:
            seen, plain, conj, only_self = usage(q.name)
            if not seen or (plain and conj) or not only_self:
                ok = False
                break
            why.append("%s: plain %d, conjugated %d, only in self-conjugate vertices" % (q.name, plain, conj))
        if ok:
            held[p.name] = why
    fam = {}
    for q in model.internal:
        m = re.match(r"^(.*?)(\d+)x(\d+)$", q.name)
        if m and q.type == "complex":
            fam.setdefault(m.group(1), {})[(int(m.group(2)), int(m.group(3)))] = q
    ext = {p.name for p in model.external}
    herm = []
    for name, members in fam.items():
        if any(re.search(r"complexconjugate\(\s*%s\s*\)" % re.escape(q.name), cv) for q in members.values()
               for cv in cpl.values()):
            continue
        ri = {}
        for ij, q in members.items():
            m = re.fullmatch(r"\s*(?:complex\(0,1\)\*(\w+)\s*\+\s*(\w+)|(\w+)\s*\+\s*complex\(0,1\)\*(\w+))\s*", q.value)
            if not m:
                continue
            I, R = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
            if I in ext and R in ext:
                ri[ij] = (R, I)
        if ri and any((j, i) in ri for (i, j) in ri):
            herm.append((name, ri))
    return held, herm


def apply_constraints(ext_vals, held, herm):
    d = dict(ext_vals)
    for k in held:
        if k in d:
            d[k] = 0.0
    for _, ri in herm:
        for (i, j), (R, I) in ri.items():
            if i == j:
                if I in d:
                    d[I] = 0.0
            elif (j, i) in ri and (i, j) < (j, i):
                R2, I2 = ri[(j, i)]
                if R in d and R2 in d:
                    m = 0.5 * (d[R] + d[R2])
                    d[R] = d[R2] = m
                if I in d and I2 in d:
                    a = 0.5 * (d[I] - d[I2])
                    d[I] = a
                    d[I2] = -a
    return d


def build_points(model):
    from .model import Point
    pts = [model.default_point()] + model.general_points()
    held, herm = constraints(model)
    info = {"k1_held_at_zero": held, "k2_hermitian_families": [n for n, _ in herm]}
    if held or herm:
        for p in list(pts[1:]):
            label = p.label + "k"
            if p.ns is None:
                q = Point(label, None, {}, [], "constrained")
                q.failed = "unconstrained point not built"
            else:
                dk = apply_constraints(p.external, held, herm)
                try:
                    ns, viol = model.evaluate(dk)
                    q = Point(label, ns, dk, viol, "constrained")
                except Exception as e:
                    q = Point(label, None, {}, [], "constrained")
                    q.failed = "error %r" % e
            pts.append(q)
    return pts, info


# ---------------------------------------------------------------- the scan
def group_vertices(model):
    groups, skipped = {}, []
    for v in model.vertices:
        if any(p.spin == -1 or getattr(p, "GhostNumber", 0) for p in v.particles):
            skipped.append({"vertices": [v.name], "reason": "ghost (Faddeev-Popov) vertex, not required to be hermitian"})
            continue
        groups.setdefault(tuple(p.name for p in v.particles), []).append(v)
    return groups, skipped


def scan(model, points):
    """Evaluate every vertex group against its conjugate. Returns (pairs, skipped)."""
    groups, skipped = group_vertices(model)
    by_set = {}
    for key in groups:
        by_set.setdefault(tuple(sorted(key)), []).append(key)
    built = {}

    def vg(key):
        if key not in built:
            built[key] = VertexGroup(groups[key])
        return built[key]
    pairs = []
    done = set()
    for key, vl in groups.items():
        if key in done:
            continue
        target = tuple(sorted(model.anti[n] for n in key))
        cands = by_set.get(target, [])
        rec = {"vertices": [v.name for v in vl], "particles": list(key)}
        try:
            gv = vg(key)
        except Unsupported as e:
            skipped.append({"vertices": rec["vertices"], "reason": str(e)})
            done.add(key)
            continue
        if not cands:
            done.add(key)
            try:
                mx = missing_partner_scale(model, gv, points)
            except Unsupported as e:
                skipped.append({"vertices": rec["vertices"], "reason": str(e)}); continue
            except Exception as e:
                skipped.append({"vertices": rec["vertices"], "reason": "evaluation error: %r" % e}); continue
            rec.update({"partner": None, "missing_scale": mx})
            pairs.append(rec)
            continue
        best = None
        errors = []
        for wkey in cands:
            try:
                gw = vg(wkey)
                pe = PairEval(model, gv, gw)
                if not pe.pis:
                    errors.append("no valid leg map with %s" % list(wkey)); continue
                res = pe.run(points)
            except Unsupported as e:
                errors.append(str(e)); continue
            except Exception as e:
                errors.append("evaluation error: %r" % e); continue
            worst = max((x["dev"] for x in res["points"].values()), default=0.0)
            if best is None or worst < best[0]:
                best = (worst, wkey, pe, res)
        done.add(key)
        if best is None:
            skipped.append({"vertices": rec["vertices"], "reason": "; ".join(sorted(set(errors))) or "no partner evaluated"})
            continue
        _, wkey, pe, res = best
        done.add(wkey)
        rec.update({"partner": [v.name for v in groups[wkey]], "partner_particles": list(wkey),
                    "self_conjugate": wkey == key, "reversed_fermion_order": pe.reversed,
                    "candidates": len(cands), "leg_map": res["pi"], "leg_maps": res["n_maps"],
                    "points": res["points"], "_eval": pe})
        pairs.append(rec)
    _apply_floors(pairs, points)
    return pairs, skipped


def _apply_floors(pairs, points):
    """Rounding floor (A) and numerical-zero floor; headline deviations."""
    labels = [p.label for p in points if p.ns is not None]
    medians = {}
    for lab in labels:
        sc = [r["points"][lab]["scale"] for r in pairs if r.get("points") and lab in r["points"]
              and r["points"][lab]["scale"] > 0]
        medians[lab] = statistics.median(sc) if sc else 0.0
    headline_labels = [p.label for p in points if p.ns is not None and p.kind in ("default", "constrained")]
    if not any(p.kind == "constrained" for p in points):
        headline_labels = [p.label for p in points if p.ns is not None]
    unconstrained_labels = [p.label for p in points if p.ns is not None and p.kind in ("default", "general")]
    for r in pairs:
        if r.get("partner") is None:
            ms = r["missing_scale"]
            sig = [lab for lab, m in ms.items() if m > 0 and m >= KAPPA * medians.get(lab, 0.0)]
            r["significant_points"] = sig
            r["deviation"] = 1.0 if any(lab in headline_labels for lab in sig) else 0.0
            r["deviation_unconstrained"] = 1.0 if any(lab in unconstrained_labels for lab in sig) else 0.0
            r["at_default"] = "N0" in sig
            continue
        floored = {}
        for lab, x in r["points"].items():
            why = []
            if x["ratio"] is not None and x["ratio"] <= KAPPA:
                why.append("rounding")
            if x["scale"] < KAPPA * medians.get(lab, 0.0):
                why.append("numerical zero")
            if why:
                floored[lab] = why
        r["floored"] = floored
        vals = {lab: x["dev"] for lab, x in r["points"].items() if lab not in floored}
        r["deviation"] = max([vals[l] for l in headline_labels if l in vals], default=0.0)
        r["deviation_unconstrained"] = max([vals[l] for l in unconstrained_labels if l in vals], default=0.0)
        r["raw_deviation"] = max((x["dev"] for x in r["points"].values()), default=0.0)
        r["at_default"] = vals.get("N0", 0.0) >= THRESHOLD
        r["zero"] = all(x["scale"] == 0 for x in r["points"].values())
