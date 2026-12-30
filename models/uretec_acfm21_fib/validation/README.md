# uretec_acfm21_fib

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_psi_P1 | cross section / kernel | 1 | 1 | 0.996191228 | 0.00473559843 | pass |
| qcd_qq_psi_P1 | cross section / kernel | 1 | 1 | 1.00006857 | 0.00139441793 | pass |
| qcd_gg_psi_P2 | cross section / kernel | 1 | 1 | 0.99909894 | 0.0044888321 | pass |
| qcd_qq_psi_P2 | cross section / kernel | 1 | 1 | 1.00013652 | 0.00157318945 | pass |
| qcd_gg_pla_P1 | cross section / kernel | 1 | 1 | 1.00020099 | 0.00406603521 | pass |
| qcd_qq_pla_P1 | cross section / kernel | 1 | 1 | 1.00051691 | 0.0021399434 | pass |
| qcd_gg_pla_P2 | cross section / kernel | 1 | 1 | 1.00027165 | 0.00325120235 | pass |
| qcd_qq_pla_P2 | cross section / kernel | 1 | 1 | 0.999752663 | 0.00217072811 | pass |
| qcd_gg_plb_P1 | cross section / kernel | 1 | 1 | 0.999583734 | 0.00384647108 | pass |
| qcd_qq_plb_P1 | cross section / kernel | 1 | 1 | 1.00107809 | 0.00223634858 | pass |
| ew_psi | cross section | pb | 0.00421204995 | 0.0042145 ± 3.364501e-06 | 0.00339494673 | pass |
| ew_pqp | cross section | pb | 0.00337462738 | 0.00337601 ± 1.542119e-06 | 0.00237036235 | pass |
| ew_pq0_pqa | cross section | pb | 0.00240673067 | 0.002407 ± 9.9364e-07 | 0.00223843789 | pass |
| ew_pla | cross section | pb | 0.00801373459 | 0.0080101 ± 3.192718e-06 | 0.0021957596 | pass |
| ew_W_PL | cross section | pb | 0.0295854729 | 0.029584 ± 1.1456e-05 | 0.00216170903 | pass |
| qcd_gg_psi_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999341471 | 0.00609552961 | pass |
| qcd_qq_psi_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00044305 | 0.00177666831 | pass |
| qcd_gg_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00012475 | 0.00428051225 | pass |
| qcd_qq_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999789607 | 0.00275713253 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
