"""Charge conservation and gauge-coupling normalisation (kinetic terms).

Charge: the electric charges of the legs of every vertex sum to zero; an antiparticle carries the opposite charge; a
self-conjugate particle is neutral.

Gauge couplings: in a gauge theory the photon and gluon couplings of matter come from the covariant derivative in the
kinetic terms, so at the default point
  - every charged fermion f has a diagonal photon vertex whose gamma^mu coefficient is i e Q_f for both chiralities
    (no axial part), and no vector (gamma^mu) photon coupling connects two different fermions;
  - every charged scalar S has a photon vertex proportional to (p_S - p_Sbar) with coefficient i e Q_S
    (compared in magnitude with the fermions, and with one common sign among the scalars);
  - every colour-triplet fermion has a gluon vertex with colour structure T^a and gamma^mu coefficient i g_s.
e and g_s are taken from the parameters `ee` (or `el`) and `G` when present, otherwise from the median over the
particles. Only the gamma^mu part is projected out, so magnetic (sigma^munu) terms do not disturb the check.
"""
import statistics

from . import algebra as A
from .structures import VertexGroup, Unsupported, color_tensor

TOL = 1e-6


def _q(p):
    try:
        return float(complex(eval(str(p.charge), {"__builtins__": {}})).real)
    except Exception:
        return float(p.charge)


def charge_checks(model):
    items = []
    for v in model.vertices:
        tot = sum(_q(p) for p in v.particles)
        if abs(tot) > 1e-9:
            items.append({"class": "charge-not-conserved", "kind": "inconsistency", "vertices": [v.name],
                          "particles": [p.name for p in v.particles], "charge_sum": tot,
                          "explanation": "The electric charges of the legs do not sum to zero."})
    seen = set()
    for p in model.particles:
        a = model.by_name.get(p.antiname)
        if p.name == p.antiname:
            if abs(_q(p)) > 1e-9:
                items.append({"class": "charged-self-conjugate", "kind": "inconsistency", "particles": [p.name],
                              "explanation": "A particle that is its own antiparticle must be neutral.", "charge": _q(p)})
            continue
        if a is None or (a.name, p.name) in seen:
            continue
        seen.add((p.name, a.name))
        if abs(_q(p) + _q(a)) > 1e-9:
            items.append({"class": "antiparticle-charge", "kind": "inconsistency", "particles": [p.name, a.name],
                          "explanation": "Particle and antiparticle must carry opposite charges.",
                          "charges": [_q(p), _q(a)]})
    return items


def _groups(model):
    g = {}
    for v in model.vertices:
        g.setdefault(tuple(p.name for p in v.particles), []).append(v)
    return g


def _vector_parts(gv, tensor, psi_leg, psibar_leg, vec_leg, colour_index=None):
    """(c_L, c_R) of gamma^mu (c_L P_L + c_R P_R) in the leg-ordered tensor; c = (1/8) sum_mu g_mumu Tr(P gamma^mu M^mu)."""
    fa = [e for b in gv.axes for e in b]
    pos_psi = next(i for i, e in enumerate(fa) if e[0] == "s" and e[1] == psi_leg)
    pos_bar = next(i for i, e in enumerate(fa) if e[0] == "s" and e[1] == psibar_leg)
    pos_mu = next(i for i, e in enumerate(fa) if e[0] == "l" and e[1] == vec_leg)
    col_pos = [i for i, e in enumerate(fa) if e[0] == "c"]
    out = []
    for P in (A.PROJ_M, A.PROJ_P):
        tot = 0j
        for k, val in tensor.items():
            if colour_index is not None and tuple(k[i] for i in col_pos) != colour_index:
                continue
            mu, r, c = k[pos_mu], k[pos_bar], k[pos_psi]
            # Tr(P gamma^mu M) = sum_{r,c} (P gamma^mu)[c][r] M[r][c]
            pg = sum(P[c][x] * A.GAMMA[mu][x][r] for x in range(4))
            tot += A.METRIC[mu] * pg * val
        out.append(tot / 8)
    return out[0], out[1]


