# scalar_quadruplet_y3h

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| s4y3h_NC_s4a1 | cross section | pb | 0.0128130383 | 0.012814 ± 5.1172e-06 | 0.0021980334 | pass |
| s4y3h_NC_s4a4 | cross section | pb | 0.00913805552 | 0.0091408 ± 3.8747e-06 | 0.00227167206 | pass |
| s4y3h_CC_s4a3_s4a4 | cross section | pb | 0.0124813714 | 0.012486 ± 4.9444e-06 | 0.00218798654 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 0903.3381v1, 1307.1711v2, 1605.02601v2, 1806.11281v2, 2008.06821v2, 2112.11742v2, 2204.03667v2, 2406.17850v2, hep-ph/0512090v4.
