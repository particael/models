# VLL_Doublet_Ym3h_MuMix

A vector-like lepton doublet (1,2,-3/2) with charges −1 and −2.

**Physics source.** [arXiv:1404.2375v3](https://arxiv.org/abs/1404.2375v3), Eqs. (1)–(3), (5)–(10) and (12)–(13).

**Implementation choices.** Only the muon mixes. The muon mass is set to zero and the vector mass input defaults to 600 GeV.

**Scope.** Finite muon mass effects and mixing with other flavours are excluded.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > xd2++ xd2--` was 2.4e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
