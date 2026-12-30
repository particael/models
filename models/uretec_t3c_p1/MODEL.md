# Particael_RZY13_T3C_ap1

Z₂-odd sector with complex doublets (1,2,1/2) and (1,2,3/2) with a Dirac fermion (1,3,1).

**Physics source.** [arXiv:1308.3655v2](https://arxiv.org/abs/1308.3655v2), Table 30, T3-C, α = +1. Lagrangian in [arXiv:2003.04157v1](https://arxiv.org/abs/2003.04157v1), Eq. (E.34).

**Implementation choices.** Divide the classification hypercharge by two for Q = T₃ + Y. The default fermion mass input is 600 GeV.

**Scope.** These assignments alone do not reproduce a neutrino-mass fit or a cosmological benchmark.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > x++ x--` was 2.4e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
