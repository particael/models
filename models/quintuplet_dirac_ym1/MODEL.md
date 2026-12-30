# VLL_Quintuplet_Dirac_Ym1

One vector-like Dirac fermion (1,5,-1), Q = T₃ + Y.

**Physics source.** [arXiv:hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Sec. 2, conjugate of the Y = 1 assignment. Gauge sector from [arXiv:hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Eq. (1).

**Implementation choices.** Only gauge interactions. All components share a tree mass of 400 GeV by default.

**Scope.** No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `0.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > q5b5--- q5b5+++` was 2.33e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
