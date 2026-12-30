# Validation of `vlq_by`

## Two independent calculations

For `a a > vly vly~`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 2481.93513 | 0.4629845479 | 0.4629845479 | 6.66e-16 |
| 3309.24684 | 0.4552398056 | 0.4552398056 | 2.38e-14 |

**The original run missed the bound.** Its finite-width amplitudes were being compared with a zero-width prediction. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 159 vertex pairs. 104 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 26 checks on 7 processes, including 5 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 35 comparison entries. Its verdict belongs to that campaign. Earlier measurements use the original particle identifiers. See the [migration record](recipe/pdg-migration.json).

No general three-family mixing or electroweak precision fit is inferred. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
