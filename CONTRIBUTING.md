# Contributing

Thank you for looking. This repository exists so that a model and the evidence for it travel together. Contributions that keep that property are welcome.

## Reporting a problem with a model

Open an issue with: the model folder, the MadGraph version, the command that failed, and the full message. If the problem is a physics inconsistency, include the two coupling expressions or the number that disagrees. Remove personal paths and credentials from any logs.

## Proposing a change to a model

1. Open an issue first, unless the change is an obvious one-line fix.
2. Criteria are written before results. A change that alters results must add or amend criteria in `validation/` before the new numbers.
3. Criteria that are not met stay in the record, with the cause if known. Do not delete them.
4. Say what you did not compare. An empty "not compared" section is not accepted.
5. Regenerate the checksums in `recipe/` only if the model input changed, and state why in `CHANGELOG.md`.

## Proposing the checking tool changes

Include a calibration example: a small model with a known defect that the change catches, or a correct model it must not flag.

## Style

Plain text, no promotional wording in model records. Numbers in English format (decimal point). Every number in a record points to its source: a printed formula, a table, or a run record.

## Scope

Only models written by Particael are accepted as models. Defects in other authors' published models are recorded in `findings/` and reported to those authors by their own channel.

## Licence

By contributing you agree your contribution is released under the licence in `LICENSE`.
