# VLL_Doublet_Ym3h_Min

One vector-like Dirac fermion (1,2,-3/2), Q = T₃ + Y.

**Physics source.** [arXiv:1404.2375v3](https://arxiv.org/abs/1404.2375v3), Eqs. (1)–(3), λ₂ = 0.

**Implementation choices.** Only gauge interactions. All components share a tree mass of 400 GeV by default.

**Scope.** No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `0.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > x2d2-- x2d2++` was 2.33e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
