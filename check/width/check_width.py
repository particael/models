"""Compare photon-pair measurements against a transverse fixed-width calculation."""
import ast
import hashlib
import json
import math
import sys
from pathlib import Path

PLAN = "21097e7790b9eff4aee1c12df49df57f6f3138598264dd996ae7b2b58cd469e2"
PB = 389379365.6
TOL = 1e-7
N = 24


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def number(x):
    require(type(x) in (float, int) and math.isfinite(x), "Expected finite numeric input")
    return x


def unique(items):
    d = dict(items)
    require(len(d) == len(items), "Duplicate field")
    return d


def records(data, constructor):
    for node in ast.parse(data).body:
        if not isinstance(node, ast.Assign) or not isinstance(node.value, ast.Call):
            continue
        fn = node.value.func
        if isinstance(fn, ast.Name) and fn.id == constructor:
            target, = node.targets
            yield target.id, {item.arg: item.value for item in node.value.keywords}


def literal(node):
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return literal(node.left) / literal(node.right)
    return number(ast.literal_eval(node))


def width(folder, labels, data):
    tables = {key: (folder / key).read_bytes() for key in ("particles.py", "parameters.py")}
    candidates = [p for _, p in records(tables["particles.py"], "Particle")
                  if {ast.literal_eval(p["name"]), ast.literal_eval(p["antiname"])} == set(labels)]
    require(len(candidates) == 1 and labels[0] != labels[1], "Ambiguous conjugate pair")
    p = candidates[0]
    require(literal(p["spin"]) == data["twice_spin"] + 1 and
            abs(literal(p["color"])) == data["colour_dimension"] and
            math.isclose(abs(literal(p["charge"])), data["charge"], rel_tol=1e-12),
            "Particle properties disagree")
    key = p["width"].attr
    params = [v for name, v in records(tables["parameters.py"], "Parameter") if name == key]
    require(len(params) == 1, "Missing or ambiguous width")
    entry = params[0]
    require(ast.literal_eval(entry["nature"]) == "external" and
            ast.literal_eval(entry["lhablock"]).upper() == "DECAY" and
            ast.literal_eval(entry["lhacode"]) == [abs(literal(p["pdg_code"]))],
            "Unexpected width declaration")
    value = literal(entry["value"])
    require(value >= 0, "Negative width")
    return key, value, {k: hashlib.sha256(v).hexdigest() for k, v in tables.items()}


