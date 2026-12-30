# Validation of `higgs_portal_vector`

## Two independent calculations

For `t t~ > vdm vdm`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 500 | 0.01485077334 | 0.01485077334 | 0 |
| 1000 | 0.01823034219 | 0.01823034219 | 3.33e-16 |

The original run met the bound. Both the [initial run](validation/pair-initial.json) and the independent repeat use the recorded Higgs width.

## Structural and process checks

[particael-check](validation/structural.json) compared 83 vertex pairs. 83 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 10 checks on 3 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 6 comparison entries. Its verdict belongs to that campaign. The earlier check lacked an external massless vector. A new radiative top-pair channel supplies the photon Ward test.

The effective portal alone does not demonstrate ultraviolet consistency or relic abundance. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
