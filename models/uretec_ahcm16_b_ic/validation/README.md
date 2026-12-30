# uretec_ahcm16_b_ic

**Archived verdict — pass** on 2026-11-25. These measurements precede PDG renumbering. They apply to the original particle table. The archive reports a structural comparison after renumbering and no numerical rerun.

## Numerical checks

QCD pair production uses the partonic kernels of arXiv:1204.1119v2, Appendix C, with the recorded strong coupling. The reference for a kernel supplied as a ratio only is unity for the measured cross section divided by that kernel. Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| qcd_gg_s8_P1 | cross section / kernel | 1 | 1 | 1.00024782 | 0.00334295563 | pass |
| qcd_qq_s8_P1 | cross section / kernel | 1 | 1 | 0.999760158 | 0.00224038952 | pass |
| qcd_gg_qpu_P1 | cross section / kernel | 1 | 1 | 0.999997633 | 0.00497937391 | pass |
| qcd_qq_qpu_P1 | cross section / kernel | 1 | 1 | 0.999964802 | 0.00139152745 | pass |
| qcd_gg_lom_P1 | cross section / kernel | 1 | 1 | 0.998992745 | 0.00507295505 | pass |
| qcd_qq_lom_P1 | cross section / kernel | 1 | 1 | 0.999987861 | 0.00138423935 | pass |
| qcd_gg_lo0_P1 | cross section / kernel | 1 | 1 | 0.999304258 | 0.00527419698 | pass |
| qcd_qq_lo0_P1 | cross section / kernel | 1 | 1 | 0.999959038 | 0.00137776497 | pass |
| qcd_gg_s8_P2 | cross section / kernel | 1 | 1 | 1.00083208 | 0.00353429919 | pass |
| qcd_qq_s8_P2 | cross section / kernel | 1 | 1 | 0.999635782 | 0.00215691135 | pass |
| qcd_gg_lo0_P2 | cross section / kernel | 1 | 1 | 0.999323301 | 0.00286893406 | pass |
| qcd_qq_lo0_P2 | cross section / kernel | 1 | 1 | 1.00000857 | 0.00154719734 | pass |
| ew_qpu | cross section | pb | 0.0591012926 | 0.059108 ± 8.027535e-06 | 0.00140743393 | pass |
| ew_qpd | cross section | pb | 0.0519630544 | 0.05197 ± 6.575659e-06 | 0.00137958393 | pass |
| ew_lo0 | cross section | pb | 0.14199711 | 0.14202 ± 1.839e-05 | 0.00138846641 | pass |
| ew_lom | cross section | pb | 0.199103015 | 0.199115 ± 2.461041e-05 | 0.00137079693 | pass |
| ew_W | cross section | pb | 0.218192862 | 0.21816 ± 2.6896e-05 | 0.00136985699 | pass |
| qcd_gg_s8_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 1.00088137 | 0.00445582147 | pass |
| qcd_qq_s8_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999649352 | 0.00259193291 | pass |
| qcd_gg_lo0_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999329214 | 0.00508042624 | pass |
| qcd_qq_lo0_P2 | K10 comparison of cross sections divided by alpha_s squared | 1 | 1 | 0.999901584 | 0.00176887375 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1204.1119v2, 1608.07832v2, 2406.17850v2, 2511.10490.
