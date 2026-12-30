"""Numerical tensors of UFO Lorentz and colour structures, and full vertex tensors (coupling x colour x Lorentz)."""
import ast
import cmath
import math
from operator import itemgetter

from . import algebra as A

LOR_ARGS = {"Gamma": 3, "Sigma": 4, "P": 2, "Metric": 2, "Gamma5": 2, "ProjM": 2, "ProjP": 2, "Identity": 2, "Epsilon": 4,
            "C": 2, "PSlash": 3}
COL_ARGS = {"T": 3, "f": 3, "d": 3, "Epsilon": 3, "EpsilonBar": 3, "Identity": 2, "T6": 3, "K6": 3, "K6Bar": 3}
UNSUPPORTED_LOR = {"C", "PSlash"}
UNSUPPORTED_COL = {"T6", "K6", "K6Bar"}
MAX_ELEMENTS = 4_000_000

_NUM_NS = {"__builtins__": {}, "complex": complex, "cmath": cmath, "math": math}


class Unsupported(Exception):
    """A structure this tool does not evaluate (reported as a skipped vertex, never as a finding)."""


def _numeric(node, names):
    for n in ast.walk(node):
        if isinstance(n, ast.Name) and n.id not in ("complex", "cmath", "math"):
            return False
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in names:
            return False
    return True


def _eval_num(node):
    return complex(eval(compile(ast.Expression(node), "<structure>", "eval"), dict(_NUM_NS)))


def expand(node, names):
    """Expand a structure expression into monomials [(coefficient, [(name, args)])]."""
    if _numeric(node, names):
        return [(_eval_num(node), [])]
    if isinstance(node, ast.BinOp):
        if isinstance(node.op, (ast.Add, ast.Sub)):
            r = expand(node.right, names)
            if isinstance(node.op, ast.Sub):
                r = [(-c, f) for c, f in r]
            return expand(node.left, names) + r
        if isinstance(node.op, ast.Mult):
            return [(c1 * c2, f1 + f2) for c1, f1 in expand(node.left, names) for c2, f2 in expand(node.right, names)]
        if isinstance(node.op, ast.Div) and _numeric(node.right, names):
            b = _eval_num(node.right)
            return [(c / b, f) for c, f in expand(node.left, names)]
        if (isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Constant) and isinstance(node.right.value, int)
                and node.right.value >= 1):
            r = [(1, [])]
            for _ in range(node.right.value):
                r = [(c1 * c2, f1 + f2) for c1, f1 in r for c2, f2 in expand(node.left, names)]
            return r
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        s = -1 if isinstance(node.op, ast.USub) else 1
        return [(s * c, f) for c, f in expand(node.operand, names)]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in names and not node.keywords:
        args = []
        for a in node.args:
            if not _numeric(a, names):
                raise ValueError("unrecognised argument: " + ast.unparse(node))
            x = _eval_num(a)
            if x.imag != 0 or x.real != int(x.real):
                raise ValueError("unrecognised argument: " + ast.unparse(node))
            args.append(int(x.real))
        if len(args) != names[node.func.id]:
            raise ValueError("wrong number of arguments: " + ast.unparse(node))
        return [(1, [(node.func.id, tuple(args))])]
    raise ValueError("unrecognised element: " + ast.unparse(node))


_EXPANDED = {}


def expanded(structure, names):
    key = (structure, id(names))
    if key not in _EXPANDED:
        _EXPANDED[key] = expand(ast.parse(structure.replace(" ", ""), mode="eval").body, names)
    return _EXPANDED[key]


def structure_names(structure):
    """Names of the Lorentz objects in a structure (for diagnostics)."""
    return {name for _, facs in expanded(structure, LOR_ARGS) for name, _ in facs}


def momentum_legs(structure):
    return {args[1] for _, facs in expanded(structure, LOR_ARGS) for name, args in facs if name == "P"}


