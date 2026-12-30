# triplet_dirac_y0

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

The photon-only limit of hep-ph/0108097v1 Eq. (3.6) gives the primary cross sections at 1000 GeV. The ratio of the two measurements must agree with its reference within three combined standard errors. The supplementary Z and W comparisons use the full neutral current or the charged-current substitution of Eq. (3.6). For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| photon-1 | cross section | pb | 0.0116988147 | 0.011698 ± 8.7291e-07 | 0.00122386134 | pass |
| photon-2 | cross section | pb | 0.0139440418 | 0.013945 ± 1.763e-06 | 0.00137927573 | pass |
| ratio | cross section ratio | 1 | 0.838983051 | 0.838866977 | — | pass |
| vll_triplet_y0__NC0 | cross section | pb | 0.0609427903 | 0.06094 ± 5.1902e-06 | 0.00125550706 | pass |
| vll_triplet_y0__CC1 | cross section | pb | 0.13700352 | 0.137 ± 1.2945e-05 | 0.00128346715 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

The archived primary criteria cover LO only.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 2203.03660v1, 2204.03667v2, 2309.11562v2, hep-ph/0108097v1.
