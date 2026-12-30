# uretec_acfm21_siib

**Archived verdict — pass** on 2026-11-25. These measurements precede PDG renumbering. They apply to the original particle table. The archive reports a structural comparison after renumbering and no numerical rerun.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_phu_P1 | cross section / kernel | 1 | 1 | 1.00008453 | 0.00366656962 | pass |
| qcd_qq_phu_P1 | cross section / kernel | 1 | 1 | 0.999993986 | 0.00222119763 | pass |
| qcd_gg_phd_P1 | cross section / kernel | 1 | 1 | 0.999711844 | 0.00374272254 | pass |
| qcd_qq_phd_P1 | cross section / kernel | 1 | 1 | 1.00007051 | 0.00219757432 | pass |
| qcd_gg_psl_P1 | cross section / kernel | 1 | 1 | 0.998596367 | 0.00603111385 | pass |
| qcd_qq_psl_P1 | cross section / kernel | 1 | 1 | 1.00003398 | 0.00137169785 | pass |
| qcd_gg_phu_P2 | cross section / kernel | 1 | 1 | 0.999759454 | 0.00343028985 | pass |
| qcd_qq_phu_P2 | cross section / kernel | 1 | 1 | 1.00003318 | 0.0021706101 | pass |
| qcd_gg_psl_P2 | cross section / kernel | 1 | 1 | 0.999638525 | 0.00544709559 | pass |
| qcd_qq_psl_P2 | cross section / kernel | 1 | 1 | 1.00006271 | 0.00156038797 | pass |
| ew_phu | cross section | pb | 0.00801373459 | 0.0080076 ± 4.685014e-06 | 0.0027552128 | pass |
| ew_phd | cross section | pb | 0.00704583789 | 0.007042 ± 2.756028e-06 | 0.0021741102 | pass |
| ew_psl | cross section | pb | 0.0168481998 | 0.0168473 ± 2.339667e-06 | 0.00141662468 | pass |
| ew_W | cross section | pb | 0.0295854729 | 0.0295883 ± 1.811138e-05 | 0.00283633869 | pass |
| qcd_gg_phu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999612627 | 0.00440590038 | pass |
| qcd_qq_phu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00007013 | 0.0027570539 | pass |
| qcd_gg_psl_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999881187 | 0.00679388745 | pass |
| qcd_qq_psl_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00036921 | 0.00176726931 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1.
