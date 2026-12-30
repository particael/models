# uretec_t3c_m1

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| T3Cm1_e_NC_sc | cross section | pb | 0.00337462738 | 0.003375 ± 1.263e-06 | 0.00212266667 | pass |
| T3Cm1_e_NC_s0 | cross section | pb | 0.00240673067 | 0.002407 ± 9.049e-07 | 0.00212783548 | pass |
| T3Cm1_e_CC_s | cross section | pb | 0.00493091214 | 0.00493 ± 2.026e-06 | 0.00223286004 | pass |
| T3Cm1_e_NC_x | cross section | pb | 0.0684150412 | 0.0684 ± 7.062e-06 | 0.00130973684 | pass |
| T3Cm1_e_CC_x | cross section | pb | 0.13700352 | 0.137 ± 1.386e-05 | 0.00130350365 | pass |
| T3Cm1_f_yuk | s0r > e- x1+ | GeV | 1.46731325 | 1.46731319 | 1e-05 | pass |
| T3Cm1_f_yuk | s0r > e+ x1- | GeV | 1.46731325 | 1.46731319 | 1e-05 | pass |
| T3Cm1_f_yuk | s0r > ve x01 | GeV | 0.733656624 | 0.733656813 | 1e-05 | pass |
| T3Cm1_f_yuk | s0r > x01 ve~ | GeV | 0.733656624 | 0.733656813 | 1e-05 | pass |
| T3Cm1_f_yuk | s- > ve x1- | GeV | 2.9346265 | 2.93462681 | 1e-05 | pass |
| T3Cm1_f_yuk | s- > e- x01 | GeV | 1.46731325 | 1.46731319 | 1e-05 | pass |
| T3Cm1_f_yuk_closed | total width of s- | GeV | 0 | 0 | 1e-05 | pass |
| T3Cm1_f_yuk_closed | total width of s0r | GeV | 0 | 0 | 1e-05 | pass |
| T3Cm1_f_portal_l1 | H > s0r s0r | GeV | 0.00723652483 | 0.00723652345 | 1e-05 | pass |
| T3Cm1_f_portal_l1 | H > s0i s0i | GeV | 0.00723652483 | 0.00723652345 | 1e-05 | pass |
| T3Cm1_f_portal_l1 | H > s+ s- | GeV | 0.0144730497 | 0.0144730504 | 1e-05 | pass |
| T3Cm1_f_portal_l3 | H > s+ s- | GeV | 0.00668597569 | 0.00668597848 | 1e-05 | pass |
| T3Cm1_f_portal_l5 | H > s0r s0r | GeV | 0.000873302967 | 0.000873303304 | 1e-05 | pass |
| T3Cm1_f_portal_l5 | H > s0i s0i | GeV | 0.00138511633 | 0.0013851159 | 1e-05 | pass |
| T3Cm1_g_SB | x1+ > s0r e+ | GeV | 0.168250469 | 0.1682505 | 1e-05 | pass |
| T3Cm1_g_SW | x1+ > s0r e+ | GeV | 0.171030146 | 0.171030178 | 1e-05 | pass |
| T3Cm1_g_SW | x1+ > s0i e+ | GeV | 0.152992111 | 0.152992132 | 1e-05 | pass |
| T3Cm1_g_SW | x01 > s+ e- plus x01 > s- e+ | GeV | 0.336257296 | 0.33625729 | 1e-05 | pass |
| T3Cm1_g_degenerate | x1+ > s0r e+ | GeV | 0.157367558 | 0.15736755 | 1e-05 | pass |
| T3Cm1_g_degenerate | x1+ > s0i e+ | GeV | 0.157367558 | 0.15736755 | 1e-05 | pass |
| T3Cm1_g_degenerate | x01 > s+ e- plus x01 > s- e+ | GeV | 0.314735117 | 0.3147351 | 1e-05 | pass |
| T3Cm1_g_degenerate | BR x1+ > s0r e+ | 1 | 0.25 | 0.25 | 1e-06 | pass |
| T3Cm1_g_degenerate | BR x1+ > s0i e+ | 1 | 0.25 | 0.25 | 1e-06 | pass |
| T3Cm1_g_degenerate | BR x1+ > s+ ve | 1 | 0.5 | 0.5 | 1e-06 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

The initial comparisons include missing and unlisted channels. Null indicates no matching entry. The later comparison uses the amended inputs.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1605.01129v2, 1703.09237v2, 2003.04157v1, 2112.11742v2, 2406.17850v2, 2609.26876v1.

## Earlier attempts

The original electron channel had zero amplitude at the default point, so the gauge and Lorentz checks could not form ratios. A tau channel supplied a nonzero amplitude. The width checks also inherited an unintended tau coupling and used an incorrect neutrino label. The repeat runs specified all new inputs, set unused Yukawa couplings to zero and corrected the channel names while retaining the original model and reference values. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The original electron channel had zero amplitude at the default point, so the gauge and Lorentz checks could not form ratios. A tau channel supplied a nonzero amplitude. The width checks also inherited an unintended tau coupling and used an incorrect neutrino label. The repeat runs specified all new inputs, set unused Yukawa couplings to zero and corrected the channel names while retaining the original model and reference values. See the `previous_attempts` field in [the results](results.json).
