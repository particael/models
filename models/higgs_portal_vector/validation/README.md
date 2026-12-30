# higgs_portal_vector

**Archived verdict — pass** on 2026-11-23. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

arXiv:2208.05505v2 Eq. (3.2). For x = (mV/mh)², Γ(h → VV) = λ² v² mh³ (1 − 4x + 12x²) √(1 − 4x) / (512π mV⁴). The allowed relative deviation is 0.001. The coupling-squared scaling ratio for points 3 and 2 is 25 within 0.001.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| 1 | partial Higgs width | GeV | 0.00645322217 | 0.00645322133 | 0.001 | pass |
| 2 | partial Higgs width | GeV | 0.000471504821 | 0.000471504804 | 0.001 | pass |
| 3 | partial Higgs width | GeV | 0.0117876205 | 0.0117876202 | 0.001 | pass |
| scaling | coupling scaling ratio | 1 | 25 | 25.0000001 | 0.001 | pass |
| D2-A0 | A0/B cross section ratio | 1 | 0.11584885 | 0.115995073 | 0.0144125702 | — |
| D2-A1 | A1/B cross section ratio | 1 | 0.103821275 | 0.104099947 | 0.0147211673 | — |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

For D2 the A/B ratio is compared to the invisible branching fraction. The relative bound is 0.01 + 3 times the integration errors combined in quadrature as relative errors. A0 uses the original Higgs width as a control. A1 includes the invisible width.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 2208.05505v2.
