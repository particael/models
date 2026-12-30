# uretec_ll1

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| LL1_e_NC_FM | cross section | pb | 0.0248878769 | 0.02489 ± 3.199e-06 | 0.00138557654 | pass |
| LL1_e_NC_FN | cross section | pb | 0.0177496387 | 0.01775 ± 2.272e-06 | 0.001384 | pass |
| LL1_e_CC | cross section | pb | 0.0727309541 | 0.07273 ± 8.989e-06 | 0.00137078235 | pass |
| LL1_f_mu | f- > mu- s0 | GeV | 3.5093665 | 3.509366 | 1e-05 | pass |
| LL1_f_mu | f0 > vm s0 | GeV | 3.5093665 | 3.509366 | 1e-05 | pass |
| LL1_f_mu | total width of f- | GeV | 3.5093665 | 3.509366 | — | pass |
| LL1_f_mu | total width of f0 | GeV | 3.5093665 | 3.509366 | — | pass |
| LL1_f_mu | total width of s0 | GeV | 0 | 0 | — | pass |
| LL1_f_e_tau | f- > e- s0 | GeV | 0.528929849 | 0.528929841 | 1e-05 | pass |
| LL1_f_e_tau | f- > ta- s0 | GeV | 1.46924682 | 1.46924716 | 1e-05 | pass |
| LL1_f_e_tau | f0 > ve s0 | GeV | 0.528929849 | 0.528929771 | 1e-05 | pass |
| LL1_f_e_tau | f0 > vt s0 | GeV | 1.46924958 | 1.46924923 | 1e-05 | pass |
| LL1_f_e_tau | total width of f- | GeV | 1.99817667 | 1.998177 | — | pass |
| LL1_f_e_tau | total width of f0 | GeV | 1.99817943 | 1.998179 | — | pass |
| LL1_f_e_tau | total width of s0 | GeV | 0 | 0 | — | pass |
| LL1_f_closed | total width of f- | GeV | 0 | 0 | — | pass |
| LL1_f_closed | total width of f0 | GeV | 0 | 0 | — | pass |
| LL1_f_closed | total width of s0 | GeV | 0 | 0 | — | pass |
| LL1_f_portal | h > s0 s0 | GeV | 0.00115784397 | 0 | 1e-05 | fail |
| LL1_f_portal | total width of s0 | GeV | 0 | 0 | — | pass |
| LL1_f_portal_amended | H > s0 s0 | GeV | 0.00115784397 | 0.00115784379 | 1e-05 | pass |
| LL1_f_portal_amended | H > s0 s0 | GeV | 0.00115784397 | 0.00115784379 | 1e-05 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1703.09237v2, 1804.00009v2, 2112.11742v2, 2406.17850v2.

## Earlier attempts

Both portal checks failed because the output retained default fermion decay entries that had not been recalculated at zero Yukawa coupling. The reference also used lowercase h for a Higgs named H in the model. The amended runs kept both parameter points, used the correct Higgs name and recalculated all relevant decay blocks, including the charged and neutral fermions. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

Both portal checks failed because the output retained default fermion decay entries that had not been recalculated at zero Yukawa coupling. The reference also used lowercase h for a Higgs named H in the model. The amended runs kept both parameter points, used the correct Higgs name and recalculated all relevant decay blocks, including the charged and neutral fermions. See the `previous_attempts` field in [the results](results.json).
