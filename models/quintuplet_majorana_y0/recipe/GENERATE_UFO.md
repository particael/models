# Generate VLL_Quintuplet_Majorana_Y0

The historical record identifies FeynRules 2.3.49, Wolfram 15.0, the standard SM.fr and one restriction file. It does not include checksums for those inputs. Use a private workspace and record the exact files and options for your run.

Set `smFile` to the original `Models/SM/SM.fr` from FeynRules and `modelFile` to `model/quintuplet_majorana_y0.fr`.

## Load and export

In a fresh Wolfram kernel, set `frDir` to your FeynRules installation and `ufoDir` to an unused output directory. Supply absolute paths as strings for all four variables. Evaluate the initialization lines before loading the model. The two symbols are reserved in the FeynRules context to avoid name conflicts in Wolfram 15.

Set `masslessFile` to `Massless.rst`. This was the only restriction file in the recorded run.

```wolfram
FR$Parallel = False;
FeynRules`Commutator; FeynRules`MatrixSymbol;
$FeynRulesPath = SetDirectory[frDir];
Get["FeynRules`"];
ResetDirectory[];
LoadModel[smFile, modelFile];
LoadRestriction[masslessFile];
CheckHermiticity[LQ5M];
CheckMassSpectrum[LQ5M];
```

Review the diagnostics and resolve unexpected failures before export. The following example uses the default decay setting. The historical decay option has not been independently confirmed.

```wolfram
WriteUFO[LQ5M, Output -> ufoDir, Optimization -> False];
```

## Verification

Compare SHA-256 values with [the input checksums](CHECKSUMS.md). Record the kernel and package versions, restrictions, options and messages for this run. A source match alone does not establish agreement of the generated vertices, amplitudes or rates. No output from this cleaned edition has been regenerated or certified here.

## Compare and use the result

[UFO.sha256](UFO.sha256) records the exact Python files used in the tests, including generated headers. Use the [verification guide](../../../docs/METHOD.md) for byte comparisons and the [card procedure](../../../check/card/README.md) for the default parameters. Do not use the standalone card writer embedded in a generated UFO for particle quantum numbers.
