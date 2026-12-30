# Source map for EW16

The absolute normalisation comes from [arXiv:2112.11742v2](https://arxiv.org/abs/2112.11742v2), Eqs. (C.29)–(C.32), and [arXiv:2406.17850v2](https://arxiv.org/abs/2406.17850v2), Eq. (A.2). In the latter, use a colour dimension of one and the positive W branch. Substituting t̂, û = M² − s(1 ∓ b z)/2 and dt̂/dz = sb/2 gives the angular dependence in the [calculation](README.md). The compressed chiral-amplitude form, example energy, mass, selected components, input values and numerical tolerance are choices for this comparison.

| Model | Field assignment and source | Restriction for this calculation |
|---|---|---|
| doublet_ym3h_min | [1404.2375v3](https://arxiv.org/abs/1404.2375v3), Eqs. (1)–(3) | Vector doublet, Y = −3/2, all λ₂ mixings zero |
| triplet_ym1_min | [1309.7396v3](https://arxiv.org/abs/1309.7396v3), Eqs. (1)–(3) | Vector triplet, Y = −1, all λ₃ mixings zero |
| quadruplet_ym1h | [1310.0609v3](https://arxiv.org/abs/1310.0609v3), Eqs. (53)–(57) | Keep only the vector quadruplet gauge sector. Convert doubled hypercharge −1 to Y = −1/2. |
| quadruplet_ym3h | [hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Eq. (1) and Table 1 | Dirac field, conjugate assignment Y = −3/2 |
| quintuplet_dirac_y0 | [1506.03445v1](https://arxiv.org/abs/1506.03445v1), Eq. (2) | Dirac normalisation, Y = 0. Select one charged species even where another has the same charge. |
| quintuplet_dirac_ym1 | [hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Eq. (1), and [2211.11899v1](https://arxiv.org/abs/2211.11899v1), Eq. (1) | Dirac field, Y = −1, degenerate gauge sector |
| quintuplet_majorana_y0 | [2309.11562v2](https://arxiv.org/abs/2309.11562v2), App. A.1, and [1204.6599v2](https://arxiv.org/abs/1204.6599v2), Eq. (23) | Both selected channels contain only charged Dirac states. No identical-particle factor applies. The neutral Majorana sector remains untested. |
| lstar_emu | [hep-ph/0208041v2](https://arxiv.org/abs/hep-ph/0208041v2), weak doublet assignment, and [1511.01407v2](https://arxiv.org/abs/1511.01407v2), Eqs. (1)–(2) | Electron-family vector doublet, Y = −1/2. Exclude transition and contact operators with NPM = NPC = 0. The muon family, single production and magnetic transition widths remain untested. |

The gauge-only specialisation assumes a common tree mass within each multiplet and no mixing with light fermions. The external parameter names and their original defaults in [plan.json](plan.json) describe these implementations. The mass assignments in the comparison are separate choices. None of the primary papers is claimed to report these 16 numerical results.
