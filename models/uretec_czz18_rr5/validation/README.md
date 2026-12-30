# uretec_czz18_rr5

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| RR5_e_F_NC | cross section | pb | 0.0572984148 | 0.05729 ± 7.288e-06 | 0.00138163728 | pass |
| RR5_e_F_CC | cross section | pb | 0.0727309541 | 0.07273 ± 1.018e-05 | 0.00141990925 | pass |
| RR5_e_S_NC | cross section | pb | 0.00337462738 | 0.003374 ± 1.389e-06 | 0.0022350326 | pass |
| RR5_e_S_N | cross section | pb | 0.00240673067 | 0.002408 ± 8.785e-07 | 0.00209447674 | pass |
| RR5_default | f- > mu- s0r | GeV | 1.75468325 | 1.754683 | 1e-05 | pass |
| RR5_default | f- > mu- s0i | GeV | 1.75468325 | 1.754683 | 1e-05 | pass |
| RR5_default | f-- > mu- s- | GeV | 3.5093665 | 3.509366 | 1e-05 | pass |
| RR5_default | total width of f- | GeV | 3.5093665 | 3.509366 | — | pass |
| RR5_default | total width of f-- | GeV | 3.5093665 | 3.509366 | — | pass |
| RR5_default | total width of s+ | GeV | 0 | 0 | — | pass |
| RR5_default | total width of s0r | GeV | 0 | 0 | — | pass |
| RR5_default | total width of s0i | GeV | 0 | 0 | — | pass |
| RR5_f_e_tau | f- > e- s0r | GeV | 0.264464925 | 0.26446492 | 1e-05 | pass |
| RR5_f_e_tau | f- > e- s0i | GeV | 0.264464925 | 0.26446492 | 1e-05 | pass |
| RR5_f_e_tau | f- > ta- s0r | GeV | 0.73462341 | 0.73462358 | 1e-05 | pass |
| RR5_f_e_tau | f- > ta- s0i | GeV | 0.73462341 | 0.73462358 | 1e-05 | pass |
| RR5_f_e_tau | f-- > e- s- | GeV | 0.528929849 | 0.528929841 | 1e-05 | pass |
| RR5_f_e_tau | f-- > ta- s- | GeV | 1.46924682 | 1.46924716 | 1e-05 | pass |
| RR5_f_e_tau | total width of f- | GeV | 1.99817667 | 1.998177 | — | pass |
| RR5_f_e_tau | total width of f-- | GeV | 1.99817667 | 1.998177 | — | pass |
| RR5_f_e_tau | total width of s+ | GeV | 0 | 0 | — | pass |
| RR5_f_e_tau | total width of s0r | GeV | 0 | 0 | — | pass |
| RR5_f_e_tau | total width of s0i | GeV | 0 | 0 | — | pass |
| RR5_f_closed | total width of f- | GeV | 0 | 0 | — | pass |
| RR5_f_closed | total width of f-- | GeV | 0 | 0 | — | pass |
| RR5_f_closed | total width of s+ | GeV | 0 | 0 | — | pass |
| RR5_f_closed | total width of s0r | GeV | 0 | 0 | — | pass |
| RR5_f_closed | total width of s0i | GeV | 0 | 0 | — | pass |
| RR5_f_portal_h | H > s+ s- | GeV | 0.00231568795 | 0.00231568871 | 1e-05 | pass |
| RR5_f_portal_h | H > s0r s0r | GeV | 0.00115784397 | 0.00115784436 | 1e-05 | pass |
| RR5_f_portal_h | H > s0i s0i | GeV | 0.00115784397 | 0.00115784436 | 1e-05 | pass |
| RR5_f_portal_h | total width of f- | GeV | 0 | 0 | — | pass |
| RR5_f_portal_h | total width of f-- | GeV | 0 | 0 | — | pass |
| RR5_f_portal_h | total width of s+ | GeV | 0 | 0 | — | pass |
| RR5_f_portal_h | total width of s0r | GeV | 0 | 0 | — | pass |
| RR5_f_portal_h | total width of s0i | GeV | 0 | 0 | — | pass |
| RR5_f_splitting | s0r > s+ W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting | s0i > s+ W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting | total width of f- | GeV | 0 | 0 | — | pass |
| RR5_f_splitting | total width of f-- | GeV | 0 | 0 | — | pass |
| RR5_f_splitting | total width of s+ | GeV | 0 | 0 | — | pass |
| RR5_f_splitting | total width of s0r | GeV | 0.86751902 | 1.735038 | — | fail |
| RR5_f_splitting | total width of s0i | GeV | 0.86751902 | 1.735038 | — | fail |
| RR5_f_RI | s+ > s0i W+ | GeV | 0.241692513 | 0.2416925 | 1e-05 | pass |
| RR5_f_RI | s0r > s0i Z | GeV | 2.08763512 | 2.087635 | 1e-05 | pass |
| RR5_f_RI | total width of f- | GeV | 0 | 0 | — | pass |
| RR5_f_RI | total width of f-- | GeV | 0 | 0 | — | pass |
| RR5_f_RI | total width of s+ | GeV | 0.241692513 | 0.2416925 | — | pass |
| RR5_f_RI | total width of s0r | GeV | 2.08763512 | 2.087635 | — | pass |
| RR5_f_RI | total width of s0i | GeV | 0 | 0 | — | pass |
| RR5_f_splitting_amended | s0r > s+ W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0i > s+ W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0r > s- W+ | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0i > s- W+ | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0r > s+ W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0i > s+ W- | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0r > s- W+ | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |
| RR5_f_splitting_amended | s0i > s- W+ | GeV | 0.86751902 | 0.867519 | 1e-05 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1804.00009v2, 2112.11742v2, 2406.17850v2.

## Earlier attempts

The initial reference omitted the charge-conjugate decays of both self-conjugate neutral scalars to s− W+. MadGraph reported 0.867519 GeV for each missing channel. The amended reference included both channels and updated the totals. The repeat calculation used the same parameters and relative tolerance of 1e-5. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The initial reference omitted the charge-conjugate decays of both self-conjugate neutral scalars to s− W+. MadGraph reported 0.867519 GeV for each missing channel. The amended reference included both channels and updated the totals. The repeat calculation used the same parameters and relative tolerance of 1e-5. See the `previous_attempts` field in [the results](results.json).
