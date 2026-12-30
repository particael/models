# VLL_Quintuplet_Majorana_Y0

One (1,5,0) multiplet with a neutral Majorana fermion and charged Dirac fermions of charge 1 and 2.

**Physics source.** [arXiv:2309.11562v2](https://arxiv.org/abs/2309.11562v2), App. A.1, Eqs. (A.1)–(A.3). Charged currents in [arXiv:1204.6599v2](https://arxiv.org/abs/1204.6599v2), Eq. (23).

**Implementation choices.** Gauge interactions alone with a common 400 GeV tree mass by default.

**Scope.** Charged-pair tests do not constrain neutral Majorana amplitudes or radiative mass splitting.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `0.1`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > q5m++ q5m--` was 2.33e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
