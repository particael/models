"""Write and check one default Particael card with a local MG5 3.5.17."""
import argparse
from contextlib import chdir
from copy import deepcopy
import hashlib
import io
import json
import math
from pathlib import Path
import re
import sys
import tempfile

VERSION = "3.5.17"
SM = {*range(1, 7), *range(11, 17), *range(21, 26)}


def require(condition, reason):
    if not condition:
        raise CardError(reason)


class CardError(Exception):
    pass


def stage(source, target):
    target.mkdir()
    hashes = {}
    for path in sorted(source.glob("*.py")):
        if path.name == "write_param_card.py" or path.name.startswith("."):
            continue
        require(path.is_file() and not path.is_symlink() and path.stem.isidentifier(),
                "invalid_source_file")
        data = path.read_bytes()
        hashes[path.name] = hashlib.sha256(data).hexdigest()
        (target / path.name).write_bytes(data)
    require({"__init__.py", "particles.py", "parameters.py", "vertices.py",
             "couplings.py", "object_library.py", "function_library.py",
             "lorentz.py"} <= hashes.keys(), "incomplete_ufo")
    return hashes


def physical_states(particles):
    states = {}
    for p in particles:
        if p.spin < 0 or getattr(p, "GhostNumber", 0) or not getattr(p, "propagating", True):
            continue
        if any(getattr(p, flag, False) for flag in ("goldstone", "goldstoneboson", "GoldstoneBoson")):
            continue
        code = p.pdg_code
        require(type(code) is int and code != 0, "invalid_pdg")
        if abs(code) in SM:
            continue
        require(code not in states, "duplicate_ufo_pdg")
        states[code] = p
    require(states, "no_new_physical_states")
    result = {}
    for code in sorted({abs(k) for k in states}):
        require(code in states, "missing_positive_pdg")
        p = states[code]
        separate = p.name != p.antiname
        require((-code in states) == separate, "inconsistent_antiparticle")
        if separate:
            anti = states[-code]
            require(anti.name == p.antiname and anti.antiname == p.name
                    and anti.mass.name == p.mass.name and anti.width.name == p.width.name
                    and anti.spin == p.spin and anti.charge == -p.charge
                    and anti.color == (-p.color if abs(p.color) in (3, 6) else p.color),
                    "inconsistent_antiparticle_fields")
        result[code] = [3 * float(p.charge), p.spin, p.color, int(separate)]
    return result


def read_blocks(text):
    """Read the actual serialized fields, rejecting repeated keys before MG5 parses them."""
    mass, width, quantum = {}, {}, {}
    block = None
    for raw in text.splitlines():
        row = raw.partition("#")[0].lower().split()
        if not row:
            continue
        if row[0] == "block":
            block = mass if row[1] == "mass" else None
            if row[1] == "qnumbers":
                code = int(row[2])
                require(code > 0 and code not in quantum, "invalid_qnumbers_pdg")
                block = quantum[code] = {}
            continue
        if row[0] == "decay":
            block = None
            dest, row = width, row[1:]
        elif block is not None:
            dest = block
        else:
            continue
        key, value = row
        key, value = int(key), float(value.replace("d", "e"))
        require(key not in dest and math.isfinite(value), "duplicate_or_nonfinite_field")
        dest[key] = value
    return mass, width, quantum


