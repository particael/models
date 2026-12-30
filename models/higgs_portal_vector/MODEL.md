# Particael_Higgs_Portal_Vector_DM

A real massive spin-one Standard Model singlet coupled to the Higgs.

**Physics source.** [arXiv:2208.05505v2](https://arxiv.org/abs/2208.05505v2), Sec. 3.1, Eqs. (3.1)–(3.2).

**Implementation choices.** The default vector mass is 50 GeV and the portal input is 0.01.

**Scope.** The effective portal alone does not demonstrate ultraviolet consistency or relic abundance.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `t t~ > vdm vdm` was 3.33e-16. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
