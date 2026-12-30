"""Loading a UFO folder and evaluating its parameters and couplings at parameter points.

The UFO format is Python: loading a model means importing its modules. The tool imports a temporary copy (the folder you
pass is never modified) and applies only the two Python 2 to 3 fixes MadGraph itself applies when converting a model
(`.iteritems()` and `raise X, "message"`). Parameter names that are Python keywords are renamed in memory, as MadGraph
does with its `mdl_` prefix.
"""
import ast
import cmath
import importlib
import keyword
import math
import os
import random
import re
import shutil
import sys
import tempfile

UFO_MODULES = ["particles", "parameters", "vertices", "couplings", "lorentz", "object_library", "function_library",
               "coupling_orders", "write_param_card", "propagators", "decays", "CT_couplings", "form_factors",
               "CT_vertices", "CT_parameters"]


class LoadError(Exception):
    pass


def _fix_py2(folder):
    for fn in os.listdir(folder):
        f = os.path.join(folder, fn)
        if os.path.isfile(f):
            os.chmod(f, 0o644)
        if fn.endswith(".py"):
            with open(f, encoding="utf-8", errors="replace") as fh:
                t = fh.read()
            t2 = t.replace(".iteritems()", ".items()")
            t2 = re.sub('raise (\\w+)\\s*,\\s*["\']([^"]+)["\']', r'raise \g<1>("\g<2>")', t2)
            if t2 != t:
                with open(f, "w", encoding="utf-8") as fh:
                    fh.write(t2)


def load_ufo(path, tmpdir=None):
    """Import a temporary copy of the UFO folder; returns a dict of modules."""
    path = os.path.abspath(path)
    if not os.path.isdir(path):
        raise LoadError("not a folder: %s" % path)
    for need in ("particles.py", "parameters.py", "vertices.py", "couplings.py", "lorentz.py"):
        if not os.path.isfile(os.path.join(path, need)):
            raise LoadError("missing %s (not a UFO folder?)" % need)
    tmp = tempfile.mkdtemp(prefix="particael_check_", dir=tmpdir)
    pkg = "pcheck_ufo_%d" % os.getpid()
    try:
        cp = os.path.join(tmp, pkg)
        shutil.copytree(path, cp, ignore=shutil.ignore_patterns("*.pyc", "__pycache__", "*.tgz", "*.tar.gz", "*.log"))
        _fix_py2(cp)
        with open(os.path.join(cp, "particles.py"), encoding="utf-8", errors="replace") as fh:
            relative = "from ." in fh.read()
        if relative:
            sys.path.insert(0, tmp)
            prefix = pkg + "."
        else:
            sys.path.insert(0, cp)
            prefix = ""
        old_bytecode = sys.dont_write_bytecode
        sys.dont_write_bytecode = True
        for m in UFO_MODULES:
            sys.modules.pop(m, None)
        try:
            mods = {}
            for n in ("particles", "parameters", "vertices", "couplings", "lorentz"):
                mods[n] = importlib.import_module(prefix + n)
            try:
                mods["function_library"] = importlib.import_module(prefix + "function_library")
            except ImportError:
                mods["function_library"] = None
        except Exception as e:   # the model's own code failed
            raise LoadError("importing the model failed: %s: %s" % (type(e).__name__, e)) from e
        finally:
            sys.dont_write_bytecode = old_bytecode
            sys.path.pop(0)
            for m in UFO_MODULES:
                sys.modules.pop(m, None)
            for k in [k for k in sys.modules if k == pkg or k.startswith(pkg + ".")]:
                sys.modules.pop(k, None)
        return mods
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _rename_keywords(mods):
    names = {p.name for p in mods["parameters"].all_parameters if keyword.iskeyword(p.name)}
    if not names:
        return []
    rx = re.compile(r"(?<![\w.])(%s)(?![\w])" % "|".join(map(re.escape, sorted(names))))
    for p in mods["parameters"].all_parameters:
        if p.name in names:
            p.name = p.name + "_kw"
        if isinstance(p.value, str):
            p.value = rx.sub(lambda m: m.group(1) + "_kw", p.value)
    for c in mods["couplings"].all_couplings:
        if isinstance(c.value, str):
            c.value = rx.sub(lambda m: m.group(1) + "_kw", c.value)
    return sorted(names)


