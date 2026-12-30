# excited_quarks

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Excited quark widths use arXiv:1508.02288v2 Eq. (10) and associated channel formulas. The relative bound is 1e-6. QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| P1_default | u_g | GeV | 123.331993 | 123.331993 | 1e-06 | pass |
| P1_default | u_a | GeV | 4.34367127 | 4.34367127 | 1e-06 | pass |
| P1_default | u_Z | GeV | 6.46233565 | 6.46233565 | 1e-06 | pass |
| P1_default | u_W | GeV | 20.9019258 | 20.9019258 | 1e-06 | pass |
| P1_default | d_g | GeV | 123.331993 | 123.331993 | 1e-06 | pass |
| P1_default | d_a | GeV | 1.08591782 | 1.08591782 | 1e-06 | pass |
| P1_default | d_Z | GeV | 9.71846378 | 9.71846378 | 1e-06 | pass |
| P1_default | d_W | GeV | 20.9019258 | 20.9019258 | 1e-06 | pass |
| P2_m1000 | u_g | GeV | 29.0191789 | 29.0191789 | 1e-06 | pass |
| P2_m1000 | u_a | GeV | 0.868734254 | 0.868734254 | 1e-06 | pass |
| P2_m1000 | u_Z | GeV | 1.27698396 | 1.27698396 | 1e-06 | pass |
| P2_m1000 | u_W | GeV | 4.14201358 | 4.14201358 | 1e-06 | pass |
| P2_m1000 | d_g | GeV | 29.0191789 | 29.0191789 | 1e-06 | pass |
| P2_m1000 | d_a | GeV | 0.217183564 | 0.217183563 | 1e-06 | pass |
| P2_m1000 | d_Z | GeV | 1.9204082 | 1.9204082 | 1e-06 | pass |
| P2_m1000 | d_W | GeV | 4.14201358 | 4.14201358 | 1e-06 | pass |
| P3_f_only_W | u_g | GeV | 13.4833692 | 13.4833692 | 1e-06 | pass |
| P3_f_only_W | u_a | GeV | 0.244331509 | 0.244331509 | 1e-06 | pass |
| P3_f_only_W | u_Z | GeV | 0.798666309 | 0.798666309 | 1e-06 | pass |
| P3_f_only_W | u_W | GeV | 2.08599563 | 2.08599563 | 1e-06 | pass |
| P3_f_only_W | d_g | GeV | 13.4833692 | 13.4833692 | 1e-06 | pass |
| P3_f_only_W | d_a | GeV | 0.244331509 | 0.244331509 | 1e-06 | pass |
| P3_f_only_W | d_Z | GeV | 0.798666309 | 0.798666309 | 1e-06 | pass |
| P3_f_only_W | d_W | GeV | 2.08599563 | 2.08599563 | 1e-06 | pass |
| P4_f_only_B | u_g | GeV | 3.3708423 | 3.3708423 | 1e-06 | pass |
| P4_f_only_B | u_a | GeV | 0.0271479454 | 0.0271479454 | 1e-06 | pass |
| P4_f_only_B | u_Z | GeV | 0.00825350513 | 0.00825350513 | 1e-06 | pass |
| P4_f_only_B | u_W | GeV | 0 | 0 | 1e-06 | pass |
| P4_f_only_B | d_g | GeV | 3.3708423 | 3.3708423 | 1e-06 | pass |
| P4_f_only_B | d_a | GeV | 0.0271479454 | 0.0271479454 | 1e-06 | pass |
| P4_f_only_B | d_Z | GeV | 0.00825350513 | 0.00825350513 | 1e-06 | pass |
| P4_f_only_B | d_W | GeV | 0 | 0 | 1e-06 | pass |
| P5_mixed | u_g | GeV | 1.7480628 | 1.7480628 | 1e-06 | pass |
| P5_mixed | u_a | GeV | 0.117686343 | 0.117686343 | 1e-06 | pass |
| P5_mixed | u_Z | GeV | 0.658342122 | 0.658342122 | 1e-06 | pass |
| P5_mixed | u_W | GeV | 1.53524697 | 1.53524697 | 1e-06 | pass |
| P5_mixed | d_g | GeV | 1.7480628 | 1.74806279 | 1e-06 | pass |
| P5_mixed | d_a | GeV | 0.254511989 | 0.254511988 | 1e-06 | pass |
| P5_mixed | d_Z | GeV | 0.521706099 | 0.521706098 | 1e-06 | pass |
| P5_mixed | d_W | GeV | 1.53524697 | 1.53524697 | 1e-06 | pass |
| SM_limit | t_Wb | GeV | 1.46687687 | 1.46687687 | 1e-05 | — |
| SM_limit | Z_bb | GeV | 0.36277728 | 0.36277728 | 1e-05 | — |
| SM_limit | h_bb | GeV | 0.00539068652 | 0.00539068652 | 1e-05 | — |
| L1_lib_vlq_gg_TT | comparison ratio | 1 | 1 | 1.00042789 | 0.00784985941 | pass |
| Q1_gg_uexuex | cross section | pb | 0.275038814 | 0.2746056 ± 0.000447665 | 0.00589063224 | pass |
| Q2_uu_uexuex | cross section | pb | 0.324443685 | 0.32445 ± 3.0767e-05 | 0.00128448451 | pass |
| E1_uu_uexuex | cross section | pb | 0.00328741756 | 0.00328864 ± 3.753921e-06 | 0.00442444384 | pass |
| E2_uu_dexdex | cross section | pb | 0.00287840044 | 0.00287851 ± 3.273583e-06 | 0.0044117474 | pass |
| EW_udbar_uexdex | cross section | pb | 0.0120966515 | 0.0120821 ± 1.010664e-05 | 0.0035094909 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 1508.02288v2, 2112.11742v2, 2406.17850v2.

## Earlier attempts

The original chirality checker stopped on the tensor interaction. A separate inspection found half the required transition amplitude and identical chiral projectors on conjugate vertices. The revised model uses an explicit gamma-matrix commutator and conjugate interaction. The new run used a corrected checker, distinguished zero coefficients from active vertices, and added hermiticity and normalization tests. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The original chirality checker stopped on the tensor interaction. A separate inspection found half the required transition amplitude and identical chiral projectors on conjugate vertices. The revised model uses an explicit gamma-matrix commutator and conjugate interaction. The new run used a corrected checker, distinguished zero coefficients from active vertices, and added hermiticity and normalization tests. See the `previous_attempts` field in [the results](results.json).