def _factor(labels, entries):
    """Collapse repeated labels inside one factor (diagonal), as einsum does."""
    if len(set(labels)) == len(labels):
        return list(labels), entries
    keep, seen = [], {}
    for i, lab in enumerate(labels):
        if lab in seen:
            continue
        seen[lab] = i
        keep.append(i)
    out = []
    for idx, v in entries:
        if all(idx[i] == idx[seen[lab]] for i, lab in enumerate(labels)):
            out.append((tuple(idx[i] for i in keep), v))
    return [labels[i] for i in keep], out


_GAMMA_E = [[((m, i, j), A.GAMMA[m][i][j]) for i in range(4) for j in range(4) if A.GAMMA[m][i][j] != 0] for m in range(4)]
_GAMMA_ALL = [e for lst in _GAMMA_E for e in lst]
_SIGMA_ALL = [((m, n, i, j), A.SIGMA[m][n][i][j]) for m in range(4) for n in range(4) for i in range(4) for j in range(4)
              if A.SIGMA[m][n][i][j] != 0]
_METRIC_E = [((m, m), complex(A.METRIC[m])) for m in range(4)]
_EPS4_E = [(k, complex(v)) for k, v in A.EPS4.items() if v != 0]
_SPIN_MATS = {"Gamma5": A.dense_entries(A.GAMMA5), "ProjM": A.dense_entries(A.PROJ_M), "ProjP": A.dense_entries(A.PROJ_P),
              "Identity": A.dense_entries(A.ID4)}
_LOR_WEIGHT = [complex(x) for x in A.METRIC]

_LCACHE = {}


def lorentz_tensor(structure, lor_ids, spin_ids, mom):
    """Sparse tensor of a Lorentz structure; axes: lor_ids (free Lorentz indices in order) + spin_ids (fermion legs)."""
    key = (structure, tuple(lor_ids), tuple(spin_ids), tuple(tuple(p) for p in mom))
    hit = _LCACHE.get(key)
    if hit is not None:
        return hit
    total = {}
    out_labels = [("l", x) for x in lor_ids] + [("s", x) for x in spin_ids]
    for c, facs in expanded(structure, LOR_ARGS):
        factors = []
        lcount, scount = {}, {}
        for name, ar in facs:
            if name in UNSUPPORTED_LOR:
                raise Unsupported("Lorentz object " + name)
            if name == "Gamma":
                if ar[0] == 5 and 5 not in lor_ids:
                    factors.append(_factor([("s", ar[1]), ("s", ar[2])], _SPIN_MATS["Gamma5"]))
                    scount[ar[1]] = scount.get(ar[1], 0) + 1
                    scount[ar[2]] = scount.get(ar[2], 0) + 1
                    continue
                factors.append(_factor([("l", ar[0]), ("s", ar[1]), ("s", ar[2])], _GAMMA_ALL))
                ls, ss = [ar[0]], [ar[1], ar[2]]
            elif name == "Sigma":
                factors.append(_factor([("l", ar[0]), ("l", ar[1]), ("s", ar[2]), ("s", ar[3])], _SIGMA_ALL))
                ls, ss = [ar[0], ar[1]], [ar[2], ar[3]]
            elif name == "P":
                if not 1 <= ar[1] <= len(mom):
                    raise ValueError("P(%d,%d): no such leg" % ar)
                factors.append(([("l", ar[0])], [((m,), complex(mom[ar[1] - 1][m])) for m in range(4)
                                                 if mom[ar[1] - 1][m] != 0]))
                ls, ss = [ar[0]], []
            elif name == "Metric":
                factors.append(_factor([("l", ar[0]), ("l", ar[1])], _METRIC_E))
                ls, ss = [ar[0], ar[1]], []
            elif name == "Epsilon":
                factors.append(_factor([("l", x) for x in ar], _EPS4_E))
                ls, ss = list(ar), []
            else:
                factors.append(_factor([("s", ar[0]), ("s", ar[1])], _SPIN_MATS[name]))
                ls, ss = [], [ar[0], ar[1]]
            for x in ls:
                lcount[x] = lcount.get(x, 0) + 1
            for x in ss:
                scount[x] = scount.get(x, 0) + 1
        weights = {}
        for x, n in lcount.items():
            if x < 0:
                if n != 2:
                    raise ValueError("Lorentz dummy index %d appears %d times" % (x, n))
                weights[("l", x)] = _LOR_WEIGHT
            elif n != 1 or x not in lor_ids:
                raise ValueError("free Lorentz index %d (%d times; expected %s)" % (x, n, lor_ids))
        for x, n in scount.items():
            if x < 0 and n != 2:
                raise ValueError("spinor dummy index %d appears %d times" % (x, n))
            if x > 0 and (n != 1 or x not in spin_ids):
                raise ValueError("free spinor index %d (%d times; expected %s)" % (x, n, spin_ids))
        missing = [x for x in lor_ids if x not in lcount] + [x for x in spin_ids if x not in scount]
        if missing:
            raise ValueError("free index %s not in structure" % missing)
        A.add_into(total, A.contract(c, factors, out_labels, weights))
    if len(_LCACHE) > 20000:
        _LCACHE.clear()
    _LCACHE[key] = total
    return total


