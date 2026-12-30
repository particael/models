# PVLL_Mu_DarkPhoton

A vector-like lepton (1,1,-1) with unit dark charge, a dark photon and a complex dark Higgs of unit dark charge.

**Physics source.** [arXiv:2511.00578v3](https://arxiv.org/abs/2511.00578v3), Eqs. (1)–(13), (18) and (20), App. A.

**Implementation choices.** Muon mixing only. Selected defaults include a 1000 GeV heavy lepton, a 90 GeV dark photon and dark gauge coupling 0.45.

**Scope.** No multi-flavour fit or collider sensitivity projection is established.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > mup mup~` was 2.44e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
