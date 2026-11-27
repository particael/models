# Observations on the simulation tools

Things we saw the tools do incompletely or unexpectedly while building and validating the models in this repository. Each entry says what happens, where in the tool it comes from, how we handle it on our side, and what could be proposed upstream. An entry moves to [`UPSTREAM.md`](UPSTREAM.md) once it has been reproduced on the current release of the tool with a minimal example and a proposal has been sent.

Status of this page: observed with MadGraph5_aMC@NLO 3.5.17; not yet reproduced on the current release. Nothing here has been reported upstream yet.

## MadGraph5_aMC@NLO

### O-01 Automatic widths use only the two-body formulas a model ships

**What happens.** When a model's `decays.py` contains two-body partial-width formulas for a particle, the automatic width computation takes the two-body width from those formulas only and does not generate two-body decay diagrams in addition. If the formula list is incomplete (for example it lists the electron channel of a state that also has a muon vertex with the same couplings), the missing channel is silently left out of the total width.

**Where.** `madgraph/interface/madgraph_interface.py`, the branch that sets `skip_2body` when `partial_widths` exist (lines 8755–8822 in 3.5.17) and its use at line 9088.

**On our side.** The affected model record states it and uses the fixed width of the model file; for another parameter point the width has to be entered by hand.

**Possible proposal.** Compare the two-body channels that follow from the model's vertices with the channels covered by the formulas; warn, or generate diagrams, for channels without a formula.

### O-02 Minimal-order selection can drop the dominant diagrams

**What happens.** For a process written without coupling-order limits, the default minimal-order choice can keep only one class of diagrams. Example: pair production of a heavy lepton in e+ e- collisions in a model with a separate mixing coupling order keeps only the t-channel diagrams through the mixing and leaves out the photon and Z s-channel; where the mixing is zero the cross section is exactly zero, with no message that diagram classes were excluded.

**Where.** Default `WEIGHTED` order selection at process generation.

**On our side.** Channels are offered with explicit coupling orders; the record of a model whose only channel is affected says so.

**Possible proposal.** When the selected order combination excludes diagram classes that exist at a higher weighted order, print which combination was chosen and which were left out.

### O-03 "No diagram" without a reason

**What happens.** For a process without tree-level diagrams the tool raises `NoDiagramException` without saying why (for example: a gauge-singlet Majorana state has no vertex with the initial-state quarks).

**On our side.** Validation criteria name processes that exist at tree level; a criterion that named a diagram-free process was replaced by a dated addendum, and the first verdict was kept.

**Possible proposal.** Name the missing link: which external particles cannot be connected with the model's vertices at the allowed orders.

## Our own toolchain

Gaps we found in our own pipeline this week and closed; listed here because the same gaps are likely in other pipelines that add many models.

- The tests a new model touches now run at the moment the model is added, not days later.
- Model records keep two tree hashes: the raw FeynRules output and the Python 3 converted model, with the list of files that differ.
- PDG codes of new particles come from one shared block registry, so that no two models of this repository reuse a code for different particles.
- A reference calculation for two charged scalars mixed by a dimensionful trilinear coupling (numerical diagonalisation checked against the closed angle formula; two-chirality widths).

Open on our side: a certified branch for neutral real 2×2 mixing and for two-angle Dirac mixing.
