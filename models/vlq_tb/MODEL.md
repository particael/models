# Particael_VLQ_TB

A vector-like quark doublet (T, B) in (3,2,1/6).

**Physics source.** [arXiv:1306.0572v3](https://arxiv.org/abs/1306.0572v3), Table 1, Eqs. (1)–(7) and Apps. A–B.

**Implementation choices.** The top and bottom sectors mix with the new quarks. Default mixing input sRu = sRd = 0.10.

**Scope.** No general three-family mixing or electroweak precision fit is inferred.

## Using the model

Read the [input notes](model/README.md) and [generation guide](recipe/GENERATE_UFO.md). The input declares version `1.0`. Each model is loaded separately. Quantum numbers use Q = T₃ + Y unless the source explicitly uses another convention.

The [validation record](VALIDATION.md) covers MadGraph5_aMC@NLO 3.5.17 at tree level. The largest relative error in the two-energy test of `a a > vlb vlb~` was 2.35e-14. This check covers a single channel. For other comparison points see the [numerical record](validation/README.md).

Cite the underlying physics sources first. Identify this [model record](CITATION.cff) by its repository commit.
