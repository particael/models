# Validation of `uretec_acfm21_fiib`

## Two independent calculations

For `a a > pla pla~`, both integrated tree-level rates agree within the fixed relative bound of 10⁻⁷. See the [full inputs and results](validation/pair.json) and [method](../../check/pair/README.md).

| Centre-of-mass energy (GeV) | Analytical (pb) | MadGraph (pb) | Relative error |
|---:|---:|---:|---:|
| 3500 | 0.002754211315 | 0.002754211315 | 6.66e-16 |
| 4666.66667 | 0.001788108907 | 0.001788108907 | 1.25e-13 |

**The original run missed the bound.** Its finite-width amplitudes were being compared with a zero-width prediction. The [initial run](validation/pair-initial.json) and [separate finite-width calculation](../../check/width/README.md) retain that comparison. The new Born run sets external decay widths to zero.

## Structural and process checks

[particael-check](validation/structural.json) compared 118 vertex pairs. 118 were nonzero. It reported no findings and skipped 24 ghost vertices by design.

[MadGraph](validation/tree.json) passed 13 checks on 4 processes, including 1 Ward checks with a massless vector. For the independent default parameter card test see [card.json](validation/card.json).

## Additional evidence and limitations

The [earlier record](validation/README.md) has 33 comparison entries. Its verdict belongs to that campaign.

The original novelty test failed. A later assessment counted complete models separately. Tree amplitudes do not establish a flavour fit or a relic-density prediction. The current comparisons do not establish loop accuracy or detector-level agreement. The [input identity](recipe/inputs.json) and [per-file hashes](recipe/UFO.sha256) identify the materials checked. See the [scope of regeneration](../../docs/METHOD.md) before comparing files.
