# VLL_Triplet_Ym1_TauMix

A vector-like lepton triplet (1,3,-1) with charges 0, −1 and −2.

**Physics source.** [arXiv:1309.7396v3](https://arxiv.org/abs/1309.7396v3), Eqs. (1)–(3), (5), (7), (10)–(14), (16) and (21)–(22).

**Implementation choices.** Only the tau family mixes. The default vector mass input is 200 GeV.

**Scope.** This flavour choice cannot reproduce a flavour-democratic signal without changing the model.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > sl2-- sl2++` was 2.33e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