def base_namespace(function_library=None):
    ns = {"cmath": cmath, "math": math, "complex": complex,
          "__builtins__": {"abs": abs, "min": min, "max": max, "float": float, "int": int}}
    ns.update({"complexconjugate": lambda z: complex(z).conjugate(), "re": lambda z: complex(z).real,
               "im": lambda z: complex(z).imag, "csc": lambda z: 1 / cmath.sin(z), "sec": lambda z: 1 / cmath.cos(z),
               "acsc": lambda z: cmath.asin(1 / z), "asec": lambda z: cmath.acos(1 / z), "cot": lambda z: 1 / cmath.tan(z),
               "conjugate": lambda z: complex(z).conjugate(), "sqrt": cmath.sqrt, "pi": cmath.pi, "abs": abs,
               "theta_function": lambda x, y, z: y if x else z, "cond": lambda a, b, c: b if a == 0 else c,
               "reglog": lambda z: 0 if z == 0 else cmath.log(z), "arg": lambda z: cmath.phase(z), "ZERO": 0})
    if function_library is not None and hasattr(function_library, "all_functions"):
        for f in function_library.all_functions:
            try:
                ns[f.name] = eval("lambda %s: %s" % (",".join(f.arguments), f.expression), ns)
            except Exception:
                pass
    return ns


_SQRT = {"cmath.sqrt", "math.sqrt", "sqrt"}
_PASS = {"complexconjugate", "conjugate", "re", "im", "abs"}


def expression_bound(src, ns, nsb):
    """Absolute-value evaluation B of an expression (standard forward error bound: |a|+|b| for sums, |a||b| for products).
    Functions other than sqrt and conjugation-like ones are bounded by their value."""
    def val(n):
        return complex(eval(compile(ast.Expression(n), "<bound>", "eval"), ns))

    def B(n):
        if isinstance(n, ast.Constant):
            return abs(complex(n.value)) if isinstance(n.value, (int, float, complex)) else 0.0
        if isinstance(n, ast.Name):
            if n.id in nsb:
                return nsb[n.id]
            return abs(val(n))
        if isinstance(n, ast.BinOp):
            if isinstance(n.op, (ast.Add, ast.Sub)):
                return B(n.left) + B(n.right)
            if isinstance(n.op, ast.Mult):
                return B(n.left) * B(n.right)
            if isinstance(n.op, ast.Div):
                d = abs(val(n.right))
                return B(n.left) / d if d else math.inf
            if (isinstance(n.op, ast.Pow) and isinstance(n.right, ast.Constant)
                    and isinstance(n.right.value, (int, float)) and n.right.value > 0):
                return B(n.left) ** n.right.value
            return abs(val(n))
        if isinstance(n, ast.UnaryOp):
            return B(n.operand)
        if isinstance(n, ast.Call):
            f = ast.unparse(n.func)
            if f in _SQRT and len(n.args) == 1:
                return math.sqrt(B(n.args[0]))
            if f in _PASS and len(n.args) == 1:
                return B(n.args[0])
            if f == "complex":
                return sum(B(a) for a in n.args)
            return abs(val(n))
        return abs(val(n))
    return B(ast.parse(src.strip(), mode="eval").body)


NAME_RX = re.compile(r"[A-Za-z_]\w*")


class Point:
    """One parameter point: values of all parameters and couplings."""

    def __init__(self, label, ns, external, real_violations, kind):
        self.label = label
        self.ns = ns
        self.external = external
        self.real_violations = real_violations
        self.kind = kind          # 'default' | 'general' | 'constrained'
        self._cvals = None
        self._cbounds = None

    def couplings(self, model):
        if self._cvals is None:
            out = {}
            for c in model.couplings:
                try:
                    out[c.name] = complex(eval(model.ccode[c.name], self.ns))
                except Exception as e:
                    out[c.name] = e
            self._cvals = out
        return self._cvals

    def bounds(self, model):
        if self._cbounds is None:
            nsb = {}
            for p in model.parameters:
                if p.nature == "external":
                    nsb[p.name] = abs(complex(self.ns[p.name]))
                else:
                    try:
                        nsb[p.name] = expression_bound(p.value, self.ns, nsb)
                    except Exception:
                        nsb[p.name] = abs(complex(self.ns[p.name]))
            out = {}
            for c in model.couplings:
                try:
                    out[c.name] = expression_bound(c.value, self.ns, nsb)
                except Exception:
                    out[c.name] = math.inf
            self._cbounds = out
        return self._cbounds


