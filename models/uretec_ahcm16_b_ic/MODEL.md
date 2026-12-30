# Particael_AHCM16_bIC

Two Dirac fermions (3,2,1/6) and (8,2,-1/2) and a real scalar (8,1,0).

**Physics source.** [arXiv:1608.07832v2](https://arxiv.org/abs/1608.07832v2), Eq. (3), representation tables on PDF p. 5 and real scalar case on p. 6.

**Implementation choices.** Class b, assignment I C with X = 0. Use a colour generator for the quark vertex and default fermion masses of 1200 and 1100 GeV respectively.

**Scope.** The model record does not validate loop-level flavour observables.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.3`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > qpu qpu~` was 2.38e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
