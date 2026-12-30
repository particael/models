# Particael models

[Browse 73 model records](models/README.md) · [Read the validation method](docs/METHOD.md) · [Get the index as JSON](models/index.json)

Particael implements published particle-physics models in FeynRules. Each record includes our source input, field assignments, references, parameter points, generation instructions and numerical tests. The records work independently of the Particael application.

## Start with a model

- [Vector-like lepton doublet](models/doublet_ym3h_min/MODEL.md) includes a direct model input and charged and neutral current checks.
- [Vector-like quarks](models/vlq_tb/MODEL.md) illustrate how to assemble a modified Standard Model sector using a licensed local source.
- [Mixed scalars](models/uretec_czz18_slr2/MODEL.md) include a regression test that distinguishes a previously incorrect coupling order.

Follow the selected model's `recipe/GENERATE_UFO.md` and the [parameter card guide](check/card/README.md). The inputs were prepared with FeynRules 2.3.49 and Wolfram 15.0. The checked Python 3 exports were run with MadGraph5_aMC@NLO 3.5.17. The repository contains no generated UFO or external Standard Model code. See [which files were tested](docs/METHOD.md) before comparing a fresh export.

## What passed

| Check | Coverage | Evidence |
|---|---:|---|
| Default card round trip | 73 models, 280 new particle identifiers | [Card procedure](check/card/README.md) |
| Structural consistency | 9,685 vertex pairs | [Checking tool](check/README.md) |
| MadGraph tree checks | 1,107 checks on 333 processes | [Process method](docs/METHOD.md) |
| Independent Born rates | 146 comparisons on 73 channels | [Two-energy test](check/pair/README.md) |
| Additional electroweak currents | 48 comparisons on 16 channels | [Electroweak test](check/ew16/README.md) |
| Scalar trilinear order | 18 pairs in four models | [Positive and negative controls](check/slr/SLR-validation.md) |

Earlier attempts remain visible. The first rate comparison mixed finite-width amplitudes with zero-width predictions. It missed the bound for 27 models. The [follow-up](check/width/README.md) reproduces all 142 photon-channel measurements with their actual widths. The matched Born checks use the original numerical threshold. The [legacy card comparison](docs/legacy_static.md) records a separate problem with the standalone writer bundled in some exports.

These are tree-level checks at stated parameter points. Select a record to see its limitations, previous decisions and any changes in particle identifiers. Historical measurements are separate from the current tests.

## Check the records locally

With Python 3.12, run the following from the repository root. This checks file integrity and record consistency without importing any generated model.

```sh
python3 -B check/verify_records.py
```

To run structural checks on a **trusted** local UFO, use an isolated environment. The tool executes Python code from the supplied folder.

```sh
cd check
python3 -B -m particael_check "$UFO" --strict
```

## Attribution and reuse

Cite the original papers listed in each model record first, then identify the [Particael contribution](CITATION.cff) by commit. Our code, inputs and documentation are under the [MIT licence](LICENSE). External software and model sources retain their own terms. See [contributing](CONTRIBUTING.md) for corrections and [the changelog](CHANGELOG.md) for the scope of this snapshot.
