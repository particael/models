# Particael_VLL_Singlet_Dirac_Ym8

A vector-like Dirac fermion (1,1,-8).

**Physics source.** [arXiv:2204.03667v2](https://arxiv.org/abs/2204.03667v2), Eqs. (2.2)–(2.3).

**Implementation choices.** The particle carries charge −8 in positron units. The default mass is 1000 GeV. Only gauge interactions are included.

**Scope.** The implementation supplies no decay scenario. Detector response and higher-order electromagnetic corrections require separate studies.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > s1k-------- s1k++++++++` was 2.44e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
