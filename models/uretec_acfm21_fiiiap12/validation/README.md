# uretec_acfm21_fiiiap12

**Archived verdict — pass** on 2026-11-26. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_pqa_P1 | cross section / kernel | 1 | 1 | 0.999001416 | 0.00341353249 | pass |
| qcd_qq_pqa_P1 | cross section / kernel | 1 | 1 | 0.999356275 | 0.00219950227 | pass |
| qcd_gg_pqb_P1 | cross section / kernel | 1 | 1 | 0.999106233 | 0.00406191707 | pass |
| qcd_qq_pqb_P1 | cross section / kernel | 1 | 1 | 1.00054242 | 0.00218201866 | pass |
| qcd_gg_pqb_P2 | cross section / kernel | 1 | 1 | 1.00023882 | 0.00305992831 | pass |
| qcd_qq_pqb_P2 | cross section / kernel | 1 | 1 | 1.00017343 | 0.00220936054 | pass |
| qcd_gg_pqc_P1 | cross section / kernel | 1 | 1 | 1.00013111 | 0.00358248594 | pass |
| qcd_qq_pqc_P1 | cross section / kernel | 1 | 1 | 0.999777164 | 0.00226118794 | pass |
| ew_psp | cross section | pb | 0.0248878769 | 0.0249 ± 6.531985e-06 | 0.00178698614 | pass |
| ew_W_F | cross section | pb | 0.0727309541 | 0.072747 ± 2.450479e-05 | 0.00201054848 | pass |
| ew_pqc | cross section | pb | 0.0320549384 | 0.032077 ± 1.300737e-05 | 0.0022165137 | pass |
| ew_W_PQ | cross section | pb | 0.0591709457 | 0.059175 ± 3.053743e-05 | 0.00254815868 | pass |
| ew_plpp | cross section | pb | 0.0134985095 | 0.0134958 ± 5.327055e-06 | 0.0021841584 | pass |
| ew_W_PL | cross section | pb | 0.0197236486 | 0.019736 ± 8.531e-06 | 0.00229676733 | pass |
| qcd_gg_pqb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00009192 | 0.00415232506 | pass |
| qcd_qq_pqb_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00021039 | 0.00278310497 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.

This record covers a candidate model outside the original set. Release eligibility has not been assessed.

The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 2103.09835v1, 2112.11742v2, 2406.17850v2.
