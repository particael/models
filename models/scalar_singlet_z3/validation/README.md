# scalar_singlet_z3

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

arXiv:1806.11281v2 Eq. (17), complex singlet. The reference width is λ² v² √(1 − 4 mS²/mh²) / (16π mh). The measured partial width is the total width times the branching fraction. The allowed relative deviation is 0.001. The coupling-squared scaling ratio for points 3 and 2 is 9 within 0.001.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| 1 | partial Higgs width | GeV | 0.000846450026 | 0.000846450191 | 0.001 | pass |
| 2 | partial Higgs width | GeV | 0.000578921986 | 0.000578921955 | 0.001 | pass |
| 3 | partial Higgs width | GeV | 0.00521029788 | 0.00521029863 | 0.001 | pass |
| scaling | coupling scaling ratio | 1 | 9 | 9.00000179 | 0.001 | pass |
| D2-A0 | A0/B cross section ratio | 1 | 0.142241274 | 0.142299578 | 0.0150518162 | — |
| D2-A1 | A1/B cross section ratio | 1 | 0.124528221 | 0.124718706 | 0.0147666516 | — |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

For D2 the A/B ratio is compared to the invisible branching fraction. The relative bound is 0.01 + 3 times the integration errors combined in quadrature as relative errors. A0 uses the original Higgs width as a control. A1 includes the invisible width.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 0903.3381v1, 1307.1711v2, 1605.02601v2, 1806.11281v2, 2008.06821v2, 2112.11742v2, 2204.03667v2, 2406.17850v2, hep-ph/0512090v4.
