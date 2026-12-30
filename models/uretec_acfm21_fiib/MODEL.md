# Particael_ACFM21_FIIB

Z₂-odd fields in the implementation basis. Dirac (3,2,1/6), real scalar (1,1,0) and complex scalar (3,1,2/3).

**Physics source.** [arXiv:2103.09835v1](https://arxiv.org/abs/2103.09835v1), Table 2, F_IIB, Eq. (2).

**Implementation choices.** Scalar conjugation follows the model input. Particael specifies the scalar potential and sets the Dirac mass input to 1200 GeV by default.

**Scope.** The original novelty test failed. A later assessment counted complete models separately. Tree amplitudes do not establish a flavour fit or a relic-density prediction.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.4`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > pla pla~` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
