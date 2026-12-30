# uretec_acfm21_fiiiam32

**Archived verdict — pass** on 2026-11-26. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_pqa_P1 | cross section / kernel | 1 | 1 | 0.999688551 | 0.003695986 | pass |
| qcd_qq_pqa_P1 | cross section / kernel | 1 | 1 | 0.999534834 | 0.00221992114 | pass |
| qcd_gg_pqb_P1 | cross section / kernel | 1 | 1 | 0.998803428 | 0.00394848707 | pass |
| qcd_qq_pqb_P1 | cross section / kernel | 1 | 1 | 1.00068271 | 0.00214556647 | pass |
| qcd_gg_pqb_P2 | cross section / kernel | 1 | 1 | 0.999969586 | 0.00310259849 | pass |
| qcd_qq_pqb_P2 | cross section / kernel | 1 | 1 | 1.00031369 | 0.00220746635 | pass |
| qcd_gg_pqc_P1 | cross section / kernel | 1 | 1 | 0.999280928 | 0.00377805622 | pass |
| qcd_qq_pqc_P1 | cross section / kernel | 1 | 1 | 1.000045 | 0.00209709345 | pass |
| ew_psmm | cross section | pb | 0.0572984148 | 0.0572899 ± 1.468432e-05 | 0.0017689481 | pass |
| ew_W_F | cross section | pb | 0.0727309541 | 0.072765 ± 3.013177e-05 | 0.00224229107 | pass |
| ew_pqa | cross section | pb | 0.053505122 | 0.053496 ± 2.3046e-05 | 0.00229239569 | pass |
| ew_W_PQ | cross section | pb | 0.0591709457 | 0.059145 ± 2.728016e-05 | 0.0023837261 | pass |
| ew_plmm | cross section | pb | 0.0134985095 | 0.0134991 ± 5.214347e-06 | 0.00215882103 | pass |
| ew_W_PL | cross section | pb | 0.0197236486 | 0.019724 ± 7.9215e-06 | 0.00220485196 | pass |
| qcd_gg_pqb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999822728 | 0.00418037246 | pass |
| qcd_qq_pqb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00035066 | 0.00278182081 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

This record covers a candidate model outside the original set. Release eligibility has not been assessed.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