class Model:
    def __init__(self, path, tmpdir=None):
        self.path = os.path.abspath(path)
        self.name = os.path.basename(self.path.rstrip("/"))
        mods = load_ufo(path, tmpdir)
        self.renamed_keywords = _rename_keywords(mods)
        self.particles = list(mods["particles"].all_particles)
        self.parameters = list(mods["parameters"].all_parameters)
        self.vertices = list(mods["vertices"].all_vertices)
        self.couplings = [c for c in mods["couplings"].all_couplings if isinstance(c.value, str)]
        self.function_library = mods.get("function_library")
        self.anti = {}
        for p in self.particles:
            self.anti[p.name] = p.antiname
        for p in self.particles:
            self.anti.setdefault(p.antiname, p.name)
        self.by_name = {p.name: p for p in self.particles}
        self.external = [p for p in self.parameters if p.nature == "external"]
        self.internal = [p for p in self.parameters if p.nature != "external"]
        self.pcode = {}
        for p in self.internal:
            try:
                self.pcode[p.name] = compile(p.value, "<parameter %s>" % p.name, "eval")
            except SyntaxError as e:
                raise LoadError("parameter %s has an invalid expression: %s" % (p.name, e)) from e
        self.ccode = {}
        for c in self.couplings:
            try:
                self.ccode[c.name] = compile(c.value, "<coupling %s>" % c.name, "eval")
            except SyntaxError as e:
                raise LoadError("coupling %s has an invalid expression: %s" % (c.name, e)) from e
        self.coupling_expr = {c.name: c.value for c in self.couplings}
        self.param_names = {p.name for p in self.parameters}
        self._deps = None

    # ---------------------------------------------------------------- points
    def evaluate(self, overrides):
        ns = base_namespace(self.function_library)
        for p in self.external:
            ns[p.name] = overrides.get(p.name, p.value)
        violations = []
        for p in self.internal:
            v = eval(self.pcode[p.name], ns)
            ns[p.name] = v
            if p.type == "real" and abs(complex(v).imag) > 1e-10 * max(1.0, abs(complex(v))):
                violations.append(p.name)
        return ns, violations

    def default_point(self):
        ns, viol = self.evaluate({})
        return Point("N0", ns, {}, viol, "default")

    def general_points(self):
        """Two generic points (fixed seeds): every external parameter outside DECAY and ZERO is moved, non-zero ones by
        a factor in [0.8, 1.25], zero ones to a value in [0.05, 0.3], so closed phases and mixing angles open. Points at
        which a parameter declared real becomes complex are rejected and redrawn (narrower after 40 tries)."""
        ext = [p for p in self.external if p.name != "ZERO" and str(getattr(p, "lhablock", "")).upper() != "DECAY"]
        out = []
        for k, seed in ((1, 1101), (2, 2202)):
            rg = random.Random(seed)
            found = None
            tries = 0
            width = None
            for width in (1.0, 0.5, 0.2):
                for _ in range(40):
                    tries += 1
                    ext_vals = {}
                    for p in ext:
                        v = float(p.value)
                        ext_vals[p.name] = (v * math.exp(width * rg.uniform(math.log(0.8), math.log(1.25)))
                                            if v != 0 else width * rg.uniform(0.05, 0.3))
                    try:
                        ns, viol = self.evaluate(ext_vals)
                    except Exception:
                        continue
                    if not viol:
                        found = (ns, ext_vals)
                        break
                if found:
                    break
            if found:
                pt = Point("N%d" % k, found[0], found[1], [], "general")
                pt.tries, pt.width = tries, width
            else:
                pt = Point("N%d" % k, None, {}, [], "general")
                pt.failed = "no generic point found in 120 tries (parameters declared real became complex)"
            out.append(pt)
        return out

    # ---------------------------------------------------------------- expression analysis
    def dependencies(self):
        """name -> set of external parameter names it depends on (parameters and couplings)."""
        if self._deps is None:
            deps = {p.name: {p.name} for p in self.external}
            for p in self.internal:
                s = set()
                for n in NAME_RX.findall(p.value):
                    if n in deps:
                        s |= deps[n]
                deps[p.name] = s
            idep = {}
            for p in self.internal:
                idep[p.name] = {n for n in NAME_RX.findall(p.value) if n in self.pcode or n in deps}
            for c in self.couplings:
                s = set()
                for n in NAME_RX.findall(c.value):
                    if n in deps:
                        s |= deps[n]
                deps["coupling:" + c.name] = s
            self._deps = deps
            self._idirect = idep
        return self._deps

    def coupling_names_used(self, cname):
        """Parameter names that appear directly in a coupling expression."""
        return [n for n in NAME_RX.findall(self.coupling_expr.get(cname, "")) if n in self.param_names]
