# Particael_Scalar_Singlet_Y8

A complex scalar (1,1,8).

**Physics source.** [arXiv:2204.03667v2](https://arxiv.org/abs/2204.03667v2), Eqs. (2.1) and (2.3).

**Implementation choices.** The scalar has charge +8 and a default mass of 1000 GeV. The interaction sector is gauge only.

**Scope.** No scalar portal, detector response or higher-order electromagnetic correction is tested.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > s1y8++++++++ s1y8--------` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
