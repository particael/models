# uretec_czz18_rr3

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| RR3_e_F_NC | cross section | pb | 0.0248878769 | 0.02489 ± 3.206e-06 | 0.00138642025 | pass |
| RR3_e_F_CC | cross section | pb | 0.0727309541 | 0.07274 ± 9.243e-06 | 0.00138120704 | pass |
| RR3_e_S_NC | cross section | pb | 0.00337462738 | 0.003375 ± 1.311e-06 | 0.00216533333 | pass |
| RR3_e_S_N | cross section | pb | 0.00240673067 | 0.002406 ± 1.02e-06 | 0.00227182045 | pass |
| RR3_default | f0 > mu- s+ | GeV | 3.5093665 | 3.509366 | 1e-05 | pass |
| RR3_default | f- > mu- s0r | GeV | 1.75468325 | 1.754683 | 1e-05 | pass |
| RR3_default | f- > mu- s0i | GeV | 1.75468325 | 1.754683 | 1e-05 | pass |
| RR3_default | total width of f0 | GeV | 3.5093665 | 3.509366 | — | pass |
| RR3_default | total width of f- | GeV | 3.5093665 | 3.509366 | — | pass |
| RR3_default | total width of s0r | GeV | 0 | 0 | — | pass |
| RR3_default | total width of s0i | GeV | 0 | 0 | — | pass |
| RR3_default | total width of s- | GeV | 0 | 0 | — | pass |
| RR3_f_e_tau | f0 > e- s+ | GeV | 0.528929849 | 0.528929841 | 1e-05 | pass |
| RR3_f_e_tau | f0 > ta- s+ | GeV | 1.46924682 | 1.46924716 | 1e-05 | pass |
| RR3_f_e_tau | f- > e- s0r | GeV | 0.264464925 | 0.26446492 | 1e-05 | pass |
| RR3_f_e_tau | f- > e- s0i | GeV | 0.264464925 | 0.26446492 | 1e-05 | pass |
| RR3_f_e_tau | f- > ta- s0r | GeV | 0.73462341 | 0.73462358 | 1e-05 | pass |
| RR3_f_e_tau | f- > ta- s0i | GeV | 0.73462341 | 0.73462358 | 1e-05 | pass |
| RR3_f_e_tau | total width of f0 | GeV | 1.99817667 | 1.998177 | — | pass |
| RR3_f_e_tau | total width of f- | GeV | 1.99817667 | 1.998177 | — | pass |
| RR3_f_e_tau | total width of s0r | GeV | 0 | 0 | — | pass |
| RR3_f_e_tau | total width of s0i | GeV | 0 | 0 | — | pass |
| RR3_f_e_tau | total width of s- | GeV | 0 | 0 | — | pass |
| RR3_f_closed | total width of f0 | GeV | 0 | 0 | — | pass |
| RR3_f_closed | total width of f- | GeV | 0 | 0 | — | pass |
| RR3_f_closed | total width of s0r | GeV | 0 | 0 | — | pass |
| RR3_f_closed | total width of s0i | GeV | 0 | 0 | — | pass |
| RR3_f_closed | total width of s- | GeV | 0 | 0 | — | pass |
| RR3_f_portal_h | H > s0r s0r | GeV | 0.00115784397 | 0.00115784436 | 1e-05 | pass |
| RR3_f_portal_h | H > s0i s0i | GeV | 0.00115784397 | 0.00115784436 | 1e-05 | pass |
| RR3_f_portal_h | H > s- s+ | GeV | 0.00231568795 | 0.00231568871 | 1e-05 | pass |
| RR3_f_portal_h | total width of f0 | GeV | 0 | 0 | — | pass |
| RR3_f_portal_h | total width of f- | GeV | 0 | 0 | — | pass |
| RR3_f_portal_h | total width of s0r | GeV | 0 | 0 | — | pass |
| RR3_f_portal_h | total width of s0i | GeV | 0 | 0 | — | pass |
| RR3_f_portal_h | total width of s- | GeV | 0 | 0 | — | pass |
| RR3_f_splitting | s- > s0r W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR3_f_splitting | s- > s0i W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR3_f_splitting | total width of f0 | GeV | 0 | 0 | — | pass |
| RR3_f_splitting | total width of f- | GeV | 0 | 0 | — | pass |
| RR3_f_splitting | total width of s0r | GeV | 0 | 0 | — | pass |
| RR3_f_splitting | total width of s0i | GeV | 0 | 0 | — | pass |
| RR3_f_splitting | total width of s- | GeV | 1.73503804 | 1.735038 | — | pass |
| RR3_f_RI | s- > s0i W- | GeV | 0.241692513 | 0.2416925 | 1e-05 | pass |
| RR3_f_RI | s0r > s0i Z | GeV | 2.08763512 | 2.087635 | 1e-05 | pass |
| RR3_f_RI | total width of f0 | GeV | 0 | 0 | — | pass |
| RR3_f_RI | total width of f- | GeV | 0 | 0 | — | pass |
| RR3_f_RI | total width of s0r | GeV | 2.08763512 | 2.087635 | — | pass |
| RR3_f_RI | total width of s0i | GeV | 0 | 0 | — | pass |
| RR3_f_RI | total width of s- | GeV | 0.241692513 | 0.2416925 | — | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1804.00009v2, 2112.11742v2, 2406.17850v2.
