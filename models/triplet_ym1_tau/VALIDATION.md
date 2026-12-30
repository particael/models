# Validation of `triplet_ym1_tau`

## Two independent calculations

For `a a > sl2-- sl2++`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 500 | 19.25090372 | 19.25090372 | 5.55e-16 |
| 666.666667 | 18.92887723 | 18.92887723 | 2.33e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 186 vertex pairs. 125 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 19 checks on 6 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 11 comparison entries. Its verdict belongs to that campaign. Earlier measurements use the original particle identifiers. See the [migration record](recipe/pdg-migration.json).

This flavour choice cannot reproduce a flavour-democratic signal without changing the model. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
