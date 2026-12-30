# doublet_ym3h_mu

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

arXiv:1404.2375v3 Eq. (12). The relative width limits are 1e-6 for the doubly charged particle and λ + 1e-6 for the singly charged particle. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| P1_default | X2_muW | GeV | 0.0708160489 | 0.0708160489 | 1e-06 | pass |
| P1_default | X1_muZ | GeV | 0.0354383453 | 0.0354029069 | 0.001001 | pass |
| P1_default | X1_muH | GeV | 0.0324828888 | 0.032450406 | 0.001001 | pass |
| P2_m200 | X2_muW | GeV | 0.00244662442 | 0.00244662442 | 1e-06 | pass |
| P2_m200 | X1_muZ | GeV | 0.00116806083 | 0.00116689277 | 0.001001 | pass |
| P2_m200 | X1_muH | GeV | 0.000488786405 | 0.000488297618 | 0.001001 | pass |
| P3_m400 | X2_muW | GeV | 0.104523822 | 0.104523822 | 1e-06 | pass |
| P3_m400 | X1_muZ | GeV | 0.0524916272 | 0.0522291691 | 0.005001 | pass |
| P3_m400 | X1_muH | GeV | 0.0431201996 | 0.0429045986 | 0.005001 | pass |
| P4_m800_bound | X2_muW | GeV | 1.25975009 | 1.25975009 | 1e-06 | pass |
| P4_m800_bound | X1_muZ | GeV | 0.636901252 | 0.632124492 | 0.007501 | pass |
| P4_m800_bound | X1_muH | GeV | 0.6067098 | 0.602159477 | 0.007501 | pass |
| P5_m1000 | X2_muW | GeV | 0.0328117056 | 0.0328117056 | 1e-06 | pass |
| P5_m1000 | X1_muZ | GeV | 0.0164069199 | 0.0164052792 | 0.000101 | pass |
| P5_m1000 | X1_muH | GeV | 0.0159015392 | 0.0158999491 | 0.000101 | pass |
| SM_limit | Z_mumu | GeV | 0.0832933004 | 0.0832933004 | 1e-06 | — |
| SM_limit | W_munu | GeV | 0.222549463 | 0.222549463 | 1e-06 | — |
| SM_limit | Z_tautau | GeV | 0.0831043891 | 0.0831043891 | 1e-06 | — |
| SM_limit | W_taunu | GeV | 0.22238403 | 0.22238403 | 1e-06 | — |
| L1_lib_min_uu_X2X2 | comparison ratio | 1 | 1 | 0.999865152 | 0.0017028635 | pass |
| E1_uu_X2X2_off | cross section | pb | 0.00667424176 | 0.0066742 ± 1.108701e-06 | 0.00149835231 | pass |
| E2_uu_X1X1_off | cross section | pb | 0.00412906331 | 0.0041291 ± 7.724078e-07 | 0.00156119334 | pass |
| EW2_udbar_X2X1_off_cabi0 | cross section | pb | 0.00837782084 | 0.0083776 ± 1.4536e-06 | 0.00152053094 | pass |
| EW_udbar_X2X1_off | original charged current cross section | pb | 0.00837782084 | 0.0079496 ± 1.3753e-06 | — | fail |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

 The K10 comparison used another Particael model as its reference. The colour-singlet state has no QCD pair-production test.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1404.2375v3, 2112.11742v2, 2406.17850v2.

## Earlier attempts

The first charged-current cross section was 0.948886 times the reference because the run retained Cabibbo mixing while the formula assumed unit CKM mixing. The repeat run set the Cabibbo angle to zero and passed with the same reference and tolerance. The original result remains separate. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

The first charged-current cross section was 0.948886 times the reference because the run retained Cabibbo mixing while the formula assumed unit CKM mixing. The repeat run set the Cabibbo angle to zero and passed with the same reference and tolerance. The original result remains separate. See the `previous_attempts` field in [the results](results.json).
