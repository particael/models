# Particael_RZY13_T3C_am1

Z₂-odd sector with one complex doublet (1,2,-1/2) and three generations of Majorana triplets (1,3,0).

**Physics source.** [arXiv:1308.3655v2](https://arxiv.org/abs/1308.3655v2), Table 30, T3-C, α = −1. Lagrangian in [arXiv:2003.04157v1](https://arxiv.org/abs/2003.04157v1), Eq. (E.33).

**Implementation choices.** Divide the classification hypercharge by two for Q = T₃ + Y. Default fermion mass inputs are 400, 1500 and 2500 GeV.

**Scope.** These assignments alone do not reproduce a neutrino-mass fit or a cosmological benchmark.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > x1+ x1-` was 2.33e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
