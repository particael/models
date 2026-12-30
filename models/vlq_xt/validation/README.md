# vlq_xt

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Vector-like quark couplings and decay widths follow arXiv:1306.0572v3 and the two-body formulas in arXiv:1102.1987 Appendix B. The K4 relative width bound is 0.001. QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| P1_s0p10_m1000 | T_Wb | GeV | 0.098014868 | 0.098014868 | 0.001 | — |
| P1_s0p10_m1000 | T_Zt | GeV | 1.65385462 | 1.65385462 | 0.001 | — |
| P1_s0p10_m1000 | T_Ht | GeV | 1.80081607 | 1.80081607 | 0.001 | — |
| P1_s0p10_m1000 | X_Wt | GeV | 3.03325708 | 3.03325708 | 0.001 | — |
| P2_s0p05_m1000 | T_Wb | GeV | 0.0243249423 | 0.0243249423 | 0.001 | — |
| P2_s0p05_m1000 | T_Zt | GeV | 0.415957255 | 0.415957255 | 0.001 | — |
| P2_s0p05_m1000 | T_Ht | GeV | 0.453614655 | 0.453614655 | 0.001 | — |
| P2_s0p05_m1000 | X_Wt | GeV | 0.767072285 | 0.767072285 | 0.001 | — |
| P3_s0p20_m1000 | T_Wb | GeV | 0.403934234 | 0.403934234 | 0.001 | — |
| P3_s0p20_m1000 | T_Zt | GeV | 6.45657153 | 6.45657153 | 0.001 | — |
| P3_s0p20_m1000 | T_Ht | GeV | 6.98498356 | 6.98498356 | 0.001 | — |
| P3_s0p20_m1000 | X_Wt | GeV | 11.5778712 | 11.5778712 | 0.001 | — |
| P4_s0p10_m1500 | T_Wb | GeV | 0.147066428 | 0.147066428 | 0.001 | — |
| P4_s0p10_m1500 | T_Zt | GeV | 5.54492448 | 5.54492448 | 0.001 | — |
| P4_s0p10_m1500 | T_Ht | GeV | 5.75796212 | 5.75796212 | 0.001 | — |
| P4_s0p10_m1500 | X_Wt | GeV | 10.6168324 | 10.6168324 | 0.001 | — |
| P5_s0p20_m700 | T_Wb | GeV | 0.282264833 | 0.282264833 | 0.001 | — |
| P5_s0p20_m700 | T_Zt | GeV | 2.20697317 | 2.20697317 | 0.001 | — |
| P5_s0p20_m700 | T_Ht | GeV | 2.60093663 | 2.60093663 | 0.001 | — |
| P5_s0p20_m700 | X_Wt | GeV | 3.67708116 | 3.67708116 | 0.001 | — |
| P6_s0p30_m500 | T_Wb | GeV | 0.473486931 | 0.473486931 | 0.001 | — |
| P6_s0p30_m500 | T_Zt | GeV | 1.63967087 | 1.63967087 | 0.001 | — |
| P6_s0p30_m500 | T_Ht | GeV | 2.22532397 | 2.22532397 | 0.001 | — |
| P6_s0p30_m500 | X_Wt | GeV | 2.30973459 | 2.30973459 | 0.001 | — |
| SM_limit | t_Wb | GeV | 1.46687687 | 1.46687687 | 1e-05 | — |
| SM_limit | h_bb | GeV | 0.00539068652 | 0.00539068652 | 1e-05 | — |
| SM_limit | Z_bb | GeV | 0.36277728 | 0.36277728 | 1e-05 | — |
| Q1_gg_TT | cross section | pb | 0.656868807 | 0.65627 ± 0.0009725345 | 0.00544573651 | pass |
| Q2_uu_TT | cross section | pb | 0.620023022 | 0.62004 ± 6.9349e-05 | 0.00133553803 | pass |
| Q3_gg_XX | cross section | pb | 0.663694736 | 0.662971 ± 0.001203883 | 0.00644767267 | pass |
| E1_uu_XX_off | cross section | pb | 0.0140392465 | 0.0140164 ± 1.177856e-05 | 0.00352102394 | pass |
| EW_udbar_XTbar_off | cross section | pb | 0.0231314495 | 0.023132 ± 2.4494e-06 | 0.00131766384 | pass |
| L1_lib_gg_TT | comparison ratio | 1 | 1 | 0.999782102 | 0.00813787804 | pass |
| L2_lib_gg_XX | comparison ratio | 1 | 1 | 1.0029217 | 0.00835653793 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1102.1987v1, 1204.1119v2, 1306.0572v3, 2112.11742v2, 2406.17850v2.
