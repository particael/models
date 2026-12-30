# Particael_ACFM21_SIIB

Z₂-odd fields in the implementation basis. Majorana (1,1,0), Dirac (anti-3,1,-2/3) and complex scalar (3,2,1/6).

**Physics source.** [arXiv:2103.09835v1](https://arxiv.org/abs/2103.09835v1), Table 3, S_IIB, Eq. (3). See also Sec. 4.6, Eq. (46).

**Implementation choices.** The neutral multiplet uses a Majorana mass of 300 GeV by default. Particael specifies the scalar potential and sets the Dirac mass input to 1400 GeV by default.

**Scope.** Tree amplitudes do not establish a flavour fit or a relic-density prediction.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.3`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > phu phu~` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
