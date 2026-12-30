# Validation of `uretec_t3c_m1`

## Two independent calculations

For `a a > x1+ x1-`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 1000 | 0.3007953706 | 0.3007953706 | 8.88e-16 |
| 1333.33333 | 0.2957637067 | 0.2957637067 | 2.33e-14 |

The original run met the bound. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 186 vertex pairs. 186 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 16 checks on 5 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 29 comparison entries. Its verdict belongs to that campaign.

The [initial sequence at 1 TeV](validation/tree-initial.json) did not pass. The default electron channel has zero squared amplitude and supplied no gauge or Lorentz comparison. The recorded alternative uses tau leptons. The five nonzero processes were repeated at 2 TeV to satisfy the mass separation rule. The zero channel counts as no evidence.

These assignments alone do not reproduce a neutrino-mass fit or a cosmological benchmark. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
