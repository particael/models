# uretec_czz18_slr7

**Archived verdict — pass** on 2026-11-28. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| ew_fm | cross section | pb | 0.0248878769 | 0.024891 ± 2.990741e-06 | 0.00136046053 | pass |
| ew_W_F | cross section | pb | 0.0727309541 | 0.072732 ± 9.0388e-06 | 0.00137282627 | pass |
| ew_spp1pp | cross section | pb | 0.00776927658 | 0.0077724 ± 3.564261e-06 | 0.00237573761 | pass |
| ew_W_SL | cross section | pb | 0.00986182429 | 0.0098627 ± 3.8185e-06 | 0.00216149736 | pass |
| ew_spp2pp | cross section | pb | 0.0134985095 | 0.0134982 ± 6.054972e-06 | 0.00234572876 | pass |
| ew_W_SR | cross section | pb | 0.0197236486 | 0.019728 ± 6.6102e-06 | 0.00200520073 | pass |
| K14-2.4b-control | spp1++ > spp2++ H | GeV | 0.675184939 | 0.67518 ± 3.9397e-09 | 0.0001 | pass |
| K14-2.4b-control | sp1+ > sp2+ H | GeV | 0.346176127 | 0.34618 ± 2.0735e-09 | 0.0001 | pass |
| K14-2.4c | spp1++ > spp2++ H | GeV | 0.675184939 | 0.67518 ± 3.9411e-09 | 0.0001 | pass |
| K14-2.4c | sp1+ > sp2+ H | GeV | 0.346176127 | 0.34618 ± 2.0735e-09 | 0.0001 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

 This record covers a candidate model outside the original set. Release eligibility has not been assessed. K14 compares scalar decays to a lighter scalar and a Higgs without an order restriction. Both the original 2.4b negative control and 2.4c passed at 1e-4. This check cannot distinguish the two coupling orders. No colour-matched K10 library comparison was performed.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1804.00009v2, 2112.11742v2, 2406.17850v2.

## Earlier attempts

The first width calculation stopped at l3SR because the input card included three redundant parameters absent from the model. Removing l3SR, s3SR and sLR3 allowed the width calculation to run with unchanged reference values. A later regeneration changed the QED order of Atri from 2 to 1 and repeated the checks. The added scalar decay test passed for both versions and could not distinguish the two orders. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The first width calculation stopped at l3SR because the input card included three redundant parameters absent from the model. Removing l3SR, s3SR and sLR3 allowed the width calculation to run with unchanged reference values. A later regeneration changed the QED order of Atri from 2 to 1 and repeated the checks. The added scalar decay test passed for both versions and could not distinguish the two orders. See the `previous_attempts` field in [the results](results.json).
