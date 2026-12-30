"""Command line: particael-check <UFO folder> [--json] [--output FILE] [--strict]

Exit codes: 0 no findings, 1 findings, 2 the model could not be loaded or checked.
"""
import argparse
import json
import sys

from . import __version__
from .model import LoadError


def _fmt_dev(x):
    return "%.3g" % x if isinstance(x, (int, float)) else str(x)


def text_report(res, verbose=False):
    s = res["summary"]
    lines = ["particael-check %s  model: %s" % (res["version"], res["model"]),
             "  %d particles, %d vertices; %d conjugate pairs checked (%d self-conjugate, %d with reversed fermion "
             "order), %d vertices without partner" % (s["particles"], s["vertices"], s["pairs_checked"],
                                                       s["self_conjugate_pairs"], s["reversed_order_pairs"],
                                                       s["vertices_without_partner"]),
             "  points: " + ", ".join(p["label"] + ("" if p["built"] else " (not built)") for p in res["points"])]
    if s["ghost_vertices_skipped"] or s["other_vertices_skipped"]:
        lines.append("  skipped: %d ghost vertices, %d other vertices%s" % (
            s["ghost_vertices_skipped"], s["other_vertices_skipped"], " (listed below)" if s["other_vertices_skipped"] else ""))
    if s["pairs_within_rounding"]:
        lines.append("  %d pairs deviate only within floating-point rounding (not reported)" % s["pairs_within_rounding"])
    lines.append("  result: %d finding(s), %d note(s)" % (s["findings"], s["notes"]))
    for tag, group in (("F", res["findings"]), ("N", res["notes"])):
        for i, it in enumerate(group, 1):
            lines.append("")
            head = "[%s%d] %s (%s)" % (tag, i, it["class"], it["kind"])
            lines.append(head)
            if it.get("vertices") is not None or it.get("particles"):
                v = "%s %s" % (",".join(it.get("vertices") or []), it.get("particles"))
                if it.get("partner"):
                    v += "  <->  %s %s" % (",".join(it["partner"]), it.get("partner_particles"))
                elif it.get("self_conjugate"):
                    v += "  (self-conjugate)"
                lines.append("  vertices: " + v)
            if it.get("pair_count", 1) > 1:
                lines.append("  %d vertex pairs, for example:" % it["pair_count"])
                for pr in it["pairs"][: (100 if verbose else 4)]:
                    lines.append("    %s %s <-> %s  %s" % (",".join(pr["vertices"]), pr["particles"],
                                                         pr.get("partner_particles"),
                                                         ", ".join("%s %s" % (k, _fmt_dev(v)) for k, v in
                                                                   (pr.get("per_point") or {}).items())))
            if it.get("per_point"):
                lines.append("  deviation by point: " + ", ".join("%s %s" % (k, _fmt_dev(v))
                                                                 for k, v in it["per_point"].items()))
                if it.get("floored_points"):
                    lines.append("  ignored points (rounding / numerical zero): " +
                                 ", ".join("%s (%s)" % (k, "/".join(v)) for k, v in it["floored_points"].items()))
            if it.get("evaluated_at"):
                lines.append("  couplings (values at %s):" % it["evaluated_at"])
            for side, key in (("", "couplings"), ("partner ", "partner_couplings")):
                for c in (it.get(key) or [])[: (50 if verbose else 6)]:
                    lines.append("    %s%s %s: %s = %s%s" % (side, c["vertex"], c["lorentz"], c["coupling"],
                                                            c["expression"], "  [%s]" % c["value"] if c["value"] else ""))
                if len(it.get(key) or []) > (50 if verbose else 6):
                    lines.append("    ... %d more (see --json)" % (len(it[key]) - (50 if verbose else 6)))
            lines.append("  why: " + it["explanation"])
            if it.get("structure_label"):
                lines.append("  structure: %s - %s" % (it["structure_label"], it["structure_explanation"]))
            d = it.get("details") or {}
            for k in ("caused_by", "imaginary_inputs", "treated_as_real", "matrix_relation", "held_at_zero",
                      "real_parameters_complex_at_default", "uncalibrated", "note"):
                if d.get(k):
                    lines.append("  %s: %s" % (k.replace("_", " "), d[k]))
            if d.get("one_sided"):
                o = d["one_sided"]
                lines.append("  derivative on leg %d (%s) only, not on its conjugate leg %d" % (o["leg"], o["particle"],
                                                                                                o["partner_leg"]))
            fl = d.get("flavour")
            if fl:
                for t in fl.get("transposed", []):
                    lines.append("  transposed instead of conjugated: " + t)
                for t in fl.get("missing_conjugation", []):
                    lines.append("  used without complex conjugation on both sides: " + t)
                for b, inf in fl.get("families", {}).items():
                    r = inf.get("residual") or {}
                    if isinstance(r, dict) and "residual" in r:
                        lines.append("  matrix %s is not hermitian: max|X_ij - conj(X_ji)|/max|X| = %.3g (%s)" %
                                     (b, r["residual"], ", ".join(r.get("elements", [])[:6])))
                    con = inf.get("construction")
                    if con:
                        lines.append("  %s is built as %s%s" % (b, con["pattern"], "" if con["hermitian_by_construction"]
                                                                 else "; a hermitian construction is %s" %
                                                                 con["hermitian_form"]))
            for k in ("charge_sum", "K_L", "K_R", "coefficient_over_iQ", "c_L_over_i_gs", "c_R_over_i_gs"):
                if it.get(k) is not None:
                    lines.append("  %s: %s" % (k, it[k]))
    if res["skipped"]:
        lines.append("")
        lines.append("Skipped (not evaluated; not findings):")
        for sk in res["skipped"][: (200 if verbose else 10)]:
            lines.append("  %s: %s" % (",".join(sk["vertices"]), sk["reason"]))
        if len(res["skipped"]) > (200 if verbose else 10):
            lines.append("  ... %d more" % (len(res["skipped"]) - 10))
    lines.append("")
    lines.append("This check does not prove a model correct and does not run an event generator.")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="particael-check", description="Independent structural checks for a UFO model "
                                 "(conjugate-vertex consistency, chirality, charge conservation, gauge-coupling "
                                 "normalisation). Reads the model; does not run MadGraph.")
    ap.add_argument("ufo", help="path to the UFO folder")
    ap.add_argument("--json", action="store_true", help="print the machine-readable result (JSON) instead of text")
    ap.add_argument("--output", help="also write the JSON result to this file")
    ap.add_argument("--strict", action="store_true", help="exit 1 also when there are notes or skipped vertices")
    ap.add_argument("--no-gauge", action="store_true", help="skip the gauge-coupling normalisation check")
    ap.add_argument("--verbose", action="store_true", help="longer text report")
    ap.add_argument("--tmpdir", help="directory for the temporary copy of the model")
    ap.add_argument("--version", action="version", version="particael-check " + __version__)
    a = ap.parse_args(argv)
    from .check import run
    try:
        res = run(a.ufo, tmpdir=a.tmpdir, gauge=not a.no_gauge)
    except LoadError as e:
        msg = {"tool": "particael-check", "version": __version__, "error": str(e), "path": a.ufo}
        if a.json:
            print(json.dumps(msg, indent=1))
        else:
            print("particael-check: cannot load %s: %s" % (a.ufo, e), file=sys.stderr)
        return 2
    except Exception as e:   # anything that prevents a complete check
        msg = {"tool": "particael-check", "version": __version__, "error": "%s: %s" % (type(e).__name__, e),
               "path": a.ufo}
        if a.json:
            print(json.dumps(msg, indent=1))
        else:
            print("particael-check: error while checking %s: %s: %s" % (a.ufo, type(e).__name__, e), file=sys.stderr)
        return 2
    if a.output:
        with open(a.output, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1, default=str)
    if a.json:
        print(json.dumps(res, indent=1, default=str))
    else:
        print(text_report(res, a.verbose))
    if res["findings"]:
        return 1
    if a.strict and (res["notes"] or res["skipped"]):
        return 1
    return 0
