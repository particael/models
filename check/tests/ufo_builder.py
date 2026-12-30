"""Writes small synthetic UFO models for the tests.

Everything here is written for these tests: a minimal object library and a toy model (QED and QCD couplings of a few
fermions, a charged current with a complex 2x2 mixing matrix, a neutral Z' with a down-type flavour matrix, scalar
Yukawa couplings, a charged scalar, a four-fermion contact term and a pair of vertices whose conjugate is written with
the fermions in the opposite order). Each test variant changes one thing.
"""
import copy
import os
import re

OBJECT_LIBRARY = '''
all_particles = []
all_parameters = []
all_vertices = []
all_couplings = []
all_lorentz = []
all_functions = []


class UFOBaseClass(object):
    def __repr__(self):
        return self.name


class Particle(UFOBaseClass):
    def __init__(self, pdg_code, name, antiname, spin, color, mass, width, texname, antitexname, charge, **opt):
        self.pdg_code, self.name, self.antiname, self.spin, self.color = pdg_code, name, antiname, spin, color
        self.mass, self.width, self.texname, self.antitexname, self.charge = mass, width, texname, antitexname, charge
        self.GhostNumber = opt.pop("GhostNumber", 0)
        for k, v in opt.items():
            setattr(self, k, v)
        self.selfconjugate = name == antiname
        all_particles.append(self)

    def anti(self):
        if self.selfconjugate:
            raise Exception("%s has no anti particle." % self.name)
        col = -self.color if self.color in (3, -3, 6, -6) else self.color
        return Particle(-self.pdg_code, self.antiname, self.name, self.spin, col, self.mass, self.width,
                        self.antitexname, self.texname, -self.charge, GhostNumber=-self.GhostNumber)


class Parameter(UFOBaseClass):
    def __init__(self, name, nature, type, value, texname, lhablock=None, lhacode=None):
        self.name, self.nature, self.type, self.value, self.texname = name, nature, type, value, texname
        if lhablock is not None:
            self.lhablock = lhablock
        if lhacode is not None:
            self.lhacode = lhacode
        all_parameters.append(self)


class Vertex(UFOBaseClass):
    def __init__(self, name, particles, color, lorentz, couplings):
        self.name, self.particles, self.color, self.lorentz, self.couplings = name, particles, color, lorentz, couplings
        all_vertices.append(self)


class Coupling(UFOBaseClass):
    def __init__(self, name, value, order):
        self.name, self.value, self.order = name, value, order
        all_couplings.append(self)


class Lorentz(UFOBaseClass):
    def __init__(self, name, spins, structure):
        self.name, self.spins, self.structure = name, spins, structure
        all_lorentz.append(self)
'''


def ident(name):
    s = name.replace("+", "__plus__").replace("-", "__minus__").replace("~", "__tilde__")
    return re.sub(r"\W", "_", s)


