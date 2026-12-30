# Excited_Quark_Doublet

A vector-like excited-quark doublet (3,2,1/6) containing u* and d*.

**Physics source.** [arXiv:1508.02288v2](https://arxiv.org/abs/1508.02288v2), Eqs. (1), (2), (10) and (11).

**Implementation choices.** First generation only. Both the mass and compositeness scale default to 5000 GeV with unit transition weights.

**Scope.** The effective interactions do not specify a high-energy completion or a next-to-leading-order prediction.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > uex uex~` was 2.33e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
