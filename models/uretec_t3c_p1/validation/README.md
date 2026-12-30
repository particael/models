# uretec_t3c_p1

**Archived verdict — pass** on 2026-11-25. The tested and archived particle tables have matching SHA-256 digests. This identifies the particle table only.

## Numerical checks

Electroweak pair production uses arXiv:2112.11742v2 Eqs. (C.32) and (C.38) for fermion and scalar neutral currents respectively, and arXiv:2406.17850v2 Eqs. (A.2) and (A.4) for their charged currents where tested. The table covers only the listed processes. For partonic cross sections the allowed deviation |measured/reference − 1| is 0.001 + 3 times the relative integration error. Per-point tolerances in the data take precedence. For the listed nonzero two-body decay widths, the permitted relative deviation is 1e-5. References include model-specific algebra and phase space. Zero channels are separate checks.

The [comparisons](results.json) use the identifiers in [points.json](../parameter_points/points.json). Masses, energies and widths are in GeV unless labelled otherwise. Squared masses are in GeV². Ratios, branching fractions and relative bounds are dimensionless. Cross sections and integration errors use the indicated units. A missing decision means no separate verdict is quoted for that row.

## Selected numerical results

| Point | Quantity | Unit | Reference | Measured | Relative bound | Recorded result |
|---|---|---|---:|---:|---:|---|
| T3Cp1_e_XPP | cross section | pb | 0.0995515076 | 0.09954 ± 1.277e-05 | 0.0013848704 | pass |
| T3Cp1_e_XZ | cross section | pb | 0.0709985549 | 0.071 ± 8.655e-06 | 0.00136570423 | pass |
| T3Cp1_e_CC | cross section | pb | 0.145461908 | 0.1454 ± 1.965e-05 | 0.00140543329 | pass |
| T3Cp1_e_SPP | cross section | pb | 0.00776927658 | 0.007772 ± 3.042e-06 | 0.00217421513 | pass |
| T3Cp1_e_N | cross section | pb | 0.00240673067 | 0.002406 ± 9.697e-07 | 0.00220910224 | pass |
| T3Cp1_default_amended | s2+ > s0r W+ | GeV | 0.00195128424 | 0.00195128394 | 1e-05 | pass |
| T3Cp1_default_amended | s2+ > s0i W+ | GeV | 0.000593513442 | 0.000593513554 | 1e-05 | pass |
| T3Cp1_default_amended | s++ > s1+ W+ | GeV | 0.00240412196 | 0.002404122 | 1e-05 | pass |
| T3Cp1_default_amended | x++ > e+ s1+ | GeV | 0.0470393735 | 0.0470393731 | 1e-05 | pass |
| T3Cp1_default_amended | x++ > e+ s2+ | GeV | 0.000121878039 | 0.000121878008 | 1e-05 | pass |
| T3Cp1_default_amended | x++ > ve(~) s++ | GeV | 0.0335717458 | 0.0335717443 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > ve(~) s1+ | GeV | 0.0236054999 | 0.0236055008 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > ve(~) s2+ | GeV | 0.0167631145 | 0.0167631118 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > e+ s0r | GeV | 0.0120136624 | 0.0120136589 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > e+ s0i | GeV | 0.0115669634 | 0.0115669596 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > e- s++ | GeV | 0.0167858729 | 0.0167858709 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > ve(~) s0r | GeV | 0.0240273248 | 0.024027327 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > ve(~) s0i | GeV | 0.0231339267 | 0.0231339292 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > e- s1+ | GeV | 0.000171626344 | 0.000171626359 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > e- s2+ | GeV | 0.0334043509 | 0.0334043507 | 1e-05 | pass |
| T3Cp1_default_amended | total width of s0r | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended | total width of s0i | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended | total width of s1+ | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended | total width of s2+ | GeV | 0.00254479768 | 0.004186947 | — | fail |
| T3Cp1_default_amended | total width of s++ | GeV | 0.00240412196 | 0.002404122 | — | pass |
| T3Cp1_default_amended | total width of x++ | GeV | 0.0807329974 | 0.080733 | — | pass |
| T3Cp1_default_amended | total width of x+ | GeV | 0.0807351131 | 0.08073511 | — | pass |
| T3Cp1_default_amended | total width of x0 | GeV | 0.0807372288 | 0.08073723 | — | pass |
| T3Cp1_f_14_amended | x++ > e+ s1+ | GeV | 0.355019498 | 0.355019452 | 1e-05 | pass |
| T3Cp1_f_14_amended | x++ > e+ s2+ | GeV | 0.0703457474 | 0.0703457483 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > ve(~) s1+ | GeV | 0.177509749 | 0.177509776 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > ve(~) s2+ | GeV | 0.0351728737 | 0.0351728765 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > e+ s0r | GeV | 0.108122962 | 0.108122973 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > e+ s0i | GeV | 0.10410267 | 0.104102661 | 1e-05 | pass |
| T3Cp1_f_14_amended | x0 > ve(~) s0r | GeV | 0.216245924 | 0.216245925 | 1e-05 | pass |
| T3Cp1_f_14_amended | x0 > ve(~) s0i | GeV | 0.208205341 | 0.208205375 | 1e-05 | pass |
| T3Cp1_f_14_amended | total width of s0r | GeV | 0 | 0 | — | pass |
| T3Cp1_f_14_amended | total width of s0i | GeV | 0 | 0 | — | pass |
| T3Cp1_f_14_amended | total width of s1+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_14_amended | total width of s2+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_14_amended | total width of s++ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_14_amended | total width of x++ | GeV | 0.425365246 | 0.4253652 | — | pass |
| T3Cp1_f_14_amended | total width of x+ | GeV | 0.424908255 | 0.4249083 | — | pass |
| T3Cp1_f_14_amended | total width of x0 | GeV | 0.424451264 | 0.4244513 | — | pass |
| T3Cp1_f_15_amended | x++ > vm(~) s++ | GeV | 0.652139221 | 0.6521392 | 1e-05 | pass |
| T3Cp1_f_15_amended | x+ > vm(~) s1+ | GeV | 0.0798764392 | 0.0798764513 | 1e-05 | pass |
| T3Cp1_f_15_amended | x+ > vm(~) s2+ | GeV | 0.247039451 | 0.247039433 | 1e-05 | pass |
| T3Cp1_f_15_amended | x+ > mu- s++ | GeV | 0.326069611 | 0.326069615 | 1e-05 | pass |
| T3Cp1_f_15_amended | x0 > mu- s1+ | GeV | 0.159752878 | 0.159752881 | 1e-05 | pass |
| T3Cp1_f_15_amended | x0 > mu- s2+ | GeV | 0.494078902 | 0.494078919 | 1e-05 | pass |
| T3Cp1_f_15_amended | total width of s0r | GeV | 0 | 0 | — | pass |
| T3Cp1_f_15_amended | total width of s0i | GeV | 0 | 0 | — | pass |
| T3Cp1_f_15_amended | total width of s1+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_15_amended | total width of s2+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_15_amended | total width of s++ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_15_amended | total width of x++ | GeV | 0.652139221 | 0.6521392 | — | pass |
| T3Cp1_f_15_amended | total width of x+ | GeV | 0.652985501 | 0.6529855 | — | pass |
| T3Cp1_f_15_amended | total width of x0 | GeV | 0.65383178 | 0.6538318 | — | pass |
| T3Cp1_f_tau_ikisi_amended | x++ > ta+ s1+ | GeV | 0.157786143 | 0.15778611 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x++ > ta+ s2+ | GeV | 0.0312646119 | 0.0312646073 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x++ > vt(~) s++ | GeV | 0.254741883 | 0.254741878 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > vt(~) s1+ | GeV | 0.110094956 | 0.110094943 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > vt(~) s2+ | GeV | 0.112132174 | 0.112132162 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > ta+ s0r | GeV | 0.0480545422 | 0.0480545403 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > ta+ s0i | GeV | 0.0462677283 | 0.0462677187 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > ta- s++ | GeV | 0.127370374 | 0.127370401 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > vt(~) s0r | GeV | 0.0961092994 | 0.096109289 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > vt(~) s0i | GeV | 0.0925357069 | 0.0925356884 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > ta- s1+ | GeV | 0.0624033493 | 0.0624033318 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > ta- s2+ | GeV | 0.192998554 | 0.192998546 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | total width of s0r | GeV | 0 | 0 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of s0i | GeV | 0 | 0 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of s1+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of s2+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of s++ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of x++ | GeV | 0.443792638 | 0.4437926 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of x+ | GeV | 0.443919774 | 0.4439198 | — | pass |
| T3Cp1_f_tau_ikisi_amended | total width of x0 | GeV | 0.444046909 | 0.4440469 | — | pass |
| T3Cp1_f_closed_amended | total width of s0r | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of s0i | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of s1+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of s2+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of s++ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of x++ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of x+ | GeV | 0 | 0 | — | pass |
| T3Cp1_f_closed_amended | total width of x0 | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended2 | s2+ > s0r W+ | GeV | 0.00195128424 | 0.00195128394 | 1e-05 | pass |
| T3Cp1_default_amended2 | s2+ > s0i W+ | GeV | 0.000593513442 | 0.000593513554 | 1e-05 | pass |
| T3Cp1_default_amended2 | s++ > s1+ W+ | GeV | 0.00240412196 | 0.002404122 | 1e-05 | pass |
| T3Cp1_default_amended2 | x++ > e+ s1+ | GeV | 0.0470393735 | 0.0470393731 | 1e-05 | pass |
| T3Cp1_default_amended2 | x++ > e+ s2+ | GeV | 0.000121878039 | 0.000121878008 | 1e-05 | pass |
| T3Cp1_default_amended2 | x++ > ve(~) s++ | GeV | 0.0335717458 | 0.0335717443 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > ve(~) s1+ | GeV | 0.0236054999 | 0.0236055008 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > ve(~) s2+ | GeV | 0.0167631145 | 0.0167631118 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > e+ s0r | GeV | 0.0120136624 | 0.0120136589 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > e+ s0i | GeV | 0.0115669634 | 0.0115669596 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > e- s++ | GeV | 0.0167858729 | 0.0167858709 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > ve(~) s0r | GeV | 0.0240273248 | 0.024027327 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > ve(~) s0i | GeV | 0.0231339267 | 0.0231339292 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > e- s1+ | GeV | 0.000171626344 | 0.000171626359 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > e- s2+ | GeV | 0.0334043509 | 0.0334043507 | 1e-05 | pass |
| T3Cp1_default_amended2 | s2+ > s1+ Z | GeV | 0.00164214972 | 0.0016421495 | 1e-05 | pass |
| T3Cp1_default_amended2 | total width of s0r | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended2 | total width of s0i | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended2 | total width of s1+ | GeV | 0 | 0 | — | pass |
| T3Cp1_default_amended2 | total width of s2+ | GeV | 0.00418694739 | 0.004186947 | — | pass |
| T3Cp1_default_amended2 | total width of s++ | GeV | 0.00240412196 | 0.002404122 | — | pass |
| T3Cp1_default_amended2 | total width of x++ | GeV | 0.0807329974 | 0.080733 | — | pass |
| T3Cp1_default_amended2 | total width of x+ | GeV | 0.0807351131 | 0.08073511 | — | pass |
| T3Cp1_default_amended2 | total width of x0 | GeV | 0.0807372288 | 0.08073723 | — | pass |
| T3Cp1_default_amended | s2+ > s0r W+ | GeV | 0.00195128424 | 0.00195128394 | 1e-05 | pass |
| T3Cp1_default_amended | s2+ > s0i W+ | GeV | 0.000593513442 | 0.000593513554 | 1e-05 | pass |
| T3Cp1_default_amended | s++ > s1+ W+ | GeV | 0.00240412196 | 0.002404122 | 1e-05 | pass |
| T3Cp1_default_amended | x++ > e+ s1+ | GeV | 0.0470393735 | 0.0470393731 | 1e-05 | pass |
| T3Cp1_default_amended | x++ > e+ s2+ | GeV | 0.000121878039 | 0.000121878008 | 1e-05 | pass |
| T3Cp1_default_amended | x++ > ve(~) s++ | GeV | 0.0335717458 | 0.0335717443 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > ve(~) s1+ | GeV | 0.0236054999 | 0.0236055008 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > ve(~) s2+ | GeV | 0.0167631145 | 0.0167631118 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > e+ s0r | GeV | 0.0120136624 | 0.0120136589 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > e+ s0i | GeV | 0.0115669634 | 0.0115669596 | 1e-05 | pass |
| T3Cp1_default_amended | x+ > e- s++ | GeV | 0.0167858729 | 0.0167858709 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > ve(~) s0r | GeV | 0.0240273248 | 0.024027327 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > ve(~) s0i | GeV | 0.0231339267 | 0.0231339292 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > e- s1+ | GeV | 0.000171626344 | 0.000171626359 | 1e-05 | pass |
| T3Cp1_default_amended | x0 > e- s2+ | GeV | 0.0334043509 | 0.0334043507 | 1e-05 | pass |
| T3Cp1_f_14_amended | x++ > e+ s1+ | GeV | 0.355019498 | 0.355019452 | 1e-05 | pass |
| T3Cp1_f_14_amended | x++ > e+ s2+ | GeV | 0.0703457474 | 0.0703457483 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > ve(~) s1+ | GeV | 0.177509749 | 0.177509776 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > ve(~) s2+ | GeV | 0.0351728737 | 0.0351728765 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > e+ s0r | GeV | 0.108122962 | 0.108122973 | 1e-05 | pass |
| T3Cp1_f_14_amended | x+ > e+ s0i | GeV | 0.10410267 | 0.104102661 | 1e-05 | pass |
| T3Cp1_f_14_amended | x0 > ve(~) s0r | GeV | 0.216245924 | 0.216245925 | 1e-05 | pass |
| T3Cp1_f_14_amended | x0 > ve(~) s0i | GeV | 0.208205341 | 0.208205375 | 1e-05 | pass |
| T3Cp1_f_15_amended | x++ > vm(~) s++ | GeV | 0.652139221 | 0.6521392 | 1e-05 | pass |
| T3Cp1_f_15_amended | x+ > vm(~) s1+ | GeV | 0.0798764392 | 0.0798764513 | 1e-05 | pass |
| T3Cp1_f_15_amended | x+ > vm(~) s2+ | GeV | 0.247039451 | 0.247039433 | 1e-05 | pass |
| T3Cp1_f_15_amended | x+ > mu- s++ | GeV | 0.326069611 | 0.326069615 | 1e-05 | pass |
| T3Cp1_f_15_amended | x0 > mu- s1+ | GeV | 0.159752878 | 0.159752881 | 1e-05 | pass |
| T3Cp1_f_15_amended | x0 > mu- s2+ | GeV | 0.494078902 | 0.494078919 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x++ > ta+ s1+ | GeV | 0.157786143 | 0.15778611 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x++ > ta+ s2+ | GeV | 0.0312646119 | 0.0312646073 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x++ > vt(~) s++ | GeV | 0.254741883 | 0.254741878 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > vt(~) s1+ | GeV | 0.110094956 | 0.110094943 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > vt(~) s2+ | GeV | 0.112132174 | 0.112132162 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > ta+ s0r | GeV | 0.0480545422 | 0.0480545403 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > ta+ s0i | GeV | 0.0462677283 | 0.0462677187 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x+ > ta- s++ | GeV | 0.127370374 | 0.127370401 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > vt(~) s0r | GeV | 0.0961092994 | 0.096109289 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > vt(~) s0i | GeV | 0.0925357069 | 0.0925356884 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > ta- s1+ | GeV | 0.0624033493 | 0.0624033318 | 1e-05 | pass |
| T3Cp1_f_tau_ikisi_amended | x0 > ta- s2+ | GeV | 0.192998554 | 0.192998546 | 1e-05 | pass |
| T3Cp1_default_amended2 | s2+ > s0r W+ | GeV | 0.00195128424 | 0.00195128394 | 1e-05 | pass |
| T3Cp1_default_amended2 | s2+ > s0i W+ | GeV | 0.000593513442 | 0.000593513554 | 1e-05 | pass |
| T3Cp1_default_amended2 | s++ > s1+ W+ | GeV | 0.00240412196 | 0.002404122 | 1e-05 | pass |
| T3Cp1_default_amended2 | x++ > e+ s1+ | GeV | 0.0470393735 | 0.0470393731 | 1e-05 | pass |
| T3Cp1_default_amended2 | x++ > e+ s2+ | GeV | 0.000121878039 | 0.000121878008 | 1e-05 | pass |
| T3Cp1_default_amended2 | x++ > ve(~) s++ | GeV | 0.0335717458 | 0.0335717443 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > ve(~) s1+ | GeV | 0.0236054999 | 0.0236055008 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > ve(~) s2+ | GeV | 0.0167631145 | 0.0167631118 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > e+ s0r | GeV | 0.0120136624 | 0.0120136589 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > e+ s0i | GeV | 0.0115669634 | 0.0115669596 | 1e-05 | pass |
| T3Cp1_default_amended2 | x+ > e- s++ | GeV | 0.0167858729 | 0.0167858709 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > ve(~) s0r | GeV | 0.0240273248 | 0.024027327 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > ve(~) s0i | GeV | 0.0231339267 | 0.0231339292 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > e- s1+ | GeV | 0.000171626344 | 0.000171626359 | 1e-05 | pass |
| T3Cp1_default_amended2 | x0 > e- s2+ | GeV | 0.0334043509 | 0.0334043507 | 1e-05 | pass |
| T3Cp1_default_amended2 | s2+ > s1+ Z | GeV | 0.00164214972 | 0.0016421495 | 1e-05 | pass |

