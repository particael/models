# Validation of `quadruplet_ym3h`

## Two independent calculations

For `a a > q4b4--- q4b4+++`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 6500 | 0.5766727814 | 0.5766727814 | 9.99e-16 |
| 8666.66667 | 0.5670262779 | 0.5670262779 | 2.35e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 99 vertex pairs. 91 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

All six additional electroweak comparisons passed. See the [electroweak test](validation/README.md).

No radiative mass splitting, decay model or hadron-level rate is inferred from this gauge sector. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
