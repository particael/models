# quadruplet_ym5h

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

The photon-only limit of hep-ph/0108097v1 Eq. (3.6) gives the primary cross sections at 1000 GeV. The ratio of the two measurements must agree with its reference within three combined standard errors. The supplementary Z and W comparisons use the full neutral current or the charged-current substitution of Eq. (3.6). For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| photon-1 | cross section | pb | 0.187181035 | 0.18717 ± 1.4226e-05 | 0.00122801731 | pass |
| photon-2 | cross section | pb | 0.105289332 | 0.10527 ± 8.9109e-06 | 0.00125394414 | pass |
| ratio | cross section ratio | 1 | 1.77777778 | 1.77799943 | — | pass |
| vll_quadruplet_ym5h__NC0 | cross section | pb | 0.158464294 | 0.15848 ± 1.1345e-05 | 0.00121475896 | pass |
| vll_quadruplet_ym5h__NC1 | cross section | pb | 0.248297207 | 0.2483 ± 2.1171e-05 | 0.00125579138 | pass |
| vll_quadruplet_ym5h__CC2 | cross section | pb | 0.183060113 | 0.18305 ± 1.3879e-05 | 0.00122746244 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1307.1711v2, 2201.09645, hep-ph/0108097v1.
