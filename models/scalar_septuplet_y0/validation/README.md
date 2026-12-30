# scalar_septuplet_y0

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| s7y0_NC_s7a1 | cross section | pb | 0.0373967122 | 0.037403 ± 1.3806e-05 | 0.00210734433 | pass |
| s7y0_NC_s7a3 | cross section | pb | 0.00415519025 | 0.0041553 ± 1.6152e-06 | 0.00216612519 | pass |
| s7y0_CC_s7a2_s7a3 | cross section | pb | 0.0416045712 | 0.041624 ± 1.7155e-05 | 0.0022364261 | pass |
| s7y0_CC_s7a3_s7a | cross section | pb | 0.0841828858 | 0.08416 ± 3.3108e-05 | 0.00218018061 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 0903.3381v1, 1307.1711v2, 1605.02601v2, 1806.11281v2, 2008.06821v2, 2112.11742v2, 2204.03667v2, 2406.17850v2, hep-ph/0512090v4.
