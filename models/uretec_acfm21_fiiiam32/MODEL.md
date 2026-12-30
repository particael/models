# Particael_ACFM21_FIIIAm32

Z₂-odd fields in the implementation basis. Dirac (1,2,-3/2) and complex scalars (3,3,5/3) and (1,3,-1).

**Physics source.** [arXiv:2103.09835v1](https://arxiv.org/abs/2103.09835v1), Table 2, F_IIIA, Y = −3/2, Eq. (2).

**Implementation choices.** Scalar conjugation follows the model input. Particael specifies the scalar potential and sets the Dirac mass input to 1000 GeV by default.

**Scope.** Tree amplitudes do not establish a flavour fit or a relic-density prediction.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.4`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > pqa pqa~` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