A dash means the row has no separate bound or decision in this extract. For ratios the unit is 1. The JSON record preserves full precision, grouped decay channels and earlier attempts. Digest keys identify the source documents. Point identifiers and particle names follow the benchmark records.

## Scope

This is a numerical extract of an earlier validation. The overall decision comes from the archived record. No fresh simulation or independent certification is claimed. Only the listed benchmarks are covered. These results do not establish higher-order corrections, detector performance or agreement elsewhere in parameter space.



The SHA-256 digests identify the source records and criterion documents used for this extract. Literature identifiers in the primary criteria include 1308.3655v2, 2003.04157v1, 2106.00481v1, 2112.11742v2, 2406.17850v2.

## Earlier attempts

After the gauge boson labels were corrected, the 15 listed default channels agreed, but MadGraph found an additional decay of s2+ to s1+ Z with a width of 0.0016421495 GeV. The amended reference included this open channel and increased the total width to 0.004186947394387385 GeV. The regenerated model passed the repeated default width check with the same relative channel tolerance of 1e-5. See the `previous_attempts` field in [the results](results.json).

## Earlier attempts

After the gauge boson labels were corrected, the 15 listed default channels agreed, but MadGraph found an additional decay of s2+ to s1+ Z with a width of 0.0016421495 GeV. The amended reference included this open channel and increased the total width to 0.004186947394387385 GeV. The regenerated model passed the repeated default width check with the same relative channel tolerance of 1e-5. See the `previous_attempts` field in [the results](results.json).
