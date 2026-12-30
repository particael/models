# Validation of `lstar_emu`

## Two independent calculations

For `a a > ex- ex+ QED=2 NPM=0 NPC=0`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 2500 | 0.04812725929 | 0.04812725929 | 8.88e-16 |
| 3333.33333 | 0.04732219307 | 0.04732219307 | 2.44e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 145 vertex pairs. 137 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 23 checks on 7 processes, including 2 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

All six additional electroweak comparisons passed. See the [electroweak test](validation/README.md).

Default widths omit three-body contact decays. A gauge-only pair rate does not test single production. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
