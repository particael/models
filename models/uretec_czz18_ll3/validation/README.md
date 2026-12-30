# uretec_czz18_ll3

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| LL3_e_F_NC | cross section | pb | 0.0248878769 | 0.02489 ± 3.077e-06 | 0.00137087184 | pass |
| LL3_e_F_CC | cross section | pb | 0.0727309541 | 0.07274 ± 9.871e-06 | 0.00140710751 | pass |
| LL3_e_S_NC | cross section | pb | 0.00171337625 | 0.001713 ± 6.786e-07 | 0.00218844133 | pass |
| LL3_default | s+ > f0~ mu+ | GeV | 7.01873299 | 7.018735 | 1e-05 | pass |
| LL3_default | s+ > f+ vm(~) | GeV | 7.01873299 | 7.018735 | 1e-05 | pass |
| LL3_default | total width of f0 | GeV | 0 | 0 | — | pass |
| LL3_default | total width of f- | GeV | 0 | 0 | — | pass |
| LL3_default | total width of s+ | GeV | 14.037466 | 14.03747 | — | pass |
| LL3_f_e_tau | s+ > f0~ e+ | GeV | 1.0578597 | 1.05785971 | 1e-05 | pass |
| LL3_f_e_tau | s+ > f0~ ta+ | GeV | 2.9384599 | 2.93846011 | 1e-05 | pass |
| LL3_f_e_tau | s+ > f+ ve(~) | GeV | 1.0578597 | 1.05785971 | 1e-05 | pass |
| LL3_f_e_tau | s+ > f+ vt(~) | GeV | 2.93849916 | 2.93849927 | 1e-05 | pass |
| LL3_f_e_tau | total width of f0 | GeV | 0 | 0 | — | pass |
| LL3_f_e_tau | total width of f- | GeV | 0 | 0 | — | pass |
| LL3_f_e_tau | total width of s+ | GeV | 7.99267846 | 7.992678 | — | pass |
| LL3_f_closed | total width of f0 | GeV | 0 | 0 | — | pass |
| LL3_f_closed | total width of f- | GeV | 0 | 0 | — | pass |
| LL3_f_closed | total width of s+ | GeV | 0 | 0 | — | pass |
| LL3_f_portal_h | H > s+ s- | GeV | 0.00231568795 | 0.0023156876 | 1e-05 | pass |
| LL3_f_portal_h | total width of f0 | GeV | 0 | 0 | — | pass |
| LL3_f_portal_h | total width of f- | GeV | 0 | 0 | — | pass |
| LL3_f_portal_h | total width of s+ | GeV | 0 | 0 | — | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1804.00009v2, 2112.11742v2, 2406.17850v2.
