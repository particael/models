# uretec_acfm21_fiib

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_psu_P1 | cross section / kernel | 1 | 1 | 1.00105274 | 0.00581321477 | pass |
| qcd_qq_psu_P1 | cross section / kernel | 1 | 1 | 1.00022421 | 0.00135521552 | pass |
| qcd_gg_psu_P2 | cross section / kernel | 1 | 1 | 1.00070632 | 0.00467537727 | pass |
| qcd_qq_psu_P2 | cross section / kernel | 1 | 1 | 1.00012176 | 0.00156035488 | pass |
| qcd_gg_psd_P1 | cross section / kernel | 1 | 1 | 0.999825937 | 0.00554841028 | pass |
| qcd_qq_psd_P1 | cross section / kernel | 1 | 1 | 1.00013774 | 0.00138666136 | pass |
| qcd_gg_pla_P1 | cross section / kernel | 1 | 1 | 1.0001777 | 0.00370985212 | pass |
| qcd_qq_pla_P1 | cross section / kernel | 1 | 1 | 1.00060619 | 0.00223142518 | pass |
| qcd_gg_pla_P2 | cross section / kernel | 1 | 1 | 1.00010748 | 0.00291231396 | pass |
| qcd_qq_pla_P2 | cross section / kernel | 1 | 1 | 1.00024356 | 0.00224877655 | pass |
| ew_psu | cross section | pb | 0.0591012926 | 0.059067 ± 4.414022e-05 | 0.00324187211 | pass |
| ew_W_F | cross section | pb | 0.218192862 | 0.218048 ± 0.000141885 | 0.00295211605 | pass |
| ew_pla | cross section | pb | 0.00228450167 | 0.0022832 ± 9.872661e-07 | 0.00229721369 | pass |
| qcd_gg_psu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00094924 | 0.00622502351 | pass |
| qcd_qq_psu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00042828 | 0.00176724514 | pass |
| qcd_gg_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999960606 | 0.00405790668 | pass |
| qcd_qq_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00028052 | 0.00281006997 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

 This record covers a candidate model outside the original set. Release eligibility has not been assessed.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.

## Earlier attempts

The first width jobs stopped because the cards included lL2, a redundant parameter absent from the generated model. The corrected cards and reference used only independent terms, and the width jobs were repeated. A separate test classified the model as a duplicate by pooling interactions from several models. The revised test compared against one model at a time and passed without a new physics run. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The first width jobs stopped because the cards included lL2, a redundant parameter absent from the generated model. The corrected cards and reference used only independent terms, and the width jobs were repeated. A separate test classified the model as a duplicate by pooling interactions from several models. The revised test compared against one model at a time and passed without a new physics run. See the `previous_attempts` field in [the results](results.json).
