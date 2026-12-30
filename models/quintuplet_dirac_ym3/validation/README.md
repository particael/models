# quintuplet_dirac_ym3

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

The photon-only limit of hep-ph/0108097v1 Eq. (3.6) gives the primary cross sections at 1000 GeV. The ratio of the two measurements must agree with its reference within three combined standard errors. The supplementary Z and W comparisons use the full neutral current or the charged-current substitution of Eq. (3.6). For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| photon-1 | cross section | pb | 0.292470368 | 0.29248 ± 2.5731e-05 | 0.00126392574 | pass |
| photon-2 | cross section | pb | 0.187181035 | 0.18717 ± 1.4226e-05 | 0.00122801731 | pass |
| ratio | cross section ratio | 1 | 1.5625 | 1.56264359 | — | pass |
| vll_quintuplet_ym3__NC0 | cross section | pb | 0.267318471 | 0.2673 ± 2.2054e-05 | 0.00124751964 | pass |
| vll_quintuplet_ym3__NC1 | cross section | pb | 0.411051131 | 0.41101 ± 2.9093e-05 | 0.0012123525 | pass |
| vll_quintuplet_ym3__CC2 | cross section | pb | 0.244080151 | 0.24404 ± 2.1354e-05 | 0.00126250615 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1307.1711v2, 2201.09645, hep-ph/0108097v1.
