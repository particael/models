# Particael models

Particle-physics models that carry their evidence with them.

Model files for MadGraph are usually published without a record of how they were checked. The model list MadGraph maintains checks that a file unpacks and has the right shape; it does not check the physics. Here, every model comes with a validation record: the acceptance criteria written before the run, the parameter points used, the numbers measured against printed formulas, the verdict, and a plain list of what was not compared. Criteria that were not met stay in the record.

This repository also holds the small checking tool that applies the same independent checks (conjugate-vertex consistency, chiral structure, charge conservation, kinetic terms) to any UFO model, yours included.

## Check a model in one command

```
particael-check path/to/your_model_UFO
```

> Placeholder. To be confirmed when the tool is packaged: name, install line and output format are not final.

The tool needs only a standard Python installation. It reads the UFO folder; it does not run MadGraph.

## What a model folder contains

Each folder under `models/` is one model:

| File or folder | Content |
|---|---|
| `MODEL.md` | Source paper and equation, fields and representations, our choices (labelled as ours), limits, version, how to cite |
| `model/` | The model input (field list, FeynRules model file) |
| `parameter_points/` | Parameter points used in validation and for a first run |
| `validation/` | Criteria (written before the run), measured results, verdict, what was not compared |
| `recipe/` | Steps to generate the UFO yourself, and the expected checksums of the generated files |
| `CITATION.cff` | Citation for this model record (cite the source paper first) |

Models in this repository: {{MODEL_COUNT}}. Index: [`models/README.md`](models/README.md).

## What is not included, and why

- **Generated UFO files.** The UFO files for these models were produced with the free Wolfram Engine, whose licence terms do not clearly allow us to redistribute that output in an open project. We publish what we wrote ourselves instead: the model input, parameter points, validation records and verdicts. You generate the UFO with your own licensed Mathematica and FeynRules, following `recipe/`; the expected checksums let you confirm that you obtained the same files we validated.
- **Models taken from the literature.** This repository holds only models written by Particael. Models from papers by other authors are theirs to publish. Where our checks found an inconsistency in a published model, the record is kept in `findings/` in a form its authors can verify.
- **Anything from the application itself.** Only the contributions listed above are open.

## Compatibility

Each model states the MadGraph versions it was run with in `MODEL.md`: {{MG5_VERSIONS}}. All Python in this repository targets Python 3.

## Contributing and reporting problems

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Questions and problem reports are answered within {{RESPONSE_TARGET}}.

## Citing

Cite the source paper of the model first, then the model record. A [`CITATION.cff`](CITATION.cff) for the repository is included; each release has its own DOI ({{DOI_POLICY}}).

## Licence

MIT, see [`LICENSE`](LICENSE). The standard library files that FeynRules writes into every UFO keep their original notices.

## About

Maintained by Particael (https://particael.com), which develops a desktop application for particle-physics event generation. The models here are plain MadGraph models and work without it.
