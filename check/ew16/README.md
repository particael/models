# EW16 · Electroweak pair production at fixed energy

All 48 comparisons passed. These [16 measurements](measurements.json) cover two partonic reactions per model. Compare the [predictions](predictions.json) with the [relative deviations](result.json).

The [plan](plan.json) fixes channels, model inputs, angles and tolerances. The [source notes](SOURCES.md) map the calculation to published equations. To reproduce a single row pair with Python 3.11 or newer and a trusted local UFO, run the command below in this directory. Use a new output path and concatenate the eight JSON lists before running the comparator.

```sh
python3 -B measure.py --mg5 "$MG5" --ufo "$UFO" --model doublet_ym3h_min --plan plan.json --output /tmp/doublet-measurement.json
```

## Calculation

Use natural units and the convention Q = T₃ + Y. Set the partonic centre-of-mass energy to 1000 GeV and the common heavy mass M to 400 GeV. The incident quarks are massless. Use diagonal CKM, fixed real electroweak couplings, fixed propagator widths and tree-level amplitudes. Sum over outgoing spins and colours and average over the incoming spins and colours exactly once. Keep each specified final pair distinct. Do not sum over flavours, charge conjugates or other components.

Use α = 1/127.9, G_F = 1.16637 × 10⁻⁵ GeV⁻², M_Z = 91.1876 GeV, Γ_Z = 2.4952 GeV and Γ_W = 2.085 GeV. Define s as the squared partonic energy, b = √(1 − 4M²/s), x = sin²θ_W and P_V = s/(s − M_V² + i M_V Γ_V). Take the smaller root of x(1 − x) = πα/(√2 G_F M_Z²) and M_W = M_Z√(1 − x). Use no PDFs, cuts, shower, decays, running couplings or complex-mass scheme.

For the neutral current, the photon and Z amplitudes interfere. Use the particle in the first final-state slot to read T₃ and Q. For each incoming up-quark chirality set a_L = 1/2 and a_R = 0.

    A_h = (2/3)Q + P_Z [a_h − (2/3)x] [T₃ − Qx] / [x(1 − x)]

For the positive charged current, let J = (dimension − 1)/2 and t be the lower member's T₃ before conjugation. The outgoing pair consists of the higher member and the antiparticle of the lower member.

    A_L = P_W V_ud √[(J − t)(J + t + 1)] / (2x)
    A_R = 0

These forms follow from the vector-current specialisation of [Eqs. C.29–C.32](https://arxiv.org/abs/2112.11742v2) and [Eq. A.2](https://arxiv.org/abs/2406.17850v2). Combining the initial colour average of 1/3 and the mean over chiral couplings gives the following expressions. The conversion to pb uses 389379365.6 pb per GeV⁻².

    F = (4πα)² (|A_L|² + |A_R|²) / 6
    z = cos θ
    mean |M_amp(z)|² = F [2 − b²(1 − z²)]
    dσ/dz = b mean |M_amp(z)|² / (32πs)
    σ = b F 4(1 − b²/3) / (32πs)

## Independent measurement

1. Use a locally generated model from the indicated field content. Record the input digest, generator version, restrictions, external card and evaluated masses and couplings. Apply the ordered block entries in each model's `point` array starting at index 1. Check the physical masses after substitution. A changed block with stale derived masses invalidates a run.
2. Generate exactly the processes in the plan at tree level. Respect the order restrictions on excited leptons. The two-body production amplitudes use stable external states. No excited-lepton widths enter these amplitudes. Default widths at other masses must never be used for decay predictions here.
3. For each z in the plan evaluate the independent squared matrix element in GeV with four-vectors (E, px, py, pz). Use p₁ = (500, 0, 0, 500), p₂ = (500, 0, 0, −500), p₃ = (500, 300√(1 − z²), 0, 300z) and p₄ = (500, −p₃ spatial). The two Gauss–Legendre nodes ±1/√3 have unit weights. Sum the two differential cross sections for the total. This quadrature is exact for the predicted quadratic. Both nodes have the same absolute cosine, so the test cannot independently determine the curvature.
4. Supply a JSON list with one object per channel. Each object requires the model `id`, `channel` (`nc` or `cc`), exact `process` string, `msq` array in node order and integrated `sigma_pb`. Keep the original numerical precision. Preserve the independent measurement record alongside the verdict. The comparator checks numerical agreement only. It cannot authenticate calculation provenance or inspect the input card.
5. Use Python 3.9 or later with its standard library.

```
python3 -I -B check_ew16.py --reference
python3 -I -B check_ew16.py measurements.json
```

Each of the two squared amplitudes and the total must have absolute relative error at most 10⁻⁶ against its positive prediction. This fixed allowance covers numerical rounding in a deterministic calculation. No statistical tolerance or adjustment to past measurements is used. The panel passes only when all 48 comparisons pass. Exit codes are 0 for success, 1 for a failed numerical comparison and 2 for invalid input. Keep failures and incomplete attempts in the validation record.

EW16 tests selected interactions at one energy. It does not test hadronic rates, detector effects, decays, loop effects, every vertex, mass splittings or full model equivalence. No prior hadron-level run contributes to the targets.