def evaluate(args, folder, report):
    mg5 = args.mg5.resolve(strict=True)
    require(re.search(r"(?m)^version\s*=\s*3\.5\.17\s*$", (mg5 / "VERSION").read_text()),
            "wrong_mg5_version")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(mg5))
    from models import import_ufo, model_reader, write_param_card
    for module in (import_ufo, model_reader, write_param_card):
        require(Path(module.__file__).resolve().parent == mg5 / "models", "unexpected_mg5_module")
    # Disable MG5's name-based lookup fallback. Only this local directory is eligible.
    import_ufo.import_model_from_db = lambda *args, **kwargs: False
    staged = folder / "particael_staged_ufo"
    report["python_sha256"] = stage(args.ufo, staged)
    report["stage"] = "import"
    model = import_ufo.import_model(str(staged), restrict=False)
    raw = sys.modules[staged.name]
    require(Path(raw.__file__).resolve() == staged / "__init__.py", "wrong_ufo_import")
    expected = physical_states(raw.all_particles)
    imported = {abs(p["pdg_code"]) for p in model["particles"]
                if p["type"] not in ("ghost", "goldstone") and p["line"] is not None
                and abs(p["pdg_code"]) not in SM}
    require(imported == expected.keys(), "ufo_reader_pdg_mismatch")
    report["stage"] = "defaults"
    reader = model_reader.ModelReader(deepcopy(model))
    reader.set_parameters_and_couplings()
    rows = report["particles"] = []
    for code, fields in expected.items():
        values = [reader.get_mass(code), reader.get_width(code)]
        require(all(math.isfinite(x) for x in fields + values), "nonfinite_reference")
        rows.append(dict(pdg=code, ufo_qnumbers=fields, reader_mass=values[0], reader_width=values[1]))

    report["stage"] = "write"
    stream = io.StringIO()
    write_param_card.ParamCardWriter(model, stream)
    text = stream.getvalue()
    mass, width, quantum = read_blocks(text)
    report["stage"] = "compare"
    require(set(quantum) <= {p.pdg_code for p in raw.all_particles}, "unknown_qnumbers_pdg")
    for row in rows:
        code = row["pdg"]
        q = quantum.get(code, {})
        actual = [q.get(i) for i in range(1, 5)]
        row.update(card_qnumbers=actual, card_mass=mass.get(code), card_width=width.get(code))
        # The pinned writer serializes charge with %g and MASS / DECAY with %e.
        fields = row["ufo_qnumbers"]
        row["checks"] = dict(
            keys=set(q) == {1, 2, 3, 4},
            charge=actual[0] == float("%g" % fields[0]),
            spin=actual[1] == fields[1], color=actual[2] == fields[2],
            antiparticle=actual[3] == fields[3],
            mass=mass.get(code) == float("%e" % row["reader_mass"]),
            width=width.get(code) == float("%e" % row["reader_width"]))
    require(all(all(row["checks"].values()) for row in rows), "card_mismatch")
    report["stage"] = "reload"
    scratch = folder / "param_card.dat"
    scratch.write_bytes(text.encode())
    model_reader.ModelReader(model).set_parameters_and_couplings(str(scratch))
    require(scratch.read_bytes() == text.encode(), "card_changed_on_reload")
    return text.encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("mg5", "ufo", "output", "report"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    if not re.fullmatch("[A-Za-z0-9_]+", args.ufo.name):
        parser.error("Use a Particael model ID as the UFO directory name.")
    targets = (args.output, args.report)
    if (args.output.resolve() == args.report.resolve()
            or any(p.exists() or p.is_symlink() or not p.parent.is_dir()
                   or any(root.resolve() in p.resolve().parents for root in (args.ufo, args.mg5))
                   for p in targets)):
        parser.error("Use distinct fresh paths in existing directories outside both inputs.")
    report = dict(model=args.ufo.name, mg5=VERSION, stage="setup", passed=False)
    try:
        with tempfile.TemporaryDirectory() as temp:
            args.mg5 = args.mg5.resolve()
            args.ufo = args.ufo.absolute()
            folder = Path(temp).resolve()
            with chdir(folder):
                data = evaluate(args, folder, report)
        report["stage"] = "save"
        with args.output.open("xb") as out:
            out.write(data)
        report.update(stage="complete", passed=True, card_sha256=hashlib.sha256(data).hexdigest())
    except (Exception, SystemExit) as error:
        report["error"] = str(error) if isinstance(error, CardError) else type(error).__name__
    with args.report.open("x", encoding="utf-8") as out:
        json.dump(report, out, indent=2, allow_nan=False)
        out.write("\n")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
