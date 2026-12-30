# Validation of `uretec_czz18_slr7`

## Two independent calculations

For `a a > sp1+ sp1-`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 1506.27303 | 0.0250939903 | 0.0250939903 | 7.77e-16 |
| 2008.36405 | 0.01629170112 | 0.01629170112 | 1.25e-13 |

**The original run missed the bound.** Its finite-width amplitudes were being compared with a zero-width prediction. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 242 vertex pairs. 242 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 38 comparison entries. Its verdict belongs to that campaign. The [trilinear-order test](../../check/slr/SLR-validation.md) distinguishes this assignment from the previous one.

The original rate test could not distinguish an incorrect trilinear order. The separate Higgs-exchange check tests order selection only. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
