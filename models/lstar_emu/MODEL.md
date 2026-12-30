# Excited_Leptons_emu_CI_GM

Excited electron and muon families, each a vector-like (1,2,-1/2) doublet with a neutral partner.

**Physics source.** [arXiv:1511.01407v2](https://arxiv.org/abs/1511.01407v2), Eqs. (1)–(2) and Table 2. Two-body widths in [arXiv:hep-ph/0208041v2](https://arxiv.org/abs/hep-ph/0208041v2), Eqs. (9)–(14).

**Implementation choices.** Magnetic transitions and a left-handed contact production term. Defaults use 1000 GeV masses, a 10 TeV scale and f = f′ = 1.

**Scope.** Default widths omit three-body contact decays. A gauge-only pair rate does not test single production.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `0.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > ex- ex+ QED=2 NPM=0 NPC=0` was 2.44e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