def gauss():
    # Generate one hemisphere by Newton iteration and reflect every root.
    for j in range(N // 2):
        z = math.cos(math.pi * (j + 0.75) / (N + 0.5))
        for _ in range(30):
            prev, poly = 0, 1
            for k in range(1, N+1):
                prev, poly = poly, ((2*k-1)*z*poly - (k-1)*prev)/k
            slope = N*(prev-z*poly)/(1-z*z)
            if abs(poly/slope) < 2e-16:
                break
            z -= poly/slope
        else:
            raise ArithmeticError("Gauss quadrature did not converge")
        w = 2/((1-z*z)*slope*slope)
        yield -z, w
        yield z, w


def product(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def combine(a, x, b, y):
    return [[x*u+y*v for u, v in zip(ar, br)] for ar, br in zip(a, b)]


# Dirac representation, metric (+---).
G0 = [[1,0,0,0], [0,1,0,0], [0,0,-1,0], [0,0,0,-1]]
GX = [[0,0,0,1], [0,0,1,0], [0,-1,0,0], [-1,0,0,0]]
GY = [[0,0,0,-1j], [0,0,1j,0], [0,1j,0,0], [-1j,0,0,0]]
GZ = [[0,0,1,0], [0,0,0,-1], [-1,0,0,0], [0,1,0,0]]
UNIT = product(G0, G0)


def numerator(time, px, pz, mass):
    return combine(combine(G0, time, UNIT, mass), 1, combine(GX, px, GZ, pz), -1)


def fermion(e, m, px, pz, dt, du):
    t = numerator(0, px, pz-e, m)
    u = numerator(0, px, pz+e, m)
    particle = numerator(e, px, pz, m)
    anti = numerator(e, -px, -pz, -m)
    total = 0j
    for a in (GX, GY):
        for b in (GX, GY):
            amp = combine(product(product(a, t), b), 1/dt, product(product(b, u), a), 1/du)
            dagger = [[v.conjugate() for v in col] for col in zip(*amp)]
            bar = product(product(G0, dagger), G0)
            chain = product(product(particle, amp), anti)
            total += sum(chain[i][j]*bar[j][i] for i in range(4) for j in range(4))
    require(abs(total.imag) < 1e-10 * max(1, abs(total.real)) and total.real > 0,
            "Unphysical spin trace")
    return total.real


def scalar(px, dt, du):
    xx = -2 - 4*px*px*(1/dt + 1/du)
    yy = -2
    return abs(xx)**2 + yy**2  # xy = yx = 0


def predict(data, energy, gamma, nodes):
    m, e = data["mass_GeV"], energy/2
    p = math.sqrt(e*e-m*m)
    beta = p/e
    terms = []
    for z, weight in nodes:
        px, pz = p*math.sqrt(1-z*z), p*z
        dt = complex(-2*e*(e-pz), m*gamma)
        du = complex(-2*e*(e+pz), m*gamma)
        trace = fermion(e, m, px, pz, dt, du) if data["twice_spin"] else scalar(px, dt, du)
        terms.append(trace*weight)
    normalization = PB * data["colour_dimension"] * data["charge"]**4 / data["aEWM1"]**2
    value = normalization * math.pi * beta * math.fsum(terms) / (8*energy**2)
    log = math.atanh(beta)
    if data["twice_spin"]:
        factor = 4*((3-beta**4)*log - beta*(2-beta**2))
    else:
        factor = 2*(beta*(2-beta**2) - (1-beta**4)*log)
    born = normalization * math.pi * factor / energy**2
    require(number(value) > 0 and number(born) > 0, "Invalid cross section")
    return value, born


def compare(name, spec, folder, tables, nodes):
    raw = (folder / (name + ".json")).read_bytes()
    record = json.loads(raw, object_pairs_hook=unique)
    require(record["model"] == name and record["version"] == "pair-1" and
            record["process"] == spec["process"] and record["overrides"] == spec["overrides"]
            and record["nodes"] == N, "Measurement differs from plan")
    data = record["inputs"]
    require(data["initial"] == "photons" and number(data["twice_spin"]) in (0, 1) and
            all(number(data[k]) > 0 for k in ("aEWM1", "mass_GeV", "charge", "colour_dimension")),
            "Unexpected photon channel")
    key, gamma, hashes = width(tables / name, spec["process"].split()[3:5], data)
    require(key not in record["overrides"], "Width override")
    points = record["comparisons"]
    require(len(points) == 2, "Missing energy")
    checks = []
    for point, beta in zip(points, [0.6, 0.8]):
        energy, measured = number(point["energy_GeV"]), number(point["observed_pb"])
        require(measured > 0 and math.isclose(energy, 2*data["mass_GeV"]/math.sqrt(1-beta**2),
                                              rel_tol=1e-12), "Invalid energy or rate")
        finite, born = predict(data, energy, gamma, nodes)
        stable = predict(data, energy, 0, nodes)[0] if gamma else finite
        limit_error = number(abs(stable/born-1))
        error = number(abs(measured/finite-1))
        checks.append(dict(energy_GeV=energy, observed_pb=measured, expected_pb=finite,
                           relative_error=error, born_pb=born, zero_width_quadrature_pb=stable,
                           zero_width_relative_error=limit_error, passed=max(error, limit_error) <= TOL))
    return dict(model=name, process=spec["process"], width_parameter=key, width_GeV=gamma,
                table_sha256=hashes, measurement_sha256=hashlib.sha256(raw).hexdigest(),
                comparisons=checks, passed=all(p["passed"] for p in checks))


def main(folder, tables):
    raw = (folder/"plan.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PLAN, "Plan digest mismatch")
    plan = json.loads(raw, object_pairs_hook=unique)
    cases = {i: s for i, s in plan["models"].items() if s["process"].startswith("a a > ")}
    require(len(cases) == 71, "Expected 71 photon channels")
    nodes = list(gauss())
    require(len(nodes) == N and abs(math.fsum(w for _, w in nodes)-2) < 1e-13,
            "Incorrect quadrature normalisation")
    results = []
    for name, spec in sorted(cases.items()):
        try:
            results.append(compare(name, spec, folder, tables, nodes))
        except (ArithmeticError, OSError, ValueError, KeyError, TypeError, SyntaxError, AttributeError) as exc:
            results.append(dict(model=name, passed=False, invalid_input=type(exc).__name__))
    invalid = sum("invalid_input" in r for r in results)
    passed = sum(r["passed"] for r in results)
    print(json.dumps(dict(plan_sha256=PLAN, nodes=N, tolerance=TOL, channels=len(results),
                          passed_channels=passed, invalid_channels=invalid,
                          passed=passed == 71, results=results), indent=2, allow_nan=False))
    return 2 if invalid else int(passed != 71)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: check_width.py pair ufos")
    try:
        sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as exc:
        print("Invalid plan or calculation:", type(exc).__name__, file=sys.stderr)
        sys.exit(2)
