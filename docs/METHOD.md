# How the records were checked

## Which model was tested

These are Particael implementations of published theories. [The index](../models/README.md) identifies each model. `recipe/inputs.json` connects its distributed input to the source and the checked archive. Both the global and per-model archive digests were checked before extracting the Python sources. Caches and binary files were excluded. All 948 Python files parsed. The checks ran on these existing Python 3 exports, one model at a time in isolated processes.

The recorded generation used FeynRules 2.3.49 and Wolfram 15.0. For 65 models the source digest matches the recorded input. For [eight earlier models](legacy_static.md) the available evidence consists of two full digests, six 16-digit prefixes, the generation settings and checks of the exported model files. Seven records have revised particle codes. Their identifier maps separate the earlier benchmarks from the current tests. The Python files before and after the corresponding raw exports agree after applying the recorded identifier substitutions and ignoring the generation date.

The distributed inputs have development comments removed, project attribution and English descriptions. The mathematical tokens were compared with the originals. Nine models need portions of a locally supplied Standard Model input. Each assembly guide specifies the required digest. All nine assemblies were checked against the intended cleaned input and companion file. No third-party source file or generated UFO is included.

### Repeating a generation

Use a licensed local environment and the model-specific recipe. Check all warnings before using an export. The historical export settings are documented to the extent recorded. This edition was not re-exported from the cleaned source. Version-dependent comments, dates and Python 3 conversions can change bytes. A checksum mismatch requires inspection. It does not by itself diagnose a physics difference. Compare the Python files from a trusted local export against the manifest from the model directory.

```sh
manifest="$PWD/recipe/UFO.sha256"
(cd "$UFO" && shasum -a 256 -c "$manifest")
```

The combined digest in `tree.json` hashes each relative Python filename encoded as UTF-8 followed immediately by the 32 raw bytes of its SHA-256 digest, in ascending filename order. The tested directories are flat. Follow the [parameter card procedure](../check/card/README.md) before use. The [generic helper comparison](legacy_static.md) explains why the standalone UFO card script is excluded.

## Structural checks

[particael-check 0.1.0](../check/README.md) tested charge conservation, conjugate tensors and gauge coupling normalisation. Read the coverage counts, numerical limits and excluded structures alongside the findings. The 73 reports contain 9,685 vertex pairs and no findings. Ghost vertices are excluded. This finite set of comparisons cannot prove hermiticity for all parameter values.

## Process checks

Each `validation/tree.json` records the actual process strings and per-check results. Every counted process requires a nonempty successful gauge comparison, Lorentz transformation test and permutation check. An external massless vector also requires the BRS test. At least one such test must pass in each model. A zero matrix element is insufficient evidence. The accepted set has 333 processes and 108 BRS comparisons. The extra zero electron channel and the initial energy choice are retained in [the T3C record](../models/uretec_t3c_m1/VALIDATION.md).

Use MadGraph5_aMC@NLO 3.5.17 in a fresh session **for each check** to avoid matrix-element reuse. The following example tests the first model in the [electroweak panel](../check/ew16/SOURCES.md). Use the absolute path of the Python model folder. Replace the check verb with `lorentz`, `permutation` or `brs` as applicable and reproduce the exact process and any explicit energy option from the record.

```text
set automatic_html_opening False
import model /absolute/path/to/doublet_ym3h_min
check gauge a a > x2d2-- x2d2++
```

Use the default model parameters. MadGraph can raise the effective check energy to cover external masses. The recorded pole screen asks for a separation of at least ten widths and one percent of each nonzero mass. These checks use MadGraph's internal comparisons at sampled phase-space points. Their printed floating-point values can differ from run to run.

## Quantitative evidence

- [Born cross sections](../check/pair/README.md) test all 73 implementations at two partonic energies. The [width comparison](../check/width/README.md) explains the original discrepancy and preserves the first verdicts.
- [Electroweak pair production](../check/ew16/README.md) adds two reactions per early model. [The scalar trilinear test](../check/slr/SLR-validation.md) uses actual earlier implementations and synthetic changes as negative controls.
- For 65 models, the historical tables reproduce 1,783 comparison entries. Some are grouped widths or ratios. The 637 point identifiers also include control and comparison labels. The source records assign 1,553 passes and 10 failures to individual rows. Another 220 have no separate row verdict. The earlier failures are retained with the history of amendments. The archived verdict is never inferred by replacing failed rows or filling in missing decisions.
- Several historical criteria were amended. The quintuplet with Y = −2 has a timing qualification in its [validation record](../models/quintuplet_dirac_ym2/validation/README.md). The archive cannot establish that every criterion predates the start of its run. This repository distinguishes earlier measurements, new evaluations and follow-up diagnostics.

The new tests use tree amplitudes. They do not repeat historical event integrations, higher-order computations or detector simulations. See each model's limitations and original sources before reusing a result.
