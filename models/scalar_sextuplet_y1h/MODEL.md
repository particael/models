# Particael_Scalar_6plet_Y1o2

One complex scalar (1,6,1/2), Q = T₃ + Y.

**Physics source.** [arXiv:2008.06821v2](https://arxiv.org/abs/2008.06821v2), Eqs. (1), (4), (5) and (A1).

**Implementation choices.** Keep the gauge kinetic term and a common tree mass, set to 1000 GeV by default.

**Scope.** No Higgs portal, radiative splitting or relic-density prediction is included in this comparison.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > s6a1+++ s6a1---` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
