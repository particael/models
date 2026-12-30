# uretec_czz18_rr4

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| RR4_e_F_NC | cross section | pb | 0.0248878769 | 0.02489 ± 3.255e-06 | 0.00139232624 | pass |
| RR4_e_F_CC | cross section | pb | 0.0727309541 | 0.07274 ± 1.026e-05 | 0.00142315095 | pass |
| RR4_e_S_NC | cross section | pb | 0.00776927658 | 0.007774 ± 2.901e-06 | 0.0021195009 | pass |
| RR4_e_S_CC | cross section | pb | 0.00986182429 | 0.009856 ± 3.918e-06 | 0.00219257305 | pass |
| RR4_default | s-- > f- mu- | GeV | 7.01873299 | 7.018733 | 1e-05 | pass |
| RR4_default | s- > f0~ mu- | GeV | 7.01873299 | 7.018733 | 1e-05 | pass |
| RR4_default | total width of f+ | GeV | 0 | 0 | — | pass |
| RR4_default | total width of f0 | GeV | 0 | 0 | — | pass |
| RR4_default | total width of s- | GeV | 7.01873299 | 7.018733 | — | pass |
| RR4_default | total width of s-- | GeV | 7.01873299 | 7.018733 | — | pass |
| RR4_f_e_tau | s-- > f- e- | GeV | 1.0578597 | 1.05785987 | 1e-05 | pass |
| RR4_f_e_tau | s-- > f- ta- | GeV | 2.9384599 | 2.93846013 | 1e-05 | pass |
| RR4_f_e_tau | s- > f0~ e- | GeV | 1.0578597 | 1.05785987 | 1e-05 | pass |
| RR4_f_e_tau | s- > f0~ ta- | GeV | 2.9384599 | 2.93846013 | 1e-05 | pass |
| RR4_f_e_tau | total width of f+ | GeV | 0 | 0 | — | pass |
| RR4_f_e_tau | total width of f0 | GeV | 0 | 0 | — | pass |
| RR4_f_e_tau | total width of s- | GeV | 3.9963196 | 3.99632 | — | pass |
| RR4_f_e_tau | total width of s-- | GeV | 3.9963196 | 3.99632 | — | pass |
| RR4_f_closed | total width of f+ | GeV | 0 | 0 | — | pass |
| RR4_f_closed | total width of f0 | GeV | 0 | 0 | — | pass |
| RR4_f_closed | total width of s- | GeV | 0 | 0 | — | pass |
| RR4_f_closed | total width of s-- | GeV | 0 | 0 | — | pass |
| RR4_f_portal_h | H > s- s+ | GeV | 0.00231568795 | 0.00231568871 | 1e-05 | pass |
| RR4_f_portal_h | H > s-- s++ | GeV | 0.00231568795 | 0.00231568871 | 1e-05 | pass |
| RR4_f_portal_h | total width of f+ | GeV | 0 | 0 | — | pass |
| RR4_f_portal_h | total width of f0 | GeV | 0 | 0 | — | pass |
| RR4_f_portal_h | total width of s- | GeV | 0 | 0 | — | pass |
| RR4_f_portal_h | total width of s-- | GeV | 0 | 0 | — | pass |
| RR4_f_splitting | s-- > s- W- | GeV | 1.73503804 | 1.735038 | 1e-05 | pass |
| RR4_f_splitting | total width of f+ | GeV | 0 | 0 | — | pass |
| RR4_f_splitting | total width of f0 | GeV | 0 | 0 | — | pass |
| RR4_f_splitting | total width of s- | GeV | 0 | 0 | — | pass |
| RR4_f_splitting | total width of s-- | GeV | 1.73503804 | 1.735038 | — | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1804.00009v2, 2112.11742v2, 2406.17850v2.
