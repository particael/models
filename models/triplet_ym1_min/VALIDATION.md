# Validation of `triplet_ym1_min`

## Two independent calculations

For `a a > x3t3-- x3t3++`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 1492 | 2.161989021 | 2.161989021 | 7.77e-16 |
| 1989.33333 | 2.125823564 | 2.125823564 | 2.38e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 96 vertex pairs. 88 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 16 checks on 5 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

All six additional electroweak comparisons passed. See the [electroweak test](validation/README.md). The complete new suite includes the corrected channel `u d~ > x3t10 x3t2+`. The two historical partial runs are documented [separately](../../docs/legacy_static.md).

No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
