# Static comparison of eight early models

The model-specific Python files agree with the historical tree digests in all eight cases. Four candidate trees match those digests directly. The other four differ in two shared support files. No code was imported and no physical calculation was repeated.

| Model | Input SHA-256 digits on record | Python files identical to measured tree | Measured tree evidence | Candidate changes |
|---|---:|---:|---|---|
| quadruplet_ym1h | 16 | 11/13 | direct | both helpers |
| quadruplet_ym3h | 16 | 11/13 | direct | both helpers |
| quintuplet_dirac_y0 | 16 | 13/13 | direct | none |
| quintuplet_dirac_ym1 | 16 | 13/13 | direct | none |
| quintuplet_majorana_y0 | 16 | 13/13 | direct | none |
| lstar_emu | 16 | 12/12 | direct | none |
| doublet_ym3h_min | 64 | 11/13 | direct | both helpers |
| triplet_ym1_min | 64 | 11/13 | reconstructed helper pair | both helpers |

## How the evidence was linked

Each generation summary names the matching family input and output UFO directory. The first six entries have only the first 16 hexadecimal digits of the input digest on record. These match the current inputs, but a prefix alone cannot establish historical byte identity. Both remaining input digests match in full. The [machine-readable record](legacy_static.json) identifies the source documents by SHA-256 and gives their line numbers. The Lagrangian names and generation timestamps come from the summaries.

The comparison uses sorted relative filenames followed by binary SHA-256 digests of their contents, excluding caches and Finder metadata. All compared directories are flat. Every file outside the two listed helpers was checked byte for byte. Static agreement does not establish runtime equivalence.

## Shared files

- In object_library.py the candidate uses Python 3 exception syntax at lines 268 and 270.
- In write_param_card.py the candidate evaluates dependent parameters in a separate namespace, catches exceptions during assignment and uses that namespace for later evaluation. This changes error handling. Agreement of generated parameter cards requires a separate runtime check.

## Triplet exception

Both historical triplet checks name the same digest. The surviving generation folder matches the candidate today. Using the historical helper pair from doublet_ym3h_min in the same production group, with all eleven remaining triplet files unchanged, reproduces the entire recorded digest in memory. The two individual checks both report false for all_pass. The combined historical interpretation is separate from either single run. This comparison does not replace those results with a pass.

## Runtime comparison of the four changed helpers

The four [default external-input cards](helper-comparison.json) agree block by block. The historical generic writer stopped on an unresolved name in the dependent-parameter branch. The later standalone helper wrote a spin multiplicity of 5 where the fermions require 2. It reapplied the multiplicity formula to a field that already contains the multiplicity. These generic cards are unsuitable for use.

For all models, use the [MadGraph card procedure](../check/card/README.md). That procedure checks the default parameters independently. None of the faulty standalone generic cards entered the matrix-element calculations.
