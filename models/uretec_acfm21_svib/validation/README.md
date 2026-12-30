# uretec_acfm21_svib

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_psa_P1 | cross section / kernel | 1 | 1 | 1.00073704 | 0.00398908149 | pass |
| qcd_qq_psa_P1 | cross section / kernel | 1 | 1 | 0.999791864 | 0.00138892272 | pass |
| qcd_gg_psb_P1 | cross section / kernel | 1 | 1 | 0.99967501 | 0.00551919958 | pass |
| qcd_qq_psb_P1 | cross section / kernel | 1 | 1 | 1.00006857 | 0.00137778585 | pass |
| qcd_gg_psb_P2 | cross section / kernel | 1 | 1 | 0.998448153 | 0.00427854514 | pass |
| qcd_qq_psb_P2 | cross section / kernel | 1 | 1 | 0.99985601 | 0.00157560947 | pass |
| qcd_gg_psc_P1 | cross section / kernel | 1 | 1 | 0.999432696 | 0.00449938944 | pass |
| qcd_qq_psc_P1 | cross section / kernel | 1 | 1 | 0.999930215 | 0.00141514874 | pass |
| qcd_gg_phu_P1 | cross section / kernel | 1 | 1 | 1.00108611 | 0.00374187268 | pass |
| qcd_qq_phu_P1 | cross section / kernel | 1 | 1 | 1.00005776 | 0.00224369341 | pass |
| qcd_gg_phu_P2 | cross section / kernel | 1 | 1 | 1.00006808 | 0.00337859169 | pass |
| qcd_qq_phu_P2 | cross section / kernel | 1 | 1 | 0.999752663 | 0.00227941919 | pass |
| qcd_gg_phd_P1 | cross section / kernel | 1 | 1 | 0.998116292 | 0.00346186402 | pass |
| qcd_qq_phd_P1 | cross section / kernel | 1 | 1 | 1.00010877 | 0.00229673273 | pass |
| ew_psa | cross section | pb | 0.263317797 | 0.26333 ± 3.304659e-05 | 0.0013764849 | pass |
| ew_W_Fc | cross section | pb | 0.436385725 | 0.43637 ± 5.9544e-05 | 0.00140935903 | pass |
| ew_phu | cross section | pb | 0.00801373459 | 0.0080101 ± 4.532903e-06 | 0.00269769528 | pass |
| ew_W_S | cross section | pb | 0.0295854729 | 0.0295805 ± 1.867804e-05 | 0.00289429252 | pass |
| qcd_gg_phu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999921212 | 0.0043692057 | pass |
| qcd_qq_phu_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999789607 | 0.00283134483 | pass |
| qcd_gg_psb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.998690526 | 0.00595392075 | pass |
| qcd_qq_psb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00016245 | 0.00177845602 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
