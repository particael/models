# Particael_Scalar_Singlet_Z3

A complex scalar (1,1,0) with a nontrivial Z₃ charge.

**Physics source.** [arXiv:1806.11281v2](https://arxiv.org/abs/1806.11281v2), Sec. 2.2, Eq. (4), and Eqs. (11) and (17).

**Implementation choices.** The singlet has zero vacuum expectation value. Defaults include mass 50 GeV, portal coupling 0.01, self-coupling 0.1 and cubic input 10 GeV.

**Scope.** Vacuum stability and cosmological abundance require independent checks.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `t t~ > sz3 sz3~` was 4.44e-16. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