_TGEN_E = [((a, i, j), A.TGEN[a][i][j]) for a in range(8) for i in range(3) for j in range(3) if A.TGEN[a][i][j] != 0]
_F_E = list(A.FABC.items())
_D_E = list(A.DABC.items())
_EPS3_E = [(k, complex(v)) for k, v in A.EPS3.items()]
_CCACHE = {}


def color_tensor(structure, col_legs):
    """Sparse tensor of a colour structure; axes: the coloured legs in order (col_legs = [(leg, dim)])."""
    key = (structure, tuple(col_legs))
    hit = _CCACHE.get(key)
    if hit is not None:
        return hit
    dims = dict(col_legs)
    out_labels = [k for k, _ in col_legs]
    total = {}
    for c, facs in expanded(structure, COL_ARGS):
        dim = {}

        def use(x, d):
            if x in dim and dim[x] != d:
                raise ValueError("colour index %d dimension conflict" % x)
            dim[x] = d
            return x
        factors = []
        for name, ar in facs:
            if name in UNSUPPORTED_COL:
                raise Unsupported("colour object " + name)
            if name == "T":
                factors.append(_factor([use(ar[0], 8), use(ar[1], 3), use(ar[2], 3)], _TGEN_E))
            elif name in ("f", "d"):
                factors.append(_factor([use(x, 8) for x in ar], _F_E if name == "f" else _D_E))
            elif name in ("Epsilon", "EpsilonBar"):
                factors.append(_factor([use(x, 3) for x in ar], _EPS3_E))
            elif name == "Identity":
                d = dims.get(ar[0]) or dims.get(ar[1])
                if d is None:
                    raise ValueError("Identity dimension undetermined")
                factors.append(_factor([use(ar[0], d), use(ar[1], d)], [((i, i), 1 + 0j) for i in range(d)]))
        for x in dim:
            if x > 0 and x not in dims:
                raise ValueError("colour index %d is not a coloured leg" % x)
        for k, d in col_legs:
            if k not in dim:
                raise ValueError("colour structure lacks leg %d" % k)
            if dim[k] != d:
                raise ValueError("leg %d colour dimension %d != %d" % (k, dim[k], d))
        A.add_into(total, A.contract(c, factors, out_labels))
    _CCACHE[key] = total
    return total