def gauge_checks(model, n0):
    items = []
    if n0.ns is None:
        return items, {"skipped": "default point not available"}
    cv = n0.couplings(model)
    groups = _groups(model)
    info = {}
    photon = next((p for p in model.particles if getattr(p, "pdg_code", None) == 22), None)
    gluon = next((p for p in model.particles if getattr(p, "pdg_code", None) == 21), None)
    mom = A.momentum_sets(3)[0]

    def ref(names, fallback):
        for n in names:
            if n in n0.ns:
                try:
                    x = complex(n0.ns[n])
                    if x != 0 and abs(x.imag) < 1e-12 * abs(x):
                        return x.real, n
                except Exception:
                    pass
        vals = [x for x in fallback if x is not None]
        if vals:
            return statistics.median([x.real for x in vals]), "median"
        return None, None

    def fermion_entries(vec):
        out = []
        for key, vl in groups.items():
            if len(key) != 3 or vec.name not in key:
                continue
            parts = vl[0].particles
            vleg = key.index(vec.name) + 1
            fl = [k + 1 for k, p in enumerate(parts) if p.spin == 2]
            if len(fl) != 2:
                continue
            out.append((key, vl, fl[0], fl[1], vleg))
        return out

    if photon is not None:
        fe = []
        for key, vl, l1, l2, vleg in fermion_entries(photon):
            parts = vl[0].particles
            psibar = parts[l2 - 1]
            psi_name = model.anti[parts[l1 - 1].name]
            try:
                gv = VertexGroup(vl)
                t = gv.tensor(cv, mom)
            except (Unsupported, Exception):
                continue
            cidx = None
            if gv.col_legs:
                cidx = tuple(0 for _ in gv.col_legs)
            cl, cr = _vector_parts(gv, t, l1, l2, vleg, cidx)
            fe.append((psibar, psi_name, cl, cr, key))
        diag = [(p, cl, cr, key) for p, psi, cl, cr, key in fe if psi == p.name]
        vals = [((cl + cr) / 2) / (1j * _q(p)) for p, cl, cr, key in diag if abs(_q(p)) > 1e-9]
        e, src = ref(("ee", "el"), vals)
        info["photon_reference"] = {"e": e, "from": src}
        if e:
            charged = {p.name for p, cl, cr, key in diag}
            for p, cl, cr, key in diag:
                Q = _q(p)
                if abs(Q) < 1e-9:
                    if max(abs(cl), abs(cr)) > TOL * abs(e):
                        items.append(_gitem("photon coupling of a neutral fermion", key, p.name, cl, cr, 0, e,
                                            kind="convention", cls="neutral-photon-coupling",
                                            text="A fermion with zero electric charge has a vector photon coupling. "
                                                 "This is either a millicharge not recorded in the particle's charge "
                                                 "attribute, or an error."))
                    continue
                kl, kr = cl / (1j * e * Q), cr / (1j * e * Q)
                if abs(kl - 1) > TOL or abs(kr - 1) > TOL:
                    items.append(_gitem("photon", key, p.name, cl, cr, Q, e))
            for p, psi, cl, cr, key in fe:
                if psi != p.name and max(abs(cl), abs(cr)) > TOL * abs(e):
                    items.append({"class": "gauge-coupling-normalisation", "kind": "inconsistency", "vertices":
                                  [v.name for v in groups[key]], "particles": list(key),
                                  "explanation": "A vector (gamma^mu) photon coupling connects two different fermions; "
                                                 "the covariant derivative gives only diagonal couplings i e Q.",
                                  "c_L": _c(cl), "c_R": _c(cr)})
            for p in model.particles:
                if p.spin == 2 and abs(_q(p)) > 1e-9 and p.name not in charged and \
                        model.anti.get(p.name) in model.by_name and getattr(p, "pdg_code", 0) > 0:
                    items.append({"class": "gauge-coupling-normalisation", "kind": "inconsistency", "particles": [p.name],
                                  "vertices": [], "explanation": "A charged fermion has no photon vertex: its kinetic "
                                  "term (covariant derivative) is missing or not normalised."})
            # scalars
            se = []
            for key, vl in groups.items():
                if len(key) != 3 or photon.name not in key:
                    continue
                parts = vl[0].particles
                sl = [k + 1 for k, p in enumerate(parts) if p.spin == 1]
                if len(sl) != 2 or parts[sl[1] - 1].name != model.anti[parts[sl[0] - 1].name]:
                    continue
                Y = parts[sl[1] - 1]
                QY = _q(Y)
                if abs(QY) < 1e-9:
                    continue
                try:
                    gv = VertexGroup(vl)
                except Exception:
                    continue
                vleg = key.index(photon.name) + 1
                fa = [e_ for b in gv.axes for e_ in b]
                pos_mu = next(i for i, e_ in enumerate(fa) if e_[0] == "l" and e_[1] == vleg)
                col_pos = [i for i, e_ in enumerate(fa) if e_[0] == "c"]
                num = den = 0j
                try:
                    for m in A.momentum_sets(3):
                        t = gv.tensor(cv, m)
                        u = [m[sl[1] - 1][i] - m[sl[0] - 1][i] for i in range(4)]
                        for k, val in t.items():
                            if col_pos and any(k[i] != 0 for i in col_pos):
                                continue
                            num += val * u[k[pos_mu]]
                        den += sum(x * x for x in u)
                except Exception:
                    continue
                c = num / den
                se.append((Y, c / (1j * QY), key))
            if se:
                sref = statistics.median([x[1].real for x in se])
                for Y, es, key in se:
                    if abs(abs(es) - abs(e)) > TOL * abs(e) or abs(es - sref) > TOL * abs(e) or \
                            abs(es.imag) > TOL * abs(e):
                        items.append({"class": "gauge-coupling-normalisation", "kind": "inconsistency",
                                      "vertices": [v.name for v in groups[key]], "particles": list(key),
                                      "explanation": "The photon coupling of a charged scalar is not i e Q (p_S - "
                                                     "p_Sbar) with the same e as the fermions and the other scalars.",
                                      "coefficient_over_iQ": _c(es), "e_reference": e})
    if gluon is not None:
        qe = []
        for key, vl, l1, l2, vleg in fermion_entries(gluon):
            parts = vl[0].particles
            psibar = parts[l2 - 1]
            if psibar.color != 3 or model.anti[parts[l1 - 1].name] != psibar.name:
                continue
            try:
                gv = VertexGroup(vl)
                t = gv.tensor(cv, mom)
                E = color_tensor("T(%d,%d,%d)" % (vleg, l2, l1), gv.col_legs)
            except Exception:
                continue
            norm = sum(abs(x) ** 2 for x in E.values())
            kap = []
            for P in (0, 1):
                tot = 0j
                for cidx, ev in E.items():
                    cl, cr = _vector_parts(gv, t, l1, l2, vleg, cidx)
                    tot += ev.conjugate() * (cl if P == 0 else cr)
                kap.append(tot / norm)
            qe.append((psibar, kap[0], kap[1], key))
        g, src = ref(("G",), [((a + b) / 2) / 1j for _, a, b, _ in qe])
        info["gluon_reference"] = {"g_s": g, "from": src}
        if g:
            for p, kl, kr, key in qe:
                if abs(kl / (1j * g) - 1) > TOL or abs(kr / (1j * g) - 1) > TOL:
                    items.append({"class": "gauge-coupling-normalisation", "kind": "inconsistency",
                                  "vertices": [v.name for v in groups[key]], "particles": list(key),
                                  "explanation": "The gluon coupling of a colour-triplet fermion is not i g_s T^a "
                                                 "gamma^mu for both chiralities.",
                                  "c_L_over_i_gs": _c(kl / (1j * g)), "c_R_over_i_gs": _c(kr / (1j * g))})
    return items, info


def _c(z):
    z = complex(z)
    return "%.10g%+.10gj" % (z.real, z.imag)


def _gitem(what, key, name, cl, cr, Q, e, kind="inconsistency", cls="gauge-coupling-normalisation", text=None):
    return {"class": cls, "kind": kind, "particles": list(key), "fermion": name,
            "explanation": text or ("The diagonal photon coupling of %s is not i e Q gamma^mu for both chiralities "
                                    "(K_L = K_R = 1 expected)." % name),
            "K_L": _c(cl / (1j * e * Q)) if Q else None, "K_R": _c(cr / (1j * e * Q)) if Q else None,
            "c_L": _c(cl), "c_R": _c(cr), "Q": Q, "e_reference": e}