class ToyUFO:
    def __init__(self):
        self.params = []        # dict(name, nature, type, value, block, code)
        self.particles = []     # dict(name, anti, pdg, spin, color, charge, mass)
        self.couplings = {}     # name -> expression
        self.lorentz = {}       # name -> (spins, structure)
        self.vertices = []      # dict(name, parts, color, lorentz, couplings)

    def copy(self):
        return copy.deepcopy(self)

    # building
    def ext(self, name, value, block="INPUTS", code=None, type="real"):
        self.params.append(dict(name=name, nature="external", type=type, value=value, block=block,
                                code=code if code is not None else [len(self.params) + 1]))

    def internal(self, name, expr, type="real"):
        self.params.append(dict(name=name, nature="internal", type=type, value=expr))

    def particle(self, name, anti, pdg, spin, color=1, charge=0, mass="ZERO"):
        self.particles.append(dict(name=name, anti=anti, pdg=pdg, spin=spin, color=color, charge=charge, mass=mass))

    def coupling(self, name, expr):
        self.couplings[name] = expr

    def lor(self, name, spins, structure):
        self.lorentz[name] = (spins, structure)

    def vertex(self, parts, lorentz, couplings, color=("1",)):
        name = "V_%d" % (len(self.vertices) + 1)
        self.vertices.append(dict(name=name, parts=list(parts), color=list(color), lorentz=list(lorentz),
                                  couplings=dict(couplings)))
        return name

    def find_vertex(self, parts):
        for v in self.vertices:
            if v["parts"] == list(parts):
                return v
        raise KeyError(parts)

    def set_param(self, name, **kw):
        for p in self.params:
            if p["name"] == name:
                p.update(kw)
                return
        raise KeyError(name)

    # writing
    def write(self, folder):
        os.makedirs(folder, exist_ok=True)

        def w(fn, text):
            with open(os.path.join(folder, fn), "w", encoding="utf-8") as fh:
                fh.write(text)
        w("object_library.py", OBJECT_LIBRARY)
        w("__init__.py", "import particles\nimport couplings\nimport lorentz\nimport parameters\nimport vertices\n"
                         "all_particles = particles.all_particles\nall_vertices = vertices.all_vertices\n")
        out = ["from object_library import all_parameters, Parameter", "",
               "ZERO = Parameter(name='ZERO', nature='internal', type='real', value='0.0', texname='0')"]
        for p in self.params:
            if p["nature"] == "external":
                out.append("%s = Parameter(name=%r, nature='external', type=%r, value=%r, texname=%r, lhablock=%r, "
                           "lhacode=%r)" % (p["name"], p["name"], p["type"], p["value"], p["name"], p["block"], p["code"]))
            else:
                out.append("%s = Parameter(name=%r, nature='internal', type=%r, value=%r, texname=%r)"
                           % (p["name"], p["name"], p["type"], p["value"], p["name"]))
        w("parameters.py", "\n".join(out) + "\n")
        out = ["from object_library import all_particles, Particle", "import parameters as Param", ""]
        for p in self.particles:
            out.append("%s = Particle(pdg_code=%d, name=%r, antiname=%r, spin=%d, color=%d, mass=Param.%s, "
                       "width=Param.ZERO, texname=%r, antitexname=%r, charge=%r)"
                       % (ident(p["name"]), p["pdg"], p["name"], p["anti"], p["spin"], p["color"], p["mass"],
                          p["name"], p["anti"], p["charge"]))
            if p["anti"] != p["name"]:
                out.append("%s = %s.anti()" % (ident(p["anti"]), ident(p["name"])))
        w("particles.py", "\n".join(out) + "\n")
        out = ["from object_library import all_couplings, Coupling", ""]
        for n, e in self.couplings.items():
            out.append("%s = Coupling(name=%r, value=%r, order={'QED': 1})" % (n, n, e))
        w("couplings.py", "\n".join(out) + "\n")
        out = ["from object_library import all_lorentz, Lorentz", ""]
        for n, (spins, st) in self.lorentz.items():
            out.append("%s = Lorentz(name=%r, spins=%r, structure=%r)" % (n, n, spins, st))
        w("lorentz.py", "\n".join(out) + "\n")
        out = ["from object_library import all_vertices, Vertex", "import particles as P", "import couplings as C",
               "import lorentz as L", ""]
        for v in self.vertices:
            cp = "{" + ", ".join("(%d,%d): C.%s" % (k[0], k[1], c) for k, c in v["couplings"].items()) + "}"
            out.append("%s = Vertex(name=%r, particles=[%s], color=%r, lorentz=[%s], couplings=%s)"
                       % (v["name"], v["name"], ", ".join("P." + ident(x) for x in v["parts"]), v["color"],
                          ", ".join("L." + x for x in v["lorentz"]), cp))
        w("vertices.py", "\n".join(out) + "\n")
        return folder


# ---------------------------------------------------------------- the toy model
DOWN = ["d", "s", "b"]


def flavour_matrix_exprs(name, left, mid, right, dagger_left):
    """Internal parameters name<i>x<j> = sum_kl L_ik M_kl R_lj (or conj(L_ki) M_kl R_lj)."""
    out = {}
    for i in range(1, 4):
        for j in range(1, 4):
            terms = []
            for k in range(1, 4):
                for l in range(1, 4):
                    a = ("complexconjugate(%s%dx%d)" % (left, k, i)) if dagger_left else ("%s%dx%d" % (left, i, k))
                    terms.append("%s*%s%dx%d*%s%dx%d" % (a, mid, k, l, right, l, j))
            out["%s%dx%d" % (name, i, j)] = " + ".join(terms)
    return out


