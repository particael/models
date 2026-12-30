# uretec_acfm21_fiiibm56

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_psu_P1 | cross section / kernel | 1 | 1 | 0.997643727 | 0.0057469778 | pass |
| qcd_qq_psu_P1 | cross section / kernel | 1 | 1 | 0.99999939 | 0.00137906233 | pass |
| qcd_gg_psu_P2 | cross section / kernel | 1 | 1 | 1.00098559 | 0.00467104937 | pass |
| qcd_qq_psu_P2 | cross section / kernel | 1 | 1 | 0.999944594 | 0.00151952635 | pass |
| qcd_gg_psd_P1 | cross section / kernel | 1 | 1 | 0.999733165 | 0.00588436187 | pass |
| qcd_qq_psd_P1 | cross section / kernel | 1 | 1 | 1.00008586 | 0.00134992132 | pass |
| qcd_gg_pla_P1 | cross section / kernel | 1 | 1 | 0.999362453 | 0.00386786281 | pass |
| qcd_qq_pla_P1 | cross section / kernel | 1 | 1 | 1.00023632 | 0.00217262573 | pass |
| qcd_gg_pla_P2 | cross section / kernel | 1 | 1 | 0.999280092 | 0.00336453251 | pass |
| qcd_qq_pla_P2 | cross section / kernel | 1 | 1 | 1.00003318 | 0.00223551192 | pass |
| qcd_gg_plb_P1 | cross section / kernel | 1 | 1 | 0.998652025 | 0.0039755852 | pass |
| qcd_qq_plb_P1 | cross section / kernel | 1 | 1 | 1.00003225 | 0.00231699571 | pass |
| qcd_gg_plc_P1 | cross section / kernel | 1 | 1 | 0.997429157 | 0.00390712621 | pass |
| qcd_qq_plc_P1 | cross section / kernel | 1 | 1 | 0.999802673 | 0.00213639495 | pass |
| ew_psd | cross section | pb | 0.0986500687 | 0.098497 ± 5.947838e-05 | 0.00281157944 | pass |
| ew_W_F | cross section | pb | 0.218192862 | 0.218331 ± 0.0001589193 | 0.00318364731 | pass |
| ew_pqpp | cross section | pb | 0.0134985095 | 0.0135042 ± 5.837974e-06 | 0.00229692407 | pass |
| ew_W_PQ | cross section | pb | 0.0197236486 | 0.019719 ± 8.897478e-06 | 0.00235364035 | pass |
| ew_plc | cross section | pb | 0.0320549384 | 0.032047 ± 1.350717e-05 | 0.00226444004 | pass |
| ew_W_PL | cross section | pb | 0.0591709457 | 0.059185 ± 2.5028e-05 | 0.00226863225 | pass |
| qcd_gg_psu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00122858 | 0.00622198009 | pass |
| qcd_qq_psu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00025106 | 0.00173795334 | pass |
| qcd_gg_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999133335 | 0.00435929496 | pass |
| qcd_qq_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00007013 | 0.00280094423 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
