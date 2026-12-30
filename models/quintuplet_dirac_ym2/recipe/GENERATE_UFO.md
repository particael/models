# Generate Particael_VLL_Quintuplet_Dirac_Ym2

The recorded generation used FeynRules 2.3.49 and Wolfram 15.0. Use your own licensed installation. Work in a new private directory and keep the generated files there.

Set `smFile` to the original `Models/SM/SM.fr` from FeynRules and `modelFile` to `model/quintuplet_dirac_ym2.fr`.

## Load and export

In a fresh Wolfram kernel, set `frDir` to your FeynRules installation and `ufoDir` to an unused output directory. Supply absolute paths as strings for all four variables. Evaluate the initialization lines before loading the model. The two symbols are reserved in the FeynRules context to avoid name conflicts in Wolfram 15.

Set `masslessFile` and `ckmFile` to the matching FeynRules `Massless.rst` and `DiagonalCKM.rst` files. Apply them in the recorded order after loading both inputs.

```wolfram
FR$Parallel = False;
FeynRules`Commutator; FeynRules`MatrixSymbol;
$FeynRulesPath = SetDirectory[frDir];
Get["FeynRules`"];
ResetDirectory[];
LoadModel[smFile, modelFile];
LoadRestriction[masslessFile, ckmFile];
CheckHermiticity[LQ5C];
CheckMassSpectrum[LQ5C];
```

Review the diagnostics and resolve unexpected failures before export. The following example uses the default decay setting. The historical decay option has not been independently confirmed.

```wolfram
WriteUFO[LQ5C, Output -> ufoDir, Optimization -> False];
```

## Verification

Compare SHA-256 values with [the input checksums](CHECKSUMS.md). Record the kernel and package versions, restrictions, options and messages for this run. A source match alone does not establish agreement of the generated vertices, amplitudes or rates. No output from this cleaned edition has been regenerated or certified here.

## Compare and use the result

[UFO.sha256](UFO.sha256) records the exact Python files used in the tests, including generated headers. Use the [verification guide](../../../docs/METHOD.md) for byte comparisons and the [card procedure](../../../check/card/README.md) for the default parameters. Do not use the standalone card writer embedded in a generated UFO for particle quantum numbers.
