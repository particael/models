"""Numerical constants and a small sparse-tensor contraction engine (standard library only).

Conventions follow the ones MadGraph's ALOHA uses for UFO Lorentz objects:
Dirac matrices in the chiral basis, Sigma = (i/4)[gamma^mu, gamma^nu], metric diag(1, -1, -1, -1),
contracted Lorentz indices weighted with the metric, Epsilon with the ALOHA parity formula.
Colour: T^a = lambda^a / 2, f_abc = -2i Tr([T^a, T^b] T^c), d_abc = 2 Tr({T^a, T^b} T^c).
"""
import itertools
import math
import random
from collections import defaultdict
from operator import itemgetter

# ---------------------------------------------------------------- small dense 4x4 helpers

def mat_mul(a, b):
    n, m, p = len(a), len(b), len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def mat_add(a, b, s=1):
    return [[a[i][j] + s * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(c, a):
    return [[c * x for x in row] for row in a]


def mat_trace(a):
    return sum(a[i][i] for i in range(len(a)))


def mat_transpose(a):
    return [list(r) for r in zip(*a)]


def mat_inv4(a):
    """Inverse of a small complex matrix by Gauss-Jordan elimination (used once, for C)."""
    n = len(a)
    m = [list(map(complex, row)) + [complex(i == j) for j in range(n)] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        p = m[col][col]
        m[col] = [x / p for x in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [x - f * y for x, y in zip(m[r], m[col])]
    return [row[n:] for row in m]


_I2 = [[1, 0], [0, 1]]
_Z2 = [[0, 0], [0, 0]]
_PAULI = [[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]


def _block(a, b, c, d):
    return [a[0] + b[0], a[1] + b[1], c[0] + d[0], c[1] + d[1]]


GAMMA = [[[complex(x) for x in row] for row in _block(_Z2, _I2, _I2, _Z2)]] + [
    [[complex(x) for x in row] for row in _block(_Z2, s, [[-x for x in r] for r in s], _Z2)] for s in _PAULI]
GAMMA5 = mat_scale(1j, mat_mul(mat_mul(GAMMA[0], GAMMA[1]), mat_mul(GAMMA[2], GAMMA[3])))
ID4 = [[complex(i == j) for j in range(4)] for i in range(4)]
PROJ_M = mat_scale(0.5, mat_add(ID4, GAMMA5, -1))
PROJ_P = mat_scale(0.5, mat_add(ID4, GAMMA5, 1))
METRIC = [1.0, -1.0, -1.0, -1.0]
SIGMA = [[mat_scale(0.25j, mat_add(mat_mul(GAMMA[m], GAMMA[n]), mat_mul(GAMMA[n], GAMMA[m]), -1)) for n in range(4)]
         for m in range(4)]
# charge-conjugation matrix C = i gamma^2 gamma^0 (C gamma^mu^T C^-1 = -gamma^mu, checked below)
CMAT = mat_scale(1j, mat_mul(GAMMA[2], GAMMA[0]))
CINV = mat_inv4(CMAT)
for _m in range(4):
    _chk = mat_add(mat_mul(mat_mul(CMAT, mat_transpose(GAMMA[_m])), CINV), GAMMA[_m])
    assert max(abs(x) for r in _chk for x in r) < 1e-14


def _eps4():
    e = {}
    for perm in itertools.permutations(range(4)):
        i1, i2, i3, i4 = perm
        e[perm] = -((i2 - i1) * (i3 - i1) * (i4 - i1) * (i3 - i2) * (i4 - i2) * (i4 - i3)) / 12
    return e


EPS4 = _eps4()

# colour
_l = [[[0j] * 3 for _ in range(3)] for _ in range(8)]
_l[0][0][1] = _l[0][1][0] = 1
_l[1][0][1] = -1j; _l[1][1][0] = 1j
_l[2][0][0] = 1; _l[2][1][1] = -1
_l[3][0][2] = _l[3][2][0] = 1
_l[4][0][2] = -1j; _l[4][2][0] = 1j
_l[5][1][2] = _l[5][2][1] = 1
_l[6][1][2] = -1j; _l[6][2][1] = 1j
_l[7][0][0] = _l[7][1][1] = 1 / math.sqrt(3); _l[7][2][2] = -2 / math.sqrt(3)
TGEN = [[[complex(x) / 2 for x in row] for row in m] for m in _l]
FABC = {}
DABC = {}
for _a in range(8):
    for _b in range(8):
        _ab = mat_mul(TGEN[_a], TGEN[_b]); _ba = mat_mul(TGEN[_b], TGEN[_a])
        for _c in range(8):
            f = -2j * mat_trace(mat_mul(mat_add(_ab, _ba, -1), TGEN[_c]))
            d = 2 * mat_trace(mat_mul(mat_add(_ab, _ba, 1), TGEN[_c]))
            if f != 0:
                FABC[(_a, _b, _c)] = f
            if d != 0:
                DABC[(_a, _b, _c)] = d
EPS3 = {}
for _p in itertools.permutations(range(3)):
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if _p[i] > _p[j])
    EPS3[_p] = -1.0 if inv % 2 else 1.0


def momentum_sets(n, count=3, seed=20261125):
    """Conserved, off-shell real momenta for an n-leg vertex (fixed seed, reproducible)."""
    rg = random.Random(seed + n)
    out = []
    for _ in range(count):
        ps = [[rg.uniform(-3.0, 3.0) for _ in range(4)] for _ in range(n - 1)]
        ps.append([-sum(p[c] for p in ps) for c in range(4)])
        out.append(ps)
    return out


# ---------------------------------------------------------------- sparse tensors
# A factor is (labels, entries) with entries a list of (index tuple, value). Contraction joins factors on shared labels
# and sums a label out as soon as no remaining factor carries it (dummy labels may carry weights, e.g. the metric).

def dense_entries(mat):
    return [((i, j), v) for i, row in enumerate(mat) for j, v in enumerate(row) if v != 0]


def contract(coef, factors, out_labels, weights=None):
    weights = weights or {}
    remaining = defaultdict(int)
    for labels, _ in factors:
        for lab in labels:
            remaining[lab] += 1
    cur_labels = []
    cur = {(): complex(coef)}
    for labels, entries in factors:
        shared = [lab for lab in labels if lab in cur_labels]
        cpos = [cur_labels.index(lab) for lab in shared]
        fpos = [labels.index(lab) for lab in shared]
        new = [lab for lab in labels if lab not in cur_labels]
        fnew = [labels.index(lab) for lab in new]
        index = defaultdict(list)
        for idx, v in entries:
            index[tuple(idx[p] for p in fpos)].append((tuple(idx[p] for p in fnew), v))
        nxt = {}
        for cidx, cv in cur.items():
            for add, fv in index.get(tuple(cidx[p] for p in cpos), ()):
                k = cidx + add
                nxt[k] = nxt.get(k, 0) + cv * fv
        cur_labels = cur_labels + new
        cur = nxt
        for lab in labels:
            remaining[lab] -= 1
        done = [lab for lab in cur_labels if remaining[lab] == 0 and lab not in out_labels]
        if done:
            keep = [i for i, lab in enumerate(cur_labels) if lab not in done]
            dpos = [(cur_labels.index(lab), weights.get(lab)) for lab in done]
            red = {}
            for idx, v in cur.items():
                w = v
                for p, wt in dpos:
                    if wt is not None:
                        w = w * wt[idx[p]]
                k = tuple(idx[i] for i in keep)
                red[k] = red.get(k, 0) + w
            cur_labels = [cur_labels[i] for i in keep]
            cur = red
    missing = [lab for lab in out_labels if lab not in cur_labels]
    if missing:
        raise ValueError("free index not produced: %s" % (missing,))
    order = [cur_labels.index(lab) for lab in out_labels]
    out = {}
    for idx, v in cur.items():
        k = tuple(idx[i] for i in order)
        out[k] = out.get(k, 0) + v
    return out


def max_abs(t):
    return max((abs(v) for v in t.values()), default=0.0)


def add_into(acc, t, scale=1):
    for k, v in t.items():
        acc[k] = acc.get(k, 0) + scale * v
    return acc


def permute_axes(t, perm):
    """Same as numpy.transpose(t, perm): result axis i is input axis perm[i]."""
    if list(perm) == list(range(len(perm))):
        return dict(t)
    if len(perm) == 1:
        return dict(t)
    g = itemgetter(*perm)
    return {g(k): v for k, v in t.items()}


def apply_matrix(t, axis, m):
    """new[..a..] = sum_b m[a][b] t[..b..] on one axis (4-dim spinor axes)."""
    cols = defaultdict(list)
    for a in range(len(m)):
        for b in range(len(m[a])):
            if m[a][b] != 0:
                cols[b].append((a, m[a][b]))
    out = {}
    for k, v in t.items():
        for a, mv in cols.get(k[axis], ()):
            nk = k[:axis] + (a,) + k[axis + 1:]
            out[nk] = out.get(nk, 0) + mv * v
    return out


def diff_max(a, b, sign=-1):
    """max |a + sign*b| over the union of keys."""
    m = 0.0
    for k in set(a) | set(b):
        d = abs(a.get(k, 0) + sign * b.get(k, 0))
        if d > m:
            m = d
    return m
