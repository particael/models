# Validation of `uretec_acfm21_siib`

## Two independent calculations

For `a a > phu phu~`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 2500 | 0.005398254177 | 0.005398254177 | 4.44e-16 |
| 3333.33333 | 0.003504693458 | 0.003504693458 | 1.25e-13 |

**The original run missed the bound.** Its finite-width amplitudes were being compared with a zero-width prediction. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 132 vertex pairs. 132 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 27 comparison entries. Its verdict belongs to that campaign. Earlier measurements use the original particle identifiers. See the [migration record](recipe/pdg-migration.json).

Tree amplitudes do not establish a flavour fit or a relic-density prediction. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
