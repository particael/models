# doublet_dirac_ym5h

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

The photon-only limit of hep-ph/0108097v1 Eq. (3.6) gives the primary cross sections at 1000 GeV. The ratio of the two measurements must agree with its reference within three combined standard errors. The supplementary Z and W comparisons use the full neutral current or the charged-current substitution of Eq. (3.6). For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| photon-1 | cross section | pb | 0.105289332 | 0.10528 ± 8.1138e-06 | 0.00123120631 | pass |
| photon-2 | cross section | pb | 0.0467952588 | 0.046797 ± 3.8213e-06 | 0.00124497083 | pass |
| ratio | cross section ratio | 1 | 2.25 | 2.24971686 | — | pass |
| vll_doublet_ym5h__NC0 | cross section | pb | 0.0665230176 | 0.066525 ± 5.221e-06 | 0.00123544532 | pass |
| vll_doublet_ym5h__NC1 | cross section | pb | 0.0964673219 | 0.096472 ± 7.3925e-06 | 0.00122988536 | pass |
| vll_doublet_ym5h__CC2 | cross section | pb | 0.0727309541 | 0.072725 ± 9.4455e-06 | 0.00138963905 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

The archived primary criteria cover LO only.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1705.01489v1, 2309.11562v2, hep-ph/0108097v1, hep-ph/0512090v4.
