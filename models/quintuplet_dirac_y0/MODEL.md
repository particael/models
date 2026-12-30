# VLL_Quintuplet_Dirac_Y0

One vector-like Dirac fermion (1,5,0), Q = T₃ + Y.

**Physics source.** [arXiv:1506.03445v1](https://arxiv.org/abs/1506.03445v1), Eqs. (1)–(2), Dirac case. Gauge sector from [arXiv:hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Eq. (1).

**Implementation choices.** Only gauge interactions. All components share a tree mass of 599 GeV by default.

**Scope.** No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `0.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > q5a1++ q5a1--` was 2.31e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
