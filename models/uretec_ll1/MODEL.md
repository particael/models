# Particael_CZZ18_LL1

A pair of Z₂-odd Weyl doublets (1,2,±1/2) and a real scalar (1,1,0).

**Physics source.** [arXiv:1804.00009v2](https://arxiv.org/abs/1804.00009v2), Table 1, LL column 5 and App. B.1, Eqs. (B.6)–(B.9).

**Implementation choices.** The conjugate doublet uses the equivalent SU(2) doublet basis. The default Dirac mass is 500 GeV.

**Scope.** The tree-level implementation does not determine the muon magnetic moment or relic abundance.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `2.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > f- f+` was 2.44e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
