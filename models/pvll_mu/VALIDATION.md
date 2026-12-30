# Validation of `pvll_mu`

## Two independent calculations

For `a a > mup mup~`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 2500 | 0.04812725929 | 0.04812725929 | 8.88e-16 |
| 3333.33333 | 0.04732219307 | 0.04732219307 | 2.44e-14 |

**The original run missed the bound.** Its finite-width amplitudes were being compared with a zero-width prediction. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 228 vertex pairs. 165 were nonzero. It reported no findings and skipped 29 ghost vertices by design.

[MadGraph](validation/tree.json) passed 16 checks on 5 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 10 comparison entries. Its verdict belongs to that campaign.

No multi-flavour fit or collider sensitivity projection is established. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
