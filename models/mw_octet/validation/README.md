# mw_octet

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Scalar octet widths use hep-ph/0606172v3 Eq. (15) with a relative bound of 0.001. Pair production includes Eq. (39). Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| P1_default | Sp_tb | GeV | 0.625776703 | 0.625727803 | 0.001 | — |
| P1_default | SR_tt | GeV | 0.5334177 | 0.5334177 | 0.001 | — |
| P1_default | SI_tt | GeV | 0.611386679 | 0.611386679 | 0.001 | — |
| P2_deg_m750 | Sp_tb | GeV | 0.588185908 | 0.58813444 | 0.001 | — |
| P2_deg_m750 | SR_tt | GeV | 0.459804686 | 0.459804686 | 0.001 | — |
| P2_deg_m750 | SI_tt | GeV | 0.582307742 | 0.582307742 | 0.001 | — |
| P3_deg_m1200_cplx | Sp_tb | GeV | 0.894085554 | 0.89405696 | 0.001 | — |
| P3_deg_m1200_cplx | SR_tt | GeV | 0.856184271 | 0.856184271 | 0.001 | — |
| P3_deg_m1200_cplx | SI_tt | GeV | 0.856184271 | 0.856184271 | 0.001 | — |
| P5_m500_imag | Sp_tb | GeV | 0.0394578758 | 0.0394495468 | 0.001 | — |
| P5_m500_imag | SR_tt | GeV | 0.0390718606 | 0.0390718606 | 0.001 | — |
| P5_m500_imag | SI_tt | GeV | 0.0263531646 | 0.0263531646 | 0.001 | — |
| SM_limit | t_Wb | GeV | 1.46687687 | 1.46687687 | 1e-05 | — |
| SM_limit | h_bb | GeV | 0.00539068652 | 0.00539068652 | 1e-05 | — |
| SM_limit | Z_bb | GeV | 0.36277728 | 0.36277728 | 1e-05 | — |
| Q1_gg_SpSm | cross section | pb | 2.03640877 | 2.03526 ± 0.001486447 | 0.00319104242 | pass |
| Q2_uu_SpSm | cross section | pb | 0.627686553 | 0.62763 ± 0.00028018 | 0.00233922853 | pass |
| Q3_gg_SRSR | cross section | pb | 0.989140663 | 0.9896 ± 0.0008344528 | 0.00352966694 | pass |
| Q4_gg_SISI | cross section | pb | 1.02862924 | 1.02843 ± 0.0007095826 | 0.00306990053 | pass |
| E1_uu_SpSm_Z0 | cross section | pb | 0.00241452494 | 0.00241336 ± 1.279724e-06 | 0.00259079955 | pass |
| E2_uu_SRSI_Z0 | cross section | pb | 0.00170469416 | 0.001705515 ± 1.043495e-06 | 0.00283550716 | pass |
| EW_udbar_SpS0_Z0 | cross section | pb | 0.00700953015 | 0.0070085 ± 2.932193e-06 | 0.00225513006 | pass |
| L1_lib_dmx_gg_XC8 | comparison ratio | 1 | 1 | 1.00113008 | 0.00421580006 | pass |
| L2_lib_sgluon_gg_sig8 | comparison ratio | 1 | 1 | 1.00066694 | 0.00457903365 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119, 2112.11742, 2406.17850, hep-ph/0606172v3.

## Earlier attempts

The first vertex check assumed a common phase for all Yukawa coefficients and failed at the complex points P3–P6. A comparison with Standard Model charged-current vertices established that the UFO convention requires complex conjugation. Only the vertex criterion was revised and reassessed at all seven points. No FeynRules or MadGraph run was repeated. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The first vertex check assumed a common phase for all Yukawa coefficients and failed at the complex points P3–P6. A comparison with Standard Model charged-current vertices established that the UFO convention requires complex conjugation. Only the vertex criterion was revised and reassessed at all seven points. No FeynRules or MadGraph run was repeated. See the `previous_attempts` field in [the results](results.json).
