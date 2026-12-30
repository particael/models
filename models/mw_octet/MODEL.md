# Particael_MW_Octet

A colour-octet scalar doublet (8,2,1/2).

**Physics source.** [arXiv:hep-ph/0606172v3](https://arxiv.org/abs/hep-ph/0606172v3), Eqs. (4)–(6), (12)–(15) and (38)–(40).

**Implementation choices.** An illustrative input combines a 750 GeV octet mass parameter with real η_U = 0.3 and η_D = 0.

**Scope.** The benchmark does not establish flavour constraints or loop corrections to Higgs production.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > s8p s8m` was 1.25e-13. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
