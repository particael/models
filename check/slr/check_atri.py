"""Check A1 for a Particael SLR input and a local tree-level UFO using syntax only."""
import argparse
import ast
import hashlib
import json
import re
from pathlib import Path

CRITERION = "897d5b0107f1d9ebbe6891d9a87ecf43cacddc02ae88960402f3d047a8be521a"


def declarations(text, constructor):
    for node in ast.parse(text).body:
        if not isinstance(node, ast.Assign) or not isinstance(node.value, ast.Call):
            continue
        call = node.value
        if isinstance(call.func, ast.Name) and call.func.id == constructor:
            name, = node.targets
            yield name.id, {kw.arg: kw.value for kw in call.keywords}


def source_order(text, parameter):
    pattern = (r"^\s*" + parameter + r"\s*==\s*\{\s*ParameterType\s*->\s*External,"
               r"[^{}]*?InteractionOrder\s*->\s*\{\s*QED\s*,\s*(\d+)\s*\}")
    orders = re.findall(pattern, text, re.M)
    if len(orders) != 1:
        raise ValueError("Expected one external declaration for " + parameter)
    return int(orders[0])


def degree(node):
    """Maximum explicit Atri degree at fixed mixing, rejecting unsupported dependencies."""
    if isinstance(node, ast.Name):
        return int(node.id == 'Atri')
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        return degree(node.operand)
    if isinstance(node, ast.BinOp):
        left, right = degree(node.left), degree(node.right)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            return max(left, right)
        if isinstance(node.op, ast.Mult):
            return left + right
        if isinstance(node.op, ast.Div) and not right:
            return left
    if any(isinstance(n, ast.Name) and n.id == 'Atri' for n in ast.walk(node)):
        raise ValueError("Unsupported explicit trilinear dependence")
    return 0


def scalars(text):
    fields = {}
    for name, kw in declarations(text, 'Particle'):
        if ast.literal_eval(kw["spin"]) == 1:
            pdg = ast.literal_eval(kw["pdg_code"])
            if pdg == 25 or abs(pdg) >= 9900000:
                fields[name] = (pdg, ast.literal_eval(kw["charge"]))
    for node in ast.parse(text).body:
        if not isinstance(node, ast.Assign) or not isinstance(node.value, ast.Call):
            continue
        fn = node.value.func
        if (isinstance(fn, ast.Attribute) and fn.attr == 'anti' and
                isinstance(fn.value, ast.Name) and fn.value.id in fields):
            pdg, q = fields[fn.value.id]
            fields[node.targets[0].id] = (-pdg, -q)
    return fields


def inspect_tables(files):
    particles = scalars(files["particles.py"])
    orders = {}
    for name, kw in declarations(files["couplings.py"], 'Coupling'):
        expr = ast.literal_eval(kw["value"])
        if "Atri" in expr:
            orders[name] = (degree(ast.parse(expr, mode='eval').body), ast.literal_eval(kw["order"]))
    vertices = {}
    for _, kw in declarations(files["vertices.py"], 'Vertex'):
        names = [n.attr for n in kw["particles"].elts]
        if len(names) != 3 or any(n not in particles for n in names):
            continue
        states = [particles[n] for n in names]
        if states.count((25, 0)) != 1:
            continue
        pair = tuple(sorted(pdg for pdg, q in states if q))
        if len(pair) != 2 or sum(q for _, q in states):
            continue
        for n in kw["couplings"].values:
            if n.attr in orders:
                power, order = orders[n.attr]
                if power != 1 or set(order) != {"QED"} or type(order["QED"]) is not int:
                    raise ValueError("Unexpected trilinear structure")
                vertices.setdefault(pair, []).append(order["QED"])
    return vertices


def evaluate(vertices):
    if not vertices:
        raise ValueError("No charged Higgs-exchange pairs identified")
    pairs, kept = set(), set()
    for key, orders in vertices.items():
        other = tuple(sorted(-k for k in key))
        if other not in vertices:
            raise ValueError("Missing conjugate vertex")
        pair = tuple(sorted((key, other)))
        pairs.add(pair)
        if all(a+b <= 2 for a in orders for b in vertices[other]):
            kept.add(pair)
    observed = sorted({a for values in vertices.values() for a in values})
    return dict(orders=observed, charged_vertices=len(vertices), conjugate_pairs=len(pairs),
                retained=len(kept), passed=observed == [1] and pairs == kept)


def audit(source, folder):
    if hashlib.sha256(Path(__file__).with_name("SLR-criterion.md").read_bytes()).hexdigest() != CRITERION:
        raise ValueError("Unexpected criterion digest")
    raw = {f: (folder / f).read_bytes() for f in ('particles.py', 'couplings.py', 'vertices.py')}
    raw['input'] = source.read_bytes()
    files = {f: data.decode('utf8') for f, data in raw.items()}
    text = re.sub(r'\(\*.*?\*\)|"[^"]*"', '', files['input'], flags=re.S)
    declared = {p: source_order(text, p) for p in ('Atri', 'l1SL')}
    vertices = inspect_tables(files)
    observed = evaluate(vertices)
    negative = evaluate({pair: [2]*len(orders) for pair, orders in vertices.items()})
    return dict(criterion_sha256=CRITERION,
                sha256={f: hashlib.sha256(data).hexdigest() for f, data in raw.items()},
                source_orders=declared, exported=observed, synthetic_order_two=negative,
                passed=declared == {'Atri': 1, 'l1SL': 2} and observed['passed'] and negative['retained'] == 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.source, args.folder)
    except (OSError, ValueError, KeyError, TypeError, SyntaxError, AttributeError) as e:
        parser.exit(2, "Inconclusive: " + type(e).__name__ + "\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report['passed'] else 1)
