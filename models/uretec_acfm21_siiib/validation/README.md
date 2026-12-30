# uretec_acfm21_siiib

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_psa_P1 | cross section / kernel | 1 | 1 | 0.999727626 | 0.00591867253 | pass |
| qcd_qq_psa_P1 | cross section / kernel | 1 | 1 | 0.999964802 | 0.00140808343 | pass |
| qcd_gg_psb_P1 | cross section / kernel | 1 | 1 | 1.00071627 | 0.00600444155 | pass |
| qcd_qq_psb_P1 | cross section / kernel | 1 | 1 | 0.99999939 | 0.00135434076 | pass |
| qcd_gg_psb_P2 | cross section / kernel | 1 | 1 | 0.999074299 | 0.00417120236 | pass |
| qcd_qq_psb_P2 | cross section / kernel | 1 | 1 | 1.00003318 | 0.00153228021 | pass |
| qcd_gg_psc_P1 | cross section / kernel | 1 | 1 | 1.00108181 | 0.00614878317 | pass |
| qcd_qq_psc_P1 | cross section / kernel | 1 | 1 | 0.99977457 | 0.00134671948 | pass |
| qcd_gg_phu_P1 | cross section / kernel | 1 | 1 | 0.999676905 | 0.00385756955 | pass |
| qcd_qq_phu_P1 | cross section / kernel | 1 | 1 | 1.00021081 | 0.00211118054 | pass |
| qcd_gg_phu_P2 | cross section / kernel | 1 | 1 | 0.999713488 | 0.00309593279 | pass |
| qcd_qq_phu_P2 | cross section / kernel | 1 | 1 | 0.999682534 | 0.00221180638 | pass |
| qcd_gg_phd_P1 | cross section / kernel | 1 | 1 | 1.00020099 | 0.00389409229 | pass |
| qcd_qq_phd_P1 | cross section / kernel | 1 | 1 | 1.00003225 | 0.00211371289 | pass |
| ew_chp | cross section | pb | 0.0726388814 | 0.072634 ± 3.065975e-05 | 0.00226633877 | pass |
| ew_psa | cross section | pb | 0.263317797 | 0.26335 ± 3.550006e-05 | 0.00140440547 | pass |
| ew_W_Fc | cross section | pb | 0.436385725 | 0.43638 ± 5.6295e-05 | 0.00138701361 | pass |
| ew_phu | cross section | pb | 0.00801373459 | 0.0080176 ± 4.626586e-06 | 0.0027311612 | pass |
| ew_W_S | cross section | pb | 0.0295854729 | 0.029578 ± 1.861432e-05 | 0.00288798972 | pass |
| qcd_gg_phu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999566668 | 0.0041759696 | pass |
| qcd_qq_phu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999719475 | 0.00278476472 | pass |
| qcd_gg_psb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999316824 | 0.0058835435 | pass |
| qcd_qq_psb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00033967 | 0.0017469871 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

This record covers a candidate model outside the original set. Release eligibility has not been assessed.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
