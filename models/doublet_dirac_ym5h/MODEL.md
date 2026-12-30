# Particael_VLL_Doublet_Dirac_Ym5h

One vector-like Dirac fermion (1,2,-5/2), Q = T₃ + Y.

**Physics source.** [arXiv:1705.01489v1](https://arxiv.org/abs/1705.01489v1), PDF p. 12, field χ₁ (2F, Y = 5/2), conjugate assignment. Gauge sector from [arXiv:hep-ph/0512090v4](https://arxiv.org/abs/hep-ph/0512090v4), Eq. (1).

**Implementation choices.** Only gauge interactions. All components share a tree mass of 1000 GeV by default.

**Scope.** No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > d2e2--- d2e2+++` was 2.42e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
