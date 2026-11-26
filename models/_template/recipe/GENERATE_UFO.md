# Generate the UFO yourself

Requirements: your own licensed Mathematica and FeynRules {{FEYNRULES_VERSION}}.

1. {{STEP_1}}
2. Write the UFO with the FeynRules command given in {{COMMAND_REF}}.
3. Compare checksums: `shasum -a 256 -c CHECKSUMS.sha256` inside the generated folder.

If a checksum differs, the difference is recorded in `validation/` only if the cause is understood; otherwise open an issue.
