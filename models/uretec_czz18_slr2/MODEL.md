# Particael_CZZ18_SLR2

Z₂-odd Majorana fermion (1,1,0) and complex scalars (1,1,1) and (1,2,1/2).

**Physics source.** [arXiv:1804.00009v2](https://arxiv.org/abs/1804.00009v2), Table 2, SLR[2], Eq. (2.5).

**Implementation choices.** The first scalar is written as the conjugate of S_L. The default trilinear input is 150 GeV at electroweak order one.

**Scope.** The original rate test could not distinguish an incorrect trilinear order. The separate Higgs-exchange check tests order selection only.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.4`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > sp1+ sp1-` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
