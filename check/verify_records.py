"""Verify the Particael snapshot and recompute references without importing UFOs."""
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from ew16 import check_ew16
from pair.reference import expected_pb
from width import check_width


def require(value, context):
    if not value:
        raise ValueError(str(context))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read(path):
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), f"Repeated key in {path.name}")
        return result

    def invalid(x):
        raise ValueError("Non-finite number " + x)

    return json.loads(path.read_bytes(), object_pairs_hook=unique, parse_constant=invalid)


def verify_integrity():
    entries = (ROOT / "RECORDS.sha256").read_text().splitlines()
    covered = set()
    for line in entries:
        value, name = line.split("  ", 1)
        path = ROOT / name
        require(name not in covered and path.resolve().is_relative_to(ROOT), name)
        require(not path.is_symlink() and path.is_file() and digest(path) == value, name)
        covered.add(name)
    for folder in ("models", "check", "docs"):
        for p in (ROOT / folder).rglob("*"):
            require(not p.is_symlink(), p)
            if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts:
                require(p.relative_to(ROOT).as_posix() in covered, f"Unlisted file {p}")
    return len(covered)


def verify_card(path, hashes, model, seen):
    d = read(path / "card.json")
    require(d["model"] == model and d["passed"] is True and d["stage"] == "complete", model)
    require(d["python_sha256"] == {k:v for k,v in hashes.items() if k != "write_param_card.py"}, model)
    require(d["particles"], model)
    for row in d["particles"]:
        code = row["pdg"]
        require(code > 0 and code not in seen, f"Duplicate or invalid PDG {code}")
        seen.add(code)
        require(set(row["checks"]) == {"keys","charge","spin","color","antiparticle","mass","width"}, code)
        require(all(x is True for x in row["checks"].values()), code)
        q, spin, colour, distinct = row["ufo_qnumbers"]
        require(row["card_qnumbers"] == [float("%g" % q), spin, colour, distinct], code)
        for key in ("mass", "width"):
            require(row["card_"+key] == float("%e" % row["reader_"+key]), code)


def verify_tree(path, hashes, index):
    d = read(path / "tree.json")
    h = sha256()
    for name, value in sorted(hashes.items()):
        h.update(name.encode() + bytes.fromhex(value))
    require(d["python_tree_sha256"] == h.hexdigest(), "Tree digest")
    require(d["passed"] is True and d["version"] == "3.5.17", "Process result")
    counts = Counter()
    require(len(d["processes"]) == index["tree_processes"], "Process count")
    for r in d["processes"]:
        require(not r["energy"]["remaining_clashes_GeV"], r["process"])
        keys = {"gauge", "lorentz_invariance", "permutation"}
        if {"a","g"} & set(r["process"].split()):
            keys.add("brs")
        require(set(r["checks"]) == keys, r["process"])
        for key, c in r["checks"].items():
            require(c["mg5_returncode"] == 0 and not c["errors"] and c["status"] == "pass", key)
            require(c["rows"] and all(t["status"] == "pass" and any(x > 0 for x in t["values"])
                                      for t in c["rows"]), key)
            if c["summary"]:
                require(c["summary"]["passed"] == c["summary"]["total"] > 0, key)
            counts[key] += 1
    require(counts["brs"] == d["brs_pass_count"] == index["brs"] >= 1, index["id"])
    require(counts.total() == index["tree_checks"], index["id"])
    return counts


def close(x, y):
    return math.isfinite(x) and math.isfinite(y) and math.isclose(x, y, rel_tol=1e-12, abs_tol=1e-15)


def verify_pair(record, model, plan):
    require(record["model"] == model and record["version"] == plan["version"], model)
    spec = plan["models"][model]
    require(all(record[k] == v for k,v in spec.items()) and record["nodes"] == plan["nodes"], model)
    inputs = record["inputs"]
    if inputs["initial"] == "photons":
        energies = [2*inputs["mass_GeV"]/math.sqrt(1-b*b) for b in plan["photon_beta"]]
        if plan["version"] == "pair-2":
            require(inputs["external_widths_GeV"] == 0, model)
    else:
        energies = plan["portal_energy_GeV"]
    require(len(record["comparisons"]) == len(energies) == 2, model)
    errors = []
    for energy, row in zip(energies, record["comparisons"]):
        reference = expected_pb(inputs, energy)
        require(close(energy, row["energy_GeV"]) and close(reference, row["expected_pb"]), model)
        require(reference > 0 and row["observed_pb"] > 0, model)
        error = abs(row["observed_pb"]/reference-1)
        require(abs(error-row["relative_error"]) < 1e-12, model)
        require(row["passed"] is (error <= plan["tolerance"]), model)
        errors.append(error)
    require(plan["tolerance"] == record["relative_tolerance"] == 1e-7, model)
    require(record["passed"] is (max(errors) <= plan["tolerance"]), model)
    return max(errors)


def verify_width(record, first, path, hashes, nodes):
    require(record["passed"] and record["measurement_sha256"] == digest(path), first["model"])
    require(all(hashes[k] == v for k,v in record["table_sha256"].items()), first["model"])
    for r, base in zip(record["comparisons"], first["comparisons"], strict=True):
        energy = base["energy_GeV"]
        val, born = check_width.predict(first["inputs"], energy, record["width_GeV"], nodes)
        require(close(r["expected_pb"], val) and close(r["born_pb"], born), record["model"])
        zero, _ = check_width.predict(first["inputs"], energy, 0, nodes)
        require(close(r["zero_width_quadrature_pb"], zero) and abs(zero/born-1) <= 1e-7, record["model"])
        require(r["observed_pb"] == base["observed_pb"] and r["energy_GeV"] == energy, record["model"])
        require(abs(base["observed_pb"]/val-1) <= 1e-7 and r["passed"] is True, record["model"])


