# Generate VLL_Triplet_Ym1_TauMix

The recorded generation used FeynRules 2.3.49 and Wolfram 15.0. Use your own licensed installation. Work in a new private directory and keep the generated files there.

This recipe uses the revised PDG codes. Translate particle selections and mass and decay entries in older cards with the [migration record](pdg-migration.json). The numerical results from the earlier inputs have not been rerun with the revised codes.

## Assemble the two inputs

The model supplies its own lepton sector. The local preparation removes the standard lepton classes, their Yukawa parameters and the corresponding kinetic and Yukawa terms.

From the directory containing `model/` and `recipe/`, run the command below with Python 3.11 or newer. Set `SM_FILE` to your original FeynRules 2.3.49 `Models/SM/SM.fr` and `PRIVATE_INPUTS` to a new directory outside the repository.

```sh
python3 -I -B recipe/assemble_source.py "$SM_FILE" "$PRIVATE_INPUTS"
```

The helper verifies SHA-256 before assembly and checks both outputs before writing. It uses character offsets into the supplied UTF-8 source. Keep the original line endings. Set `smFile` to the resulting `SM-local.fr` and `modelFile` to the resulting `triplet_ym1_tau.fr`. These files contain external material. Keep them local.

## Load and export

In a fresh Wolfram kernel, set `frDir` to your FeynRules installation and `ufoDir` to an unused output directory. Supply absolute paths as strings for all four variables. Evaluate the initialization lines before loading the model. The two symbols are reserved in the FeynRules context to avoid name conflicts in Wolfram 15.

The recorded run loaded no restriction files.

```wolfram
FR$Parallel = False;
FeynRules`Commutator; FeynRules`MatrixSymbol;
$FeynRulesPath = SetDirectory[frDir];
Get["FeynRules`"];
ResetDirectory[];
LoadModel[smFile, modelFile];
CheckHermiticity[LTripletTau];
CheckMassSpectrum[LTripletTau];
```

Review the diagnostics and resolve unexpected failures before export. The following example uses the default decay setting. The historical decay option has not been independently confirmed.

```wolfram
WriteUFO[LTripletTau, Output -> ufoDir, Optimization -> False];
```

## Verification

Compare SHA-256 values with [the input checksums](CHECKSUMS.md). Record the kernel and package versions, restrictions, options and messages for this run. A source match alone does not establish agreement of the generated vertices, amplitudes or rates. No output from this cleaned edition has been regenerated or certified here.

## Compare and use the result

[UFO.sha256](UFO.sha256) records the exact Python files used in the tests, including generated headers. Use the [verification guide](../../../docs/METHOD.md) for byte comparisons and the [card procedure](../../../check/card/README.md) for the default parameters. Do not use the standalone card writer embedded in a generated UFO for particle quantum numbers.
