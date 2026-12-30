# Validation of `quintuplet_dirac_ym3`

## Two independent calculations

For `a a > q5d5----- q5d5+++++`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 2500 | 30.07953706 | 30.07953706 | 5.55e-16 |
| 3333.33333 | 29.57637067 | 29.57637067 | 2.44e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 93 vertex pairs. 93 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 6 comparison entries. Its verdict belongs to that campaign.

No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
