# Pair-production cross sections at two energies

The [plan](plan.json) selects one reaction per model. All 146 integrated cross sections pass at a relative tolerance of 10⁻⁷. Each model directory contains its full [example record](../../models/doublet_ym3h_min/validation/pair.json), including the selected external particles, mass, charge, colour, input parameters, number of diagrams and measurements. Values are partonic, with no cuts, parton densities, showers or detector response.

## Reproduce a channel

Use Python 3.12 with MadGraph5_aMC@NLO 3.5.17 and a trusted local UFO. The script imports the Python files, so run it in a disposable environment. From this directory supply absolute paths and a new output filename.

```sh
python3 -B measure.py doublet_ym3h_min --mg5 "$MG5" --ufo "$UFO" --output "$NEW_RESULT"
```

A run evaluates the helicity amplitudes directly with the Python matrix-element evaluator. The independent reference in [reference.py](reference.py) imports only the Python maths library. It uses the measured external mass and the model's declared charge, spin, colour and couplings. The test checks whether the model implements those inputs consistently. Determining whether the field assignments themselves follow from a theory requires a separate comparison.

## Two real photons

For 71 channels take the final-state speed β = 0.6 and 0.8. Set √s = 2m/√(1−β²). With d the final colour dimension, Q the charge in positron units, C = πdα²Q⁴/s and L = atanh β, the unpolarised Born rates are

- complex scalar, 2C [β(2−β²) − (1−β⁴)L]
- Dirac fermion, 4C [(3−β⁴)L − β(2−β²)].

These are the real-photon limits of [Pascalutsa, Pauk and Vanderhaeghen, Appendix B, Eqs. B9 and B25](https://arxiv.org/abs/1204.0740), with the two linear polarisation cross sections averaged. Charge and colour factors are explicit. The excited-quark transition weights are set to zero. The excited-lepton process excludes transition and contact orders. The comparison isolates minimal electromagnetic pair production.

The [initial run](initial/plan.json) kept the UFO widths in the numerical calculation while using a zero-width formula. At least one energy missed the bound in 27 models. Every `validation/pair-initial.json` preserves the initial result. The [finite-width diagnostic](../width/README.md) separately reproduced all 142 photon measurements using their actual widths. For the matched Born test, the only change in the physics prescription is to set every external DECAY input to zero in the photon channels. The tolerance, integration rule, masses, energies and channels stayed fixed.

## Two Higgs portals

For the two neutral models the initial state is a top pair at 500 and 1000 GeV. Use the Higgs width in both calculations. With y the Yukawa mass input and D = (s−mₕ²)² + mₕ²Γₕ², the spin and colour average of the top scalar current gives (s−4mₜ²)/6. The complex-scalar channel multiplies this by (y λHS)²/D. In the vector channel the corresponding factor is (y λV/2)²/D. Contracting the massive vector polarisation sums gives 2 + [s/(2m²)−1]², followed by a factor of 1/2 for identical vectors. These expressions follow from the portal terms specified in the [scalar](../../models/scalar_singlet_z3/MODEL.md) and [vector](../../models/higgs_portal_vector/MODEL.md) inputs.

## Integration

Both channels use the average over initial spins and colours. For the numerical result, integrate the squared amplitude over cos θ by 24-point Gauss–Legendre quadrature, multiply by |p_out| / (32πs |p_in|), then convert GeV⁻² to pb using 389379365.6. The numerical and analytical results must both be positive and finite. The maximum absolute relative error is checked per point. No fit or Monte Carlo noise allowance enters these comparisons.
