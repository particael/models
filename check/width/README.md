# Fixed-width photon-pair comparison

This diagnostic tests the propagator prescription in an existing set of tree-level measurements. Discrepancies with zero-width predictions were already known when this follow-up was designed. Retain the original results and their verdicts separately. The rule below is fixed before running this follow-up.

## Acceptance rule

Use the 71 photon channels in the pair-1 plan, each at β = 0.6 and 0.8. Exclude the two top-initiated channels. Require a finite positive observed cross section for every point. Each point must satisfy |observed / reference − 1| ≤ 10⁻⁷. No averaging across points or fitting of widths is allowed. Use a 24-node Gauss–Legendre rule for the integral over z = cos θ. The zero-width limit of the quadrature must also agree with the closed-form Born rate within 10⁻⁷. The plan digest is pinned in the script.

Run with Python 3.9 or newer and its standard library. The first argument contains plan.json and the original per-model measurement JSON files. The second contains one model directory per identifier.

```
python3 -I -B check_width.py pair ufos > comparison.json
```

The program reads metadata with Python's syntax tree parser. It never imports a model. It takes m, |Q|, spin, colour dimension d, inverse fine structure constant and collision energy from the measurement record. It checks the particle pair, charge, spin and colour against the model table and reads the corresponding external width Γ in GeV. The recorded mass is used even when it is a derived quantity. The input overrides in the plan must match the measurement. In particular, setting transition couplings to zero for excited quarks leaves the supplied width fixed.

## Reference calculation

Use the metric (+,−,−,−), real masses, e² = 4πα and two transverse linear polarisations x and y for each incident photon. In the centre-of-mass frame each photon has energy E = √s/2 and travels along ±z. The outgoing particle has momentum (pₓ,0,pz) where p = βE and pₓ = p√(1−z²). Its antiparticle recoils in the opposite direction. Denote the photon momenta by k₁ and k₂ and the outgoing four-momenta by p₁ and p₂. Set qᵢ = p₁ − kᵢ and Dᵢ = qᵢ² − m² + i m Γ.

For a scalar, the contact term and the two exchange terms give the reduced amplitude

    S_ab = −2 δ_ab − 4 pₓ² δ_ax δ_bx (1/D₁ + 1/D₂).

For a Dirac fermion form the two exchange chains in a Dirac basis, with slash(v) = γ⁰v⁰ − γⁱvⁱ.

    A_ab = γᵃ (slash(q₁) + m) γᵇ / D₁ + γᵇ (slash(q₂) + m) γᵃ / D₂
    T_ab = Tr[(slash(p₁) + m) A_ab (slash(p₂) − m) γ⁰ A_ab† γ⁰]

Multiply the sum over a,b of |S_ab|² or T_ab by d e⁴ Q⁴ / 4. Integrate with the flux and phase space factor β/(32πs), then convert using 389379365.6 pb per GeV⁻². Distinct final states require no symmetry factor.

In the zero-width limit define C = π d α² Q⁴/s and L = atanh β. The integrated Born rates before unit conversion are 2C[β(2−β²) − (1−β⁴)L] for scalars and 4C[(3−β⁴)L − β(2−β²)] for fermions. The implementation checks this limit independently of the measured rate.

## Interpretation

A constant imaginary term in a spacelike propagator is a computational convention. It can spoil Ward identities. The comparison is specific to the physical transverse basis stated above. It cannot validate gauge invariance, establish a physical finite-width correction or justify an unstable external particle approximation. A pass shows consistency with this prescription at the two energies only.

Exit status 0 indicates agreement at all 142 points, 1 a numerical discrepancy and 2 incomplete or invalid evidence. The report contains no input paths.

## Recorded comparison

[All 142 comparisons](comparison.json) met the bound. Use the original `pair-1` data. To stage the local inputs for the command above, run the following from this directory creating a new directory named `pair`. Set `ufos` to a directory containing trusted local UFOs under their model identifiers. The initial plan and measurements stay unchanged.

```sh
mkdir pair
cp ../pair/initial/plan.json pair/
for record in ../../models/*/validation/pair-initial.json
do
    model=$(basename "$(dirname "$(dirname "$record")")")
    cp "$record" "pair/$model.json"
done
python3 -I -B check_width.py pair "$ufos" > local-comparison.json
```