def leg_axes(parts):
    """Axes per leg: ('c', k, dim), ('l', id), ('s', k)."""
    axes = []
    for k, p in enumerate(parts, 1):
        e = []
        if abs(p.color) != 1:
            if abs(p.color) not in (3, 8, 6):
                raise Unsupported("colour representation %d" % p.color)
            e.append(("c", k, abs(p.color)))
        if p.spin in (3, 4):
            e.append(("l", k))
        elif p.spin == 5:
            e += [("l", 1000 + k), ("l", 2000 + k)]
        elif p.spin not in (1, 2):
            raise Unsupported("spin %d" % p.spin)
        if p.spin in (2, 4):
            e.append(("s", k))
        axes.append(e)
    return axes


class VertexGroup:
    """All UFO vertices with the same ordered particle list, summed."""

    def __init__(self, vertices):
        self.vertices = vertices
        self.parts = vertices[0].particles
        self.names = tuple(p.name for p in self.parts)
        self.axes = leg_axes(self.parts)
        self.col_legs = [(e[1], e[2]) for b in self.axes for e in b if e[0] == "c"]
        self.lor_ids = [e[1] for b in self.axes for e in b if e[0] == "l"]
        self.spin_ids = [e[1] for b in self.axes for e in b if e[0] == "s"]
        size = 1
        for b in self.axes:
            for e in b:
                size *= e[2] if e[0] == "c" else 4
        if size > MAX_ELEMENTS:
            raise Unsupported("tensor with %d elements" % size)
        now = [("c", k) for k, _ in self.col_legs] + [("l", x) for x in self.lor_ids] + [("s", x) for x in self.spin_ids]
        canonical = [(e[0], e[1]) for b in self.axes for e in b]
        self.perm = [now.index(x) for x in canonical]
        self.terms = []   # (vertex, colour structure, lorentz structure, [coupling objects])
        for v in vertices:
            for (ic, il), c in v.couplings.items():
                self.terms.append((v, v.color[ic], v.lorentz[il].structure, c if isinstance(c, list) else [c]))
        self.has_momentum = any("P" in structure_names(t[2]) for t in self.terms)

    def tensor(self, cvals, mom, terms=None, factor=1, scale_terms=None):
        """Full tensor in canonical axis order. cvals: coupling name -> value at the point.
        terms: optional subset of term indices; scale_terms: optional {term index: factor}."""
        total = {}
        perm = self.perm
        n = len(perm)
        if perm == list(range(n)):
            reorder = None
        elif n == 1:
            reorder = lambda k: k
        else:
            reorder = itemgetter(*perm)
        for ti, (v, col, lor, cs) in enumerate(self.terms):
            if terms is not None and ti not in terms:
                continue
            val = 0j
            for cc in cs:
                x = cvals[cc.name]
                if isinstance(x, Exception):
                    raise ValueError("coupling %s cannot be evaluated: %r" % (cc.name, x))
                val += x
            if scale_terms and ti in scale_terms:
                val *= scale_terms[ti]
            val *= factor
            if val == 0:
                continue
            C = color_tensor(col, self.col_legs)
            L = lorentz_tensor(lor, self.lor_ids, self.spin_ids, mom)
            get = total.get
            for ck, cv in C.items():
                cvv = val * cv
                if reorder is None:
                    for lk, lv in L.items():
                        k = ck + lk
                        total[k] = get(k, 0) + cvv * lv
                else:
                    for lk, lv in L.items():
                        k = reorder(ck + lk)
                        total[k] = get(k, 0) + cvv * lv
        return total

    def bound(self, cbounds, mom):
        """Forward rounding bound: sum over terms of B(coupling) * max|colour| * max|Lorentz|."""
        top = 0.0
        for v, col, lor, cs in self.terms:
            b = sum(cbounds[cc.name] for cc in cs)
            if b == 0:
                continue
            top += b * A.max_abs(color_tensor(col, self.col_legs)) * A.max_abs(
                lorentz_tensor(lor, self.lor_ids, self.spin_ids, mom))
        return top


def clear_caches():
    _LCACHE.clear()
    _CCACHE.clear()
