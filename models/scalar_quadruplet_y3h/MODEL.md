# Particael_Scalar_4plet_Y3o2

One complex scalar (1,4,3/2), Q = T₃ + Y.

**Physics source.** [arXiv:hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Eq. (1) and Table 1. Weak generators in [arXiv:1310.0609v3](https://arxiv.org/abs/1310.0609v3), Eq. (56).

**Implementation choices.** Keep the gauge kinetic term and a common tree mass, set to 1000 GeV by default.

**Scope.** No Higgs portal, radiative splitting or relic-density prediction is included in this comparison.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > s4a1+++ s4a1---` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
