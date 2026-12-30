# Particael_CZZ18_RR7

Z₂-odd Weyl fermion with a Majorana mass (1,3,0) and complex scalar (1,3,-1).

**Physics source.** [arXiv:1804.00009v2](https://arxiv.org/abs/1804.00009v2), Table 1, RR column 7, hypercharge convention in Eq. (2.1).

**Implementation choices.** Particael supplies the contractions and potential for this field assignment. The default fermion mass input is 500 GeV.

**Scope.** The classification fixes the representations. A muon magnetic-moment calculation requires a separate loop analysis.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > f+ f-` was 2.44e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
