# Validation of `doublet_dirac_ym5h`

## Two independent calculations

For `a a > d2e2--- d2e2+++`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 2500 | 3.898308003 | 3.898308003 | 6.66e-16 |
| 3333.33333 | 3.833097638 | 3.833097638 | 2.42e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 84 vertex pairs. 84 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 6 comparison entries. Its verdict belongs to that campaign.

No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