def base_model(dagger=True):
    m = ToyUFO()
    # inputs
    m.ext("aEW", 0.0078125, "SMINPUTS", [1])
    m.ext("sw", 0.48, "SMINPUTS", [2])
    m.ext("G", 1.2, "SMINPUTS", [3])
    m.ext("thc", 0.227, "MIXING", [1])
    m.ext("delta", 1.2, "MIXING", [2])
    m.ext("ye", 0.01, "YUKAWA", [11])
    m.ext("gzp", 0.1, "ZPINPUTS", [1])
    m.ext("tsb", 0.03, "ZPINPUTS", [2])
    m.ext("xi33", 1.0, "ZPINPUTS", [3])
    m.ext("gchi", 0.5, "DARK", [1])
    m.ext("gchi5", 0.3, "DARK", [2])
    m.ext("ys0", 0.2, "DARK", [3])
    m.ext("c4f", 0.05, "CONTACT", [1])
    m.ext("kapc", 0.1, "DIPOLE", [1])
    m.ext("MS", 300.0, "MASS", [9000005])
    m.internal("ee", "2*cmath.sqrt(aEW)*cmath.sqrt(cmath.pi)")
    m.internal("cw", "cmath.sqrt(1 - sw**2)")
    m.internal("CKM1x1", "cmath.cos(thc)", "complex")
    m.internal("CKM1x2", "cmath.sin(thc)*cmath.exp(-complex(0,1)*delta)", "complex")
    m.internal("CKM2x1", "-(cmath.sin(thc)*cmath.exp(complex(0,1)*delta))", "complex")
    m.internal("CKM2x2", "cmath.cos(thc)", "complex")
    rot = {(1, 1): "1", (2, 2): "cmath.cos(tsb)", (3, 3): "cmath.cos(tsb)", (2, 3): "cmath.sin(tsb)",
           (3, 2): "-cmath.sin(tsb)"}
    for i in range(1, 4):
        for j in range(1, 4):
            m.internal("VdL%dx%d" % (i, j), rot.get((i, j), "0"))
    for i in range(1, 4):
        for j in range(1, 4):
            m.internal("Xi%dx%d" % (i, j), "xi33" if (i, j) == (3, 3) else "0")
    for n, e in flavour_matrix_exprs("I1a", "VdL", "Xi", "VdL", dagger).items():
        m.internal(n, e, "complex")
    # particles
    m.particle("a", "a", 22, 3)
    m.particle("g", "g", 21, 3, color=8)
    m.particle("W+", "W-", 24, 3, charge=1)
    m.particle("Zp", "Zp", 32, 3)
    m.particle("e-", "e+", 11, 2, charge=-1)
    m.particle("mu-", "mu+", 13, 2, charge=-1)
    m.particle("ve", "ve~", 12, 2)
    m.particle("u", "u~", 2, 2, color=3, charge=2.0 / 3)
    m.particle("c", "c~", 4, 2, color=3, charge=2.0 / 3)
    for k, q in enumerate(DOWN):
        m.particle(q, q + "~", (1, 3, 5)[k], 2, color=3, charge=-1.0 / 3)
    m.particle("x1-", "x1+", 9000010, 2, charge=-1)
    m.particle("chi", "chi~", 9000006, 2)
    m.particle("H", "H", 25, 1)
    m.particle("s0", "s0", 9000007, 1)
    m.particle("S+", "S-", 9000005, 1, charge=1, mass="MS")
    # Lorentz structures
    m.lor("FFV1", [2, 2, 3], "Gamma(3,2,1)")
    m.lor("FFV2", [2, 2, 3], "Gamma(3,2,-1)*ProjM(-1,1)")
    m.lor("FFV3", [2, 2, 3], "Gamma(3,2,-1)*ProjP(-1,1)")
    m.lor("FFVD", [2, 2, 3], "P(-1,3)*Sigma(-1,3,2,1) - P(-1,3)*Sigma(3,-1,2,1)")
    m.lor("FFVDP", [2, 2, 3], "P(-1,3)*ProjP(-2,1)*Sigma(-1,3,2,-2) - P(-1,3)*ProjP(-2,1)*Sigma(3,-1,2,-2)")
    m.lor("FFS1", [2, 2, 1], "ProjM(2,1)")
    m.lor("FFS2", [2, 2, 1], "ProjP(2,1)")
    m.lor("FFS3", [2, 2, 1], "Identity(2,1)")
    m.lor("FFS4", [2, 2, 1], "Gamma5(2,1)")
    m.lor("VSS1", [3, 1, 1], "P(1,2) - P(1,3)")
    m.lor("VVV1", [3, 3, 3], "P(3,1)*Metric(1,2) - P(3,2)*Metric(1,2) - P(2,1)*Metric(1,3) + P(2,3)*Metric(1,3) + "
                             "P(1,2)*Metric(2,3) - P(1,3)*Metric(2,3)")
    m.lor("FFFF1", [2, 2, 2, 2], "Gamma(-1,2,1)*Gamma(-1,4,3)")
    # couplings and vertices
    m.coupling("GC_ea", "-(ee*complex(0,1))")
    m.coupling("GC_ua", "(2*ee*complex(0,1))/3.")
    m.coupling("GC_da", "-(ee*complex(0,1))/3.")
    m.coupling("GC_g", "complex(0,1)*G")
    m.coupling("GC_aww", "ee*complex(0,1)")
    m.coupling("GC_ass", "-(ee*complex(0,1))")
    m.coupling("GC_wl", "(ee*complex(0,1))/(sw*cmath.sqrt(2))")
    m.coupling("GC_hee", "-((complex(0,1)*ye)/cmath.sqrt(2))")
    m.coupling("GC_hchi", "-(complex(0,1)*gchi)")
    m.coupling("GC_schi5", "-gchi5")
    m.coupling("GC_x", "-(complex(0,1)*ys0)")
    m.coupling("GC_4f", "complex(0,1)*c4f")
    m.coupling("GC_dip", "-(G*kapc)/4.")
    m.vertex(["e+", "e-", "a"], ["FFV1"], {(0, 0): "GC_ea"})
    m.vertex(["mu+", "mu-", "a"], ["FFV1"], {(0, 0): "GC_ea"})
    m.vertex(["x1+", "x1-", "a"], ["FFV1"], {(0, 0): "GC_ea"})
    m.vertex(["u~", "u", "a"], ["FFV1"], {(0, 0): "GC_ua"}, color=["Identity(1,2)"])
    m.vertex(["c~", "c", "a"], ["FFV1"], {(0, 0): "GC_ua"}, color=["Identity(1,2)"])
    for q in DOWN:
        m.vertex([q + "~", q, "a"], ["FFV1"], {(0, 0): "GC_da"}, color=["Identity(1,2)"])
    for q in ["u"] + DOWN:
        m.vertex([q + "~", q, "g"], ["FFV1"], {(0, 0): "GC_g"}, color=["T(3,2,1)"])
    m.vertex(["c~", "c", "g"], ["FFV1", "FFVD"], {(0, 0): "GC_g", (0, 1): "GC_dip"}, color=["T(3,2,1)"])
    m.vertex(["a", "W-", "W+"], ["VVV1"], {(0, 0): "GC_aww"})
    m.vertex(["a", "S-", "S+"], ["VSS1"], {(0, 0): "GC_ass"})
    # charged currents with the complex mixing matrix
    up = ["u", "c"]
    dn = ["d", "s"]
    for i in range(2):
        for j in range(2):
            m.coupling("GC_wm%d%d" % (i + 1, j + 1), "(CKM%dx%d*ee*complex(0,1))/(sw*cmath.sqrt(2))" % (i + 1, j + 1))
            m.coupling("GC_wp%d%d" % (i + 1, j + 1),
                       "(ee*complex(0,1)*complexconjugate(CKM%dx%d))/(sw*cmath.sqrt(2))" % (i + 1, j + 1))
            m.vertex([dn[j] + "~", up[i], "W-"], ["FFV2"], {(0, 0): "GC_wm%d%d" % (i + 1, j + 1)},
                     color=["Identity(1,2)"])
            m.vertex([up[i] + "~", dn[j], "W+"], ["FFV2"], {(0, 0): "GC_wp%d%d" % (i + 1, j + 1)},
                     color=["Identity(1,2)"])
    m.vertex(["e+", "ve", "W-"], ["FFV2"], {(0, 0): "GC_wl"})
    m.vertex(["ve~", "e-", "W+"], ["FFV2"], {(0, 0): "GC_wl"})
    # Z' with the down-type flavour matrix I1a: vertex [a~, b, Zp] has coupling -i gzp I1a_{b a}
    for a in range(3):
        for b in range(3):
            cn = "GC_zp%d%d" % (b + 1, a + 1)
            m.coupling(cn, "-(complex(0,1)*gzp*I1a%dx%d)" % (b + 1, a + 1))
            m.vertex([DOWN[a] + "~", DOWN[b], "Zp"], ["FFV2"], {(0, 0): cn}, color=["Identity(1,2)"])
    # scalars
    m.vertex(["e+", "e-", "H"], ["FFS3"], {(0, 0): "GC_hee"})
    m.vertex(["chi~", "chi", "H"], ["FFS3"], {(0, 0): "GC_hchi"})
    m.vertex(["chi~", "chi", "s0"], ["FFS4"], {(0, 0): "GC_schi5"})
    # conjugate pair written with the fermions in opposite order
    m.vertex(["x1-", "e+", "s0"], ["FFS1"], {(0, 0): "GC_x"})
    m.vertex(["x1+", "e-", "s0"], ["FFS2"], {(0, 0): "GC_x"})
    # four-fermion contact term
    m.vertex(["e+", "e-", "mu+", "mu-"], ["FFFF1"], {(0, 0): "GC_4f"})
    return m
