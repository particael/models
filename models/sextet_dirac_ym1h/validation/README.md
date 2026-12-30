# sextet_dirac_ym1h

**Archived verdict — pass** on 2026-11-27. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| NC_x6c6 | cross section | pb | 0.39851497 | 0.39857 ± 3.639954e-05 | 0.00127397601 | pass |
| NC_x6c1 | cross section | pb | 0.368570666 | 0.368592 ± 3.084611e-05 | 0.00125105898 | pass |
| NC_x6c3 | cross section | pb | 0.014891646 | 0.014891 ± 1.1874e-06 | 0.00123921832 | pass |
| CC_k2_8 | cross section | pb | 0.488160302 | 0.48823 ± 3.9796e-05 | 0.00124453229 | pass |
| CC_k2_5 | cross section | pb | 0.305100189 | 0.30511 ± 2.7429e-05 | 0.00126969618 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

This record covers a candidate model outside the original set. Release eligibility has not been assessed.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 2008.06821v2, hep-ph/0512090v4.
