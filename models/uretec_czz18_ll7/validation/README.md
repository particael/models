# uretec_czz18_ll7

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| LL7_e_F_NC | cross section | pb | 0.0572984148 | 0.0573 ± 7.625e-06 | 0.00139921466 | pass |
| LL7_e_F_CC | cross section | pb | 0.0727309541 | 0.07273 ± 9.121e-06 | 0.00137622714 | pass |
| LL7_e_S_NC | cross section | pb | 0.0134985095 | 0.0135 ± 5.829e-06 | 0.00229533333 | pass |
| LL7_e_S_CC | cross section | pb | 0.0197236486 | 0.01972 ± 8.074e-06 | 0.00222829615 | pass |
| LL7_default | f++ > mu+ s+ | GeV | 1.75468325 | 1.75468316 | 1e-05 | pass |
| LL7_default | f++ > vm(~) s++ | GeV | 3.5093665 | 3.50936684 | 1e-05 | pass |
| LL7_default | f+ > mu+ s0~ | GeV | 3.5093665 | 3.50936684 | 1e-05 | pass |
| LL7_default | f+ > vm(~) s+ | GeV | 1.75468325 | 1.75468316 | 1e-05 | pass |
| LL7_default | total width of f++ | GeV | 5.26404974 | 5.26405 | — | pass |
| LL7_default | total width of f+ | GeV | 5.26404974 | 5.26405 | — | pass |
| LL7_default | total width of s0 | GeV | 0 | 0 | — | pass |
| LL7_default | total width of s- | GeV | 0 | 0 | — | pass |
| LL7_default | total width of s-- | GeV | 0 | 0 | — | pass |
| LL7_f_e_tau | f++ > e+ s+ | GeV | 0.264464925 | 0.264464931 | 1e-05 | pass |
| LL7_f_e_tau | f++ > ta+ s+ | GeV | 0.73462341 | 0.734623493 | 1e-05 | pass |
| LL7_f_e_tau | f++ > ve(~) s++ | GeV | 0.528929849 | 0.528929982 | 1e-05 | pass |
| LL7_f_e_tau | f++ > vt(~) s++ | GeV | 1.46924958 | 1.46924968 | 1e-05 | pass |
| LL7_f_e_tau | f+ > e+ s0~ | GeV | 0.528929849 | 0.528929929 | 1e-05 | pass |
| LL7_f_e_tau | f+ > ta+ s0~ | GeV | 1.46924682 | 1.46924661 | 1e-05 | pass |
| LL7_f_e_tau | f+ > ve(~) s+ | GeV | 0.264464925 | 0.264464904 | 1e-05 | pass |
| LL7_f_e_tau | f+ > vt(~) s+ | GeV | 0.734624791 | 0.734624801 | 1e-05 | pass |
| LL7_f_e_tau | total width of f++ | GeV | 2.99726777 | 2.997268 | — | pass |
| LL7_f_e_tau | total width of f+ | GeV | 2.99726639 | 2.997266 | — | pass |
| LL7_f_e_tau | total width of s0 | GeV | 0 | 0 | — | pass |
| LL7_f_e_tau | total width of s- | GeV | 0 | 0 | — | pass |
| LL7_f_e_tau | total width of s-- | GeV | 0 | 0 | — | pass |
| LL7_f_closed | total width of f++ | GeV | 0 | 0 | — | pass |
| LL7_f_closed | total width of f+ | GeV | 0 | 0 | — | pass |
| LL7_f_closed | total width of s0 | GeV | 0 | 0 | — | pass |
| LL7_f_closed | total width of s- | GeV | 0 | 0 | — | pass |
| LL7_f_closed | total width of s-- | GeV | 0 | 0 | — | pass |
| LL7_f_portal_h | H > s0 s0~ | GeV | 0.00231568795 | 0.00231568708 | 1e-05 | pass |
| LL7_f_portal_h | H > s- s+ | GeV | 0.00231568795 | 0.00231568708 | 1e-05 | pass |
| LL7_f_portal_h | H > s-- s++ | GeV | 0.00231568795 | 0.00231568708 | 1e-05 | pass |
| LL7_f_portal_h | total width of f++ | GeV | 0 | 0 | — | pass |
| LL7_f_portal_h | total width of f+ | GeV | 0 | 0 | — | pass |
| LL7_f_portal_h | total width of s0 | GeV | 0 | 0 | — | pass |
| LL7_f_portal_h | total width of s- | GeV | 0 | 0 | — | pass |
| LL7_f_portal_h | total width of s-- | GeV | 0 | 0 | — | pass |
| LL7_f_splitting | s- > s0 W- | GeV | 7.79887025 | 7.79887 | 1e-05 | pass |
| LL7_f_splitting | s-- > s- W- | GeV | 1.26256577 | 1.262566 | 1e-05 | pass |
| LL7_f_splitting | total width of f++ | GeV | 0 | 0 | — | pass |
| LL7_f_splitting | total width of f+ | GeV | 0 | 0 | — | pass |
| LL7_f_splitting | total width of s0 | GeV | 0 | 0 | — | pass |
| LL7_f_splitting | total width of s- | GeV | 7.79887025 | 7.79887 | — | pass |
| LL7_f_splitting | total width of s-- | GeV | 1.26256577 | 1.262566 | — | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1804.00009v2, 2112.11742v2, 2406.17850v2.
