# Validation of `scalar_singlet_z3`

## Two independent calculations

For `t t~ > sz3 sz3~`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 500 | 4.944077682e-05 | 4.944077682e-05 | 2.22e-16 |
| 1000 | 3.682618425e-06 | 3.682618425e-06 | 4.44e-16 |

The original run met the bound. Both the [initial run](validation/pair-initial.json) and the independent repeat use the recorded Higgs width.

## Structural and process checks

[particael-check](validation/structural.json) compared 85 vertex pairs. 85 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 6 comparison entries. Its verdict belongs to that campaign. The earlier check lacked an external massless vector. A new radiative top-pair channel supplies the photon Ward test.

Vacuum stability and cosmological abundance require independent checks. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
