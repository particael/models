"""Run all checks on one UFO folder and assemble the result."""
import time

from . import __version__
from .conjugate import THRESHOLD, build_points, scan
from .diagnose import classify
from .gauge import charge_checks, gauge_checks
from .model import Model
from .structures import clear_caches


def run(path, tmpdir=None, gauge=True):
    t0 = time.time()
    clear_caches()
    model = Model(path, tmpdir)
    points, k_info = build_points(model)
    pairs, skipped = scan(model, points)
    items = classify(model, pairs, points, k_info)
    items += charge_checks(model)
    gauge_info = {}
    if gauge:
        g_items, gauge_info = gauge_checks(model, points[0])
        items += g_items
    findings = [i for i in items if i["kind"] in ("inconsistency", "undetermined")]
    notes = [i for i in items if i["kind"] == "convention"]
    checked = [r for r in pairs if r.get("partner") is not None]
    nonzero = [r for r in checked if not r.get("zero")]
    rounding_only = [r for r in checked if r.get("raw_deviation", 0) >= THRESHOLD and r["deviation_unconstrained"] < THRESHOLD]
    ghosts = sum(len(s["vertices"]) for s in skipped if s["reason"].startswith("ghost"))
    other_skipped = [s for s in skipped if not s["reason"].startswith("ghost")]
    result = {
        "tool": "particael-check", "version": __version__, "model": model.name, "path": model.path,
        "summary": {
            "particles": len(model.particles), "vertices": len(model.vertices), "pairs_checked": len(checked),
            "pairs_nonzero": len(nonzero), "self_conjugate_pairs": sum(1 for r in checked if r.get("self_conjugate")),
            "reversed_order_pairs": sum(1 for r in checked if r.get("reversed_fermion_order")),
            "vertices_without_partner": sum(1 for r in pairs if r.get("partner") is None),
            "ghost_vertices_skipped": ghosts,
            "other_vertices_skipped": sum(len(s["vertices"]) for s in other_skipped),
            "pairs_within_rounding": len(rounding_only),
            "largest_deviation": max((r["deviation"] for r in pairs), default=0.0),
            "findings": len(findings), "notes": len(notes), "seconds": round(time.time() - t0, 2)},
        "points": [{"label": p.label, "kind": p.kind, "built": p.ns is not None,
                    "real_parameters_complex": p.real_violations, "failed": getattr(p, "failed", None)}
                   for p in points],
        "constraints": k_info, "gauge_reference": gauge_info, "renamed_keywords": model.renamed_keywords,
        "findings": findings, "notes": notes, "skipped": other_skipped,
        "pairs": [_pair_row(r) for r in pairs],
    }
    return result


def _pair_row(r):
    out = {"vertices": r["vertices"], "particles": r["particles"], "partner": r.get("partner"),
           "deviation": r.get("deviation"), "deviation_unconstrained": r.get("deviation_unconstrained")}
    if r.get("points"):
        out["per_point"] = {k: v["dev"] for k, v in r["points"].items()}
        out["self_conjugate"] = r.get("self_conjugate")
        out["reversed_fermion_order"] = r.get("reversed_fermion_order")
        out["raw_deviation"] = r.get("raw_deviation")
        if r.get("floored"):
            out["floored"] = r["floored"]
    return out
