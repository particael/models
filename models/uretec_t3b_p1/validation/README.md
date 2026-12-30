# uretec_t3b_p1

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| T3Bp1_e_E | cross section | pb | 0.0126361498 | 0.01264 ± 1.539e-06 | 0.00136526899 | pass |
| T3Bp1_e_SPP | cross section | pb | 0.00776927658 | 0.00777 ± 3.155e-06 | 0.00221814672 | pass |
| T3Bp1_e_N | cross section | pb | 0.00240673067 | 0.002406 ± 1.03e-06 | 0.00228428928 | pass |
| T3Bp1_e_S1_mixed | cross section | pb | 0.00253161929 | 0.002532 ± 1.06e-06 | 0.00225592417 | pass |
| T3Bp1_e_S2_mixed | cross section | pb | 0.00233287838 | 0.002334 ± 1.044e-06 | 0.00234190231 | pass |
| T3Bp1_B3_dej_b | cross section | pb | 0.00147578433 | 0.001475 ± 6.252e-07 | 0.00227159322 | pass |
| T3Bp1_B3_dej_0 | cross section | pb | 0.00337462738 | 0.003376 ± 1.481e-06 | 0.0023160545 | pass |
| T3Bp1_default | s0i > s0r z | GeV | 0.00786020798 | 0 | 1e-05 | fail |
| T3Bp1_default | s1+ > s0r w+ | GeV | 0.0298644571 | 0 | 1e-05 | fail |
| T3Bp1_default | s2+ > s0r w+ | GeV | 0.000326487306 | 0 | 1e-05 | fail |
| T3Bp1_default | s++ > s1+ w+ | GeV | 1.77712637e-05 | 0 | 1e-05 | fail |
| T3Bp1_default | s++ > s2+ w+ | GeV | 0.000101828525 | 0 | 1e-05 | fail |
| T3Bp1_default | e4+ > e+ s0r | GeV | 1.92775259e-06 | 1.92775327e-06 | 1e-05 | pass |
| T3Bp1_default | e4+ > e+ s0i | GeV | 1.47564643e-06 | 1.47564728e-06 | 1e-05 | pass |
| T3Bp1_default | e4+ > ve(~) s1+ | GeV | 2.95129286e-06 | 2.95129366e-06 | 1e-05 | pass |
| T3Bp1_default | e4+ > ve(~) s2+ | GeV | 2.93849916e-06 | 2.93849966e-06 | 1e-05 | pass |
| T3Bp1_default | e4+ > e- s++ | GeV | 1.7827856e-06 | 1.78278642e-06 | 1e-05 | pass |
| T3Bp1_f_14 | e4+ > e+ s0r | GeV | 0.212206591 | 0.212206577 | 1e-05 | pass |
| T3Bp1_f_14 | e4+ > e+ s0i | GeV | 0.212206591 | 0.212206577 | 1e-05 | pass |
| T3Bp1_f_14 | e4+ > ve(~) s1+ | GeV | 0.355019498 | 0.355019485 | 1e-05 | pass |
| T3Bp1_f_14 | e4+ > ve(~) s2+ | GeV | 0.0703457474 | 0.0703457437 | 1e-05 | pass |
| T3Bp1_f_15 | e4+ > vm(~) s1+ | GeV | 0.159752878 | 0.159752903 | 1e-05 | pass |
| T3Bp1_f_15 | e4+ > vm(~) s2+ | GeV | 0.494078902 | 0.494078867 | 1e-05 | pass |
| T3Bp1_f_15 | e4+ > mu- s++ | GeV | 0.652139221 | 0.652139231 | 1e-05 | pass |
| T3Bp1_f_tau_ikisi | e4+ > ta+ s0r | GeV | 0.0943138077 | 0.0943138387 | 1e-05 | pass |
| T3Bp1_f_tau_ikisi | e4+ > ta+ s0i | GeV | 0.0943138077 | 0.0943138387 | 1e-05 | pass |
| T3Bp1_f_tau_ikisi | e4+ > vt(~) s1+ | GeV | 0.220189912 | 0.220189877 | 1e-05 | pass |
| T3Bp1_f_tau_ikisi | e4+ > vt(~) s2+ | GeV | 0.224264348 | 0.224264362 | 1e-05 | pass |
| T3Bp1_f_tau_ikisi | e4+ > ta- s++ | GeV | 0.254740747 | 0.254740719 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_b | e4+ > vm(~) s1+ | GeV | 0.239268059 | 0.23926799 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_b | e4+ > vm(~) s2+ | GeV | 0.299572433 | 0.299572275 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_b | e4+ > mu- s++ | GeV | 0.537147933 | 0.537147735 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_0 | e4+ > mu+ s0r | GeV | 0.151072856 | 0.15107283 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_0 | e4+ > mu+ s0i | GeV | 0.151072856 | 0.15107283 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_0 | e4+ > vm(~) s1+ | GeV | 0.302145712 | 0.30214566 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_0 | e4+ > vm(~) s2+ | GeV | 0.537147933 | 0.53714784 | 1e-05 | pass |
| T3Bp1_B3_gen_dej_0 | e4+ > mu- s++ | GeV | 0.537147933 | 0.53714784 | 1e-05 | pass |
| T3Bp1_default_amended | s0i > s0r Z | GeV | 0.0314408319 | 0.03144083 | 1e-05 | pass |
| T3Bp1_default_amended | s1+ > s0r W+ | GeV | 0.119457828 | 0.1194578 | 1e-05 | pass |
| T3Bp1_default_amended | s2+ > s0r W+ | GeV | 0.00130594923 | 0.001305949 | 1e-05 | pass |
| T3Bp1_default_amended | s++ > s1+ W+ | GeV | 7.10850548e-05 | 7.10850501e-05 | 1e-05 | pass |
| T3Bp1_default_amended | s++ > s2+ W+ | GeV | 0.000407314099 | 0.00040731415 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > e+ s0r | GeV | 1.92775259e-06 | 1.92775327e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > e+ s0i | GeV | 1.47564643e-06 | 1.47564728e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > ve(~) s1+ | GeV | 2.95129286e-06 | 2.95129366e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > ve(~) s2+ | GeV | 2.93849916e-06 | 2.93849966e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > e- s++ | GeV | 1.7827856e-06 | 1.78278642e-06 | 1e-05 | pass |
| T3Bp1_default_amended | s0i > s0r Z | GeV | 0.0314408319 | 0.03144083 | 1e-05 | pass |
| T3Bp1_default_amended | s1+ > s0r W+ | GeV | 0.119457828 | 0.1194578 | 1e-05 | pass |
| T3Bp1_default_amended | s2+ > s0r W+ | GeV | 0.00130594923 | 0.001305949 | 1e-05 | pass |
| T3Bp1_default_amended | s++ > s1+ W+ | GeV | 7.10850548e-05 | 7.10850501e-05 | 1e-05 | pass |
| T3Bp1_default_amended | s++ > s2+ W+ | GeV | 0.000407314099 | 0.00040731415 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > e+ s0r | GeV | 1.92775259e-06 | 1.92775327e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > e+ s0i | GeV | 1.47564643e-06 | 1.47564728e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > ve(~) s1+ | GeV | 2.95129286e-06 | 2.95129366e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > ve(~) s2+ | GeV | 2.93849916e-06 | 2.93849966e-06 | 1e-05 | pass |
| T3Bp1_default_amended | e4+ > e- s++ | GeV | 1.7827856e-06 | 1.78278642e-06 | 1e-05 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1105.2075v3, 1308.3655v2, 2003.04157v1, 2106.00481v1.

## Earlier attempts

At the default point the scalar gauge decay widths were four times the original reference. The revised reference used the full vector polarization sum and matched the MadGraph channel names. A second model generation corrected the scalar widths, but scientific notation in the input still produced a 1 GeV heavy lepton width. A third generation corrected that number format and retained the second run’s decay calculations after checking that the interactions were unchanged. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

At the default point the scalar gauge decay widths were four times the original reference. The revised reference used the full vector polarization sum and matched the MadGraph channel names. A second model generation corrected the scalar widths, but scientific notation in the input still produced a 1 GeV heavy lepton width. A third generation corrected that number format and retained the second run’s decay calculations after checking that the interactions were unchanged. See the `previous_attempts` field in [the results](results.json).