def verify_ew():
    folder = HERE / "ew16"
    plan = read(folder / "plan.json")
    require(digest(folder / "plan.json") == check_ew16.PLAN_SHA256, "EW plan")
    rows = read(folder / "measurements.json")
    expected = list(check_ew16.predictions(plan))
    results = check_ew16.compare(plan, rows)
    require(all(v["passed"] for v in results) and len(results) == 16, "EW16")
    require([(v["id"], v["channel"]) for v in expected] ==
            [(v["id"], v["channel"]) for v in read(folder / "predictions.json")["predictions"]], "EW16")
    return {v["id"] for v in plan["models"]}


def main():
    total = verify_integrity()
    ew = verify_ew()
    index = read(ROOT / "models/index.json")
    initial = read(HERE / "pair/initial/plan.json")
    plan = read(HERE / "pair/plan.json")
    width = read(HERE / "width/comparison.json")
    finite = {r["model"]:r for r in width["results"]}
    nodes = list(check_width.gauss())
    names = {r["id"] for r in index}
    require(len(index) == len(names) == 73 and names == set(plan["models"]) == set(initial["models"]), "Index")
    require(len(finite) == 71 and width["plan_sha256"] == digest(HERE / "pair/initial/plan.json"), "Widths")
    seen, totals, checks = set(), Counter(), Counter()
    for rec in index:
        m = rec["id"]
        require(re.fullmatch("[a-z0-9_]+", m), m)
        model = ROOT / "models" / m
        path = model / "validation"
        recipe = model / "recipe"
        src = read(recipe / "inputs.json")
        require(src["id"] == m and src["distributed_file"] == rec["input"], m)
        require(digest(model / "model" / rec["input"]) == src["distributed_sha256"], m)
        if src["requires_assembly"]:
            require(read(recipe / "assembly.json")["template_sha256"] == src["distributed_sha256"], m)
            totals["templates"] += 1
        hashes = {}
        for line in (recipe / "UFO.sha256").read_text().splitlines():
            value, f = line.split("  ", 1)
            require(f not in hashes and re.fullmatch(r"[A-Za-z_0-9]+\.py", f), m)
            hashes[f] = value
        totals["sources"] += len(hashes)
        verify_card(path, hashes, m, seen)
        checks.update(verify_tree(path, hashes, rec))
        struct = read(path / "structural.json")
        require(struct["model"] == m and not any(struct[k] for k in ("findings","notes","skipped")), m)
        require(all(r["built"] and not r["failed"] for r in struct["points"]), m)
        totals["pairs"] += struct["summary"]["pairs_checked"]
        first = read(path / "pair-initial.json")
        current = read(path / "pair.json")
        verify_pair(first, m, initial)
        maximum = verify_pair(current, m, plan)
        require(current["passed"] and abs(maximum-rec["max_relative_error"]) < 1e-12, m)
        totals["initial_miss"] += int(not first["passed"])
        if first["inputs"]["initial"] == "photons":
            verify_width(finite[m], first, path / "pair-initial.json", hashes, nodes)
        results = read(path / "results.json")
        points = read(model / "parameter_points/points.json")
        if m in ew:
            require(points["id"] == m and len(results["comparisons"]) == 2, m)
            continue
        require(results["model"] == points["model"] == m and results["archived_verdict"] == "pass", m)
        require(results["identity"]["archived_particle_table_sha256"] == hashes["particles.py"], m)
        if src["pdg_migrated"]:
            migration = read(recipe / "pdg-migration.json")
            require(migration["old_to_new_pdg"] == results["identity"]["old_to_new_PDG"], m)
            totals["migrations"] += 1
        for row in results["comparisons"]:
            require(row["point"] in points["points"], m)
            totals["archived_rows"] += 1
            totals["prior_fail"] += int(row.get("decision") == "fail")
    require(len(seen) == 280 and len(ew) == 8, "Particle or EW count")
    require(checks == {"gauge":333, "permutation":333, "lorentz_invariance":333, "brs":108}, checks)
    require(totals == dict(templates=9, sources=948, pairs=9685, initial_miss=27,
                           migrations=7, archived_rows=1783, prior_fail=10), totals)
    slr = read(HERE / "slr/SLR-results.json")
    require(len(slr) == 4, "SLR model count")
    for model, result in slr.items():
        pos = result["candidate"]
        recipe = ROOT / "models" / model / "recipe"
        source = read(recipe / "inputs.json")
        require(pos["sha256"]["input"] == source["source_sha256"], model)
        checked = read(recipe.parent / "validation/card.json")["python_sha256"]
        require(all(checked[f] == v for f, v in pos["sha256"].items() if f != "input"), model)
        require(pos["criterion_sha256"] == digest(HERE / "slr/SLR-criterion.md"), model)
        require(pos["passed"] and not result["previous"]["passed"], model)
        require(pos["synthetic_order_two"]["retained"] == result["previous"]["exported"]["retained"] == 0, model)
    require(sum(d["candidate"]["exported"]["retained"] for d in slr.values()) == 18, "SLR pairs")
    print(f"Verified {total} files, {len(index)} model records and {len(seen)} particle identifiers.")
    print("Verified 1,107 process checks, 146 Born rates, 142 fixed-width rates and the EW16 and SLR controls.")
    print("Record verification only. No UFO or MadGraph code was executed.")


if __name__ == "__main__":
    main()
