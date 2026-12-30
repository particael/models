# Particael default parameter cards

Use a local MG5_aMC 3.5.17 installation with Python 3.11 or newer, including
`six`. Run each trusted, reviewed Python 3 UFO in a fresh process. MG5 imports
Python code and evaluates model expressions. The temporary directory isolates
generated files but offers no protection against malicious code.

From the repository root provide the absolute paths of a trusted MG5 installation and an exported model directory. Use the model identifier as the directory name. The two output paths must be new.

```sh
mkdir cards-one &&
python3 -I -B check/card/check_card.py --mg5 "$MG5" --ufo "$UFOS/vlq_tb" \
  --output cards-one/vlq_tb.dat --report cards-one/vlq_tb.json
```

The 73 recorded runs checked 280 positive PDG identifiers, with no identifier shared across models. Each model has a `validation/card.json` report. Each report includes the digest of a locally produced card. The cards themselves are generated locally.

The tool stages only top-level Python sources, skipping hidden files and the
UFO's own `write_param_card.py`. UFO spin already denotes the multiplicity
2S+1. Reapplying that formula would corrupt QNUMBERS entry 2. The tool uses
`models.write_param_card.ParamCardWriter` from MG5 with unrestricted UFO
defaults. It disables MG5's database fallback and uses no existing card or
model cache from the source directory.

## Acceptance criteria

* The imported model and the UFO agree on the nonempty set of new physical
  PDG identities. Exclude absolute codes 1–6, 11–16 and 21–25, ghosts,
  Goldstone modes and nonpropagating fields. Use one positive code per pair.
  Check the conjugate's signed code, names, mass and width symbols, spin,
  opposite charge and conjugate colour representation.
* Every such code has exactly four QNUMBERS entries, in the order
  `[3Q, 2S+1, colour, distinct antiparticle flag]` in the report. The last
  entry is zero for self-conjugate particles. Compare the serialized fields
  to the UFO and reject duplicate keys, unknown QNUMBERS codes and nonfinite
  values in the checked blocks.
* Every new state has a MASS and a DECAY entry, including explicit zeros.
  A separate ModelReader evaluates the defaults on a deep copy before writing.
  The reference uses integer PDG arguments for both mass and width. Require
  numerical equality after MG5's decimal formatting (`%g` for triple charge,
  `%e` for masses and widths). MG5 must reload the card without rewriting it.

A successful run returns zero, writes the card and records `passed: true`,
source and card SHA-256 digests, reference values and per-field checks in JSON.
A validation failure returns one and reports the stage and error without local
paths. Invalid arguments or inaccessible output locations may prevent reporting.
Both destinations must be distinct fresh paths outside the inputs. Use the card
only after a successful exit. The checks concern serialization at the supplied
default point. They do not establish phenomenological validity, calculate
physical decay rates or validate a different parameter point.
