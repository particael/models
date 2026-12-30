# uretec_acfm21_fiiibp76

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_psu_P1 | cross section / kernel | 1 | 1 | 1.00028426 | 0.00571853756 | pass |
| qcd_qq_psu_P1 | cross section / kernel | 1 | 1 | 1.00010315 | 0.00138619748 | pass |
| qcd_gg_psu_P2 | cross section / kernel | 1 | 1 | 0.998112018 | 0.00518360637 | pass |
| qcd_qq_psu_P2 | cross section / kernel | 1 | 1 | 0.999811719 | 0.00155764914 | pass |
| qcd_gg_psd_P1 | cross section / kernel | 1 | 1 | 1.00129782 | 0.00591515762 | pass |
| qcd_qq_psd_P1 | cross section / kernel | 1 | 1 | 1.00006857 | 0.00138739884 | pass |
| qcd_gg_pla_P1 | cross section / kernel | 1 | 1 | 0.999024708 | 0.00416182024 | pass |
| qcd_qq_pla_P1 | cross section / kernel | 1 | 1 | 1.00037661 | 0.00216171352 | pass |
| qcd_gg_pla_P2 | cross section / kernel | 1 | 1 | 1.00066565 | 0.00306441626 | pass |
| qcd_qq_pla_P2 | cross section / kernel | 1 | 1 | 1.00017343 | 0.00231222129 | pass |
| qcd_gg_plb_P1 | cross section / kernel | 1 | 1 | 0.999117879 | 0.00381497342 | pass |
| qcd_qq_plb_P1 | cross section / kernel | 1 | 1 | 0.999828181 | 0.0022292836 | pass |
| qcd_gg_plc_P1 | cross section / kernel | 1 | 1 | 1.00060861 | 0.0038767289 | pass |
| qcd_qq_plc_P1 | cross section / kernel | 1 | 1 | 1.00054242 | 0.00215192229 | pass |
| ew_psu | cross section | pb | 0.131060607 | 0.131043 ± 8.59662e-05 | 0.0029680456 | pass |
| ew_W_F | cross section | pb | 0.218192862 | 0.218079 ± 0.000153049 | 0.00310541593 | pass |
| ew_pqmm | cross section | pb | 0.0134985095 | 0.0134976 ± 5.326202e-06 | 0.0021838109 | pass |
| ew_W_PQ | cross section | pb | 0.0197236486 | 0.0197298 ± 9.181249e-06 | 0.00239604796 | pass |
| ew_pla | cross section | pb | 0.053505122 | 0.053505 ± 2.141805e-05 | 0.00220089992 | pass |
| ew_W_PL | cross section | pb | 0.0591709457 | 0.05917 ± 2.4387e-05 | 0.00223645428 | pass |
| qcd_gg_psu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.99835431 | 0.00659419654 | pass |
| qcd_qq_psu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00011815 | 0.00176527124 | pass |
| qcd_gg_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00051869 | 0.00415525959 | pass |
| qcd_qq_pla_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00021039 | 0.00285440964 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
