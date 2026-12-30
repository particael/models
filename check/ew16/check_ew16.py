"""Independent tree-level predictions for EW16. No model or generator imports."""
import hashlib
import json
import math
import sys
from pathlib import Path

PLAN_SHA256 = "3f9a37c72ef304ebbcb507ac82314a1006750fcfb191511a5b8841cbee73e628"
PB = 389379365.6


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Repeated JSON field")
    return obj


def predictions(plan):
    p = plan["inputs"]
    alpha = 1 / p["aEWM1"]
    mz = p["MZ"]
    sw2 = (1 - math.sqrt(1 - 4*math.pi*alpha/(math.sqrt(2)*p["Gf"]*mz**2))) / 2
    mw = mz * math.sqrt(1-sw2)
    s = plan["sqrt_s_GeV"]**2
    beta = math.sqrt(1 - 4*plan["mass_GeV"]**2/s)
    zprop = s / complex(s-mz**2, mz*p["WZ"])
    wprop = s / complex(s-mw**2, mw*p["WW"])
    for model in plan["models"]:
        j = (model["dimension"] - 1)/2
        for channel in ("nc", "cc"):
            reaction = model[channel]
            if channel == "nc":
                # Vector final current, initial up-quark chiralities L and R.
                t = reaction["T3"]
                q = t + model["Y"]
                zf = (t-q*sw2) / (sw2*(1-sw2))
                amplitudes = [2*q/3 + zprop*zf*(a-2*sw2/3) for a in (0.5, 0)]
            else:
                # Only left-handed incoming quarks couple to W+.
                t = reaction["lower_T3"]
                ladder = math.sqrt((j-t)*(j+t+1))
                amplitudes = [p["Vud"]*wprop*ladder/(2*sw2), 0]
            factor = (4*math.pi*alpha)**2 * sum(abs(a)**2 for a in amplitudes)/6
            msq = [factor * (2-beta**2*(1-z*z)) for z in plan["cos_theta"]]
            # Integrate analytically, independently of the sampled angles.
            sigma = PB * beta/(32*math.pi*s) * factor * 4*(1-beta**2/3)
            yield dict(id=model["id"], channel=channel, process=reaction["process"],
                       msq=msq, sigma_pb=sigma)


def compare(plan, rows):
    if not isinstance(rows, list):
        raise ValueError("Expected a JSON list")
    expected = {(r["id"], r["channel"]): r for r in predictions(plan)}
    reports = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected one object per measurement")
        key = row["id"], row["channel"]
        if key not in expected:
            raise ValueError("Unknown or duplicate channel")
        ref = expected.pop(key)
        if row["process"] != ref["process"]:
            raise ValueError("Process mismatch for " + str(key))
        if not isinstance(row["msq"], list) or len(row["msq"]) != 2:
            raise ValueError("Two spin- and colour-averaged squared amplitudes required")
        delta = {}
        for name, x, target in zip(("msq_minus", "msq_plus", "sigma_pb"),
                                   [*row["msq"], row["sigma_pb"]], [*ref["msq"], ref["sigma_pb"]]):
            if type(x) not in (float, int) or not math.isfinite(x) or x < 0:
                raise ValueError("Invalid measurement for " + str(key))
            error = abs(x/target - 1)
            if not math.isfinite(error):
                raise ValueError("Non-finite deviation")
            delta[name] = error
        reports.append(dict(id=key[0], channel=key[1], relative_errors=delta,
                            passed=max(delta.values()) <= plan["relative_tolerance"]))
    if expected:
        raise ValueError("Missing channels " + str(sorted(expected)))
    return reports


def main(args):
    raw = Path(__file__).with_name("plan.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != PLAN_SHA256:
        raise ValueError("Unexpected EW16 plan digest")
    plan = json.loads(raw, object_pairs_hook=unique)
    if args == ["--reference"]:
        print(json.dumps({"predictions": list(predictions(plan))}, indent=2))
        return 0
    if len(args) != 1:
        raise ValueError("Usage: check_ew16.py --reference | measurements.json")
    data = json.loads(Path(args[0]).read_bytes(), object_pairs_hook=unique)
    results = compare(plan, data)
    passed = all(r["passed"] for r in results)
    print(json.dumps(dict(version=plan["version"], plan_sha256=PLAN_SHA256,
                          passed=passed, comparisons=results), indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as exc:
        print("Invalid input:", exc, file=sys.stderr)
        sys.exit(2)
