# particael-check

This Python tool tests conjugate vertex tensors, electric charge and gauge coupling normalisation. It imports model modules and evaluates their expressions. **Use only trusted UFO files** in an isolated environment. A clean report covers the checks described here.

From this directory, run the following command with Python 3.11 or newer.

```sh
python3 -B -m particael_check /path/to/trusted_UFO --strict --json
```

For the bundled calibration tests use `python3 -B -m pytest -p no:cacheprovider tests` with pytest available. To check the repository records without loading any UFO, run `python3 -B verify_records.py`.

See the [method](../docs/METHOD.md), [two-energy comparison](pair/README.md), [electroweak cross-check](ew16/README.md) and [scalar trilinear check](slr/SLR-validation.md).

Exit code 0 means no findings, 1 indicates findings and 2 means loading or checking failed. The strict option also flags notes and unsupported vertices.

The tool executes Python from the supplied UFO. It does not run MadGraph or any other generator, and it does not need Mathematica or
FeynRules.

## What it checks

1. **Conjugate-vertex consistency.** A hermitian Lagrangian contains every interaction together with its conjugate.
   For every vertex V the tool finds the conjugate vertex W (the same particles replaced by their antiparticles, in any
   order) and compares the two full vertex tensors, coupling times colour times Lorentz structure, with every colour,
   Lorentz and spinor index evaluated numerically:

       T_W(p) = - Gamma0 (x) conj( T_V(-p) )

   (Gamma0 applies gamma^0 to each spinor index; p are conserved off-shell momenta, three random sets.) A
   self-conjugate vertex must satisfy the same relation with itself. Conjugates written with the fermions in the
   opposite order are compared through the charge-conjugation matrix. This covers coupling phases, chiral structure
   (P_L and P_R in both directions, including sigma^munu dipoles), flavour matrices (including complex mixing
   matrices), momentum-dependent structures and missing conjugate vertices.

   The comparison is made at the model's default parameter point and at two generic points where every input is moved
   (inputs that are zero by default are switched on), so a missing complex conjugation cannot hide behind a default
   phase of zero. The deviation is `max|T_W - rhs| / max(|T_W|, |T_V|)`: 0 is consistent, 2 is fully anti-hermitian.
   A pair is reported when the deviation is at least 1e-9.

2. **Charge conservation.** The electric charges of the legs of each vertex sum to zero; antiparticles carry the
   opposite charge; self-conjugate particles are neutral.

3. **Gauge-coupling normalisation (kinetic terms).** At the default point, every charged fermion has a diagonal photon
   coupling `i e Q gamma^mu` for both chiralities and no vector photon coupling to a different fermion; every charged
   scalar couples as `i e Q (p_S - p_Sbar)`; every colour-triplet fermion couples to the gluon as `i g_s T^a gamma^mu`.
   `e` and `g_s` are read from the parameters `ee` (or `el`) and `G` when present, otherwise taken as the median over
   the particles. Only the gamma^mu part is projected out, so magnetic terms do not disturb the check. Tolerance 1e-6.

## How to read a finding

Example (a small test model in which a down-type flavour matrix is built as `V.Xi.V` instead of `V^dagger.Xi.V`):

```
[F1] flavour-matrix (inconsistency)
  vertices: V_31 ['s~', 'b', 'Zp']  <->  V_33 ['b~', 's', 'Zp']
  deviation by point: N0 2, N1 2, N2 2
  couplings (values at N0):
    V_31 Gamma(3,2,-1)*ProjM(-1,1): GC_zp32 = -(complex(0,1)*gzp*I1a3x2)  [0+0.0029982j]
    partner V_33 Gamma(3,2,-1)*ProjM(-1,1): GC_zp23 = -(complex(0,1)*gzp*I1a2x3)  [-0-0.0029982j]
  why: The couplings use elements of a flavour matrix in a way that is consistent only if that matrix were
       hermitian (X_ji used where conj(X_ij) is needed), or an element lacks its complex conjugation.
  transposed instead of conjugated: I1a: I1a3x2 with I1a2x3
  matrix I1a is not hermitian: max|X_ij - conj(X_ji)|/max|X| = 0.06 (I1a2x3 vs I1a3x2)
  I1a is built as VdL . Xi . VdL; a hermitian construction is VdL^dagger . Xi . VdL
```

Each item names the two vertices, the coupling expressions on both sides with their values, the deviation at each
parameter point (N0 default, N1 and N2 generic, N1k and N2k generic points that respect input relations the model
assumes, see below), a class and the reason. `--json` gives the same information in full, plus every checked pair.

| class | kind | meaning |
|---|---|---|
| `missing-conjugate-vertex` | inconsistency | non-zero vertex without a conjugate partner |
| `coupling-phase` | inconsistency | consistent after multiplying the couplings by i (on all terms, or on some terms only) |
| `chirality` | inconsistency | consistent after exchanging P_L and P_R on one side, or one chirality missing |
| `flavour-matrix` | inconsistency | X_ji used where conj(X_ij) is needed for a non-hermitian X, or a complex element not conjugated; when the matrix is a product of other matrices its construction is shown |
| `non-hermitian-structure` | inconsistency | inconsistent with no simple repair; the JSON has a per-term table |
| `default-inputs` | inconsistency | at the default point, parameters declared real come out complex and feed the couplings |
| `phase-dependent` | inconsistency | consistent at the default point, inconsistent once a genuine input (a phase, a parameter zero by default) is switched on; the causing inputs are named |
| `charge-not-conserved`, `antiparticle-charge`, `charged-self-conjugate` | inconsistency | charge assignments |
| `gauge-coupling-normalisation` | inconsistency | photon or gluon coupling not as above |
| `uncalibrated-structure` | undetermined | involves structures the tool is not calibrated on (see limits) |
| `complex-input` | convention (note) | the deviation disappears when explicit imaginary-part inputs (names such as `...Im`, `Im...`, or blocks `IM...`) are zero; usually an intended complex form factor |
| `input-relation` | convention (note) | only at generic points that violate a relation the model assumes: a quantity it treats as real (held at zero in N1k, N2k), or an input matrix it assumes symmetric or hermitian |
| `one-sided-derivative` | convention (note) | a derivative acts on one leg of a particle-antiparticle pair; consistent once it acts symmetrically. The operator is written without its hermitian conjugate, which may be faithful to the source |

Findings (inconsistency, undetermined) set exit code 1. Notes (convention) are reported but do not change the exit
code unless `--strict` is given. Vertices that cannot be evaluated are listed as skipped, never as findings.

## What it does not check

- It does not prove a model correct. A model can pass every check and still differ from its source paper (a wrong
  sign of a whole term, a wrong normalisation, a missing operator). The checks are necessary conditions.
- It does not run an event generator, compute amplitudes, widths or cross sections, and does not tell you whether a
  given process is affected by a finding.
- It does not read `decays.py`, `propagators.py`, `form_factors.py` or NLO counterterm vertices (`CT_vertices`).
- Ghost (Faddeev-Popov) vertices are skipped.
- Lorentz objects `C` and `PSlash`, sextet colour objects (`T6`, `K6`, `K6Bar`) and tensors above four million
  elements are skipped and listed.
- Reversed-order conjugates are handled for two-fermion vertices only; four-fermion vertices whose conjugate needs
  two charge conjugations (for example baryon-number-violating operators) are skipped.

## Known limits and false-alarm behaviour

- **Rounding.** Models with large cancellations (heavy scales, mixing matrices) produce deviations at the 1e-8 to 1
  level in vertices that should vanish. A point is ignored for a pair when the difference lies within the forward
  rounding bound of the coupling expressions (`|diff| <= 1e-12 (B_V + B_W)`, with `B` the absolute-value evaluation
  of the expressions) or when the vertex is a numerical zero there. Such pairs are counted in the summary
  ("deviate only within floating-point rounding") and not reported.
- **Generic points can leave the model's domain.** Moving every input independently can break relations the model
  assumes (a unitary or symmetric input matrix, a quantity that is real by construction). The tool then labels the
  deviation `input-relation`, either through the constrained points N1k and N2k (an `IM...`-block input whose
  complex parameter is used in one form only in self-conjugate vertices is held at zero; a family `X<i>x<j> = R + i I`
  never conjugated is projected on a hermitian matrix) or through a single-parameter scan: the inputs that produce the
  deviation alone are named, and if they are imaginary parts of quantities used in one form only, or entries of an
  input matrix whose symmetrisation removes the deviation, the label is `input-relation`. A genuine missing
  conjugation of a parameter that is used only in self-conjugate vertices could be missed by the first rule; the
  label is a heuristic and the parameters it relied on are listed in the JSON.
- **Phase versus chirality.** For scalar and pseudoscalar couplings a wrong phase on the gamma5 term and a swap of P_L
  and P_R are the same tensor. The tool reports `coupling-phase` when one term alone is fully anti-hermitian and
  multiplying it by i repairs the vertex, `chirality` otherwise. Read the per-term table before concluding.
- **On-shell equivalent forms.** The comparison is made off shell. Structures that differ by the equations of motion
  (for example momentum-dependent couplings of Majorana fermions) can be reported although amplitudes agree; such
  pairs are labelled `uncalibrated-structure`. Spin-3/2 and spin-2 legs and four-vector epsilon structures are
  labelled the same way.
- **Intent.** `complex-input` and `one-sided-derivative` describe what the file does; whether it matches the source
  can only be decided by reading the source.
- **Generic points are two fixed random draws.** A deviation confined to a narrow region of parameter space can be
  missed.
- **Loading executes the model.** UFO models are Python modules; the tool imports a temporary copy of the folder (the
  original is never modified) and applies only the two Python 2 to 3 fixes MadGraph applies itself. Run it only on
  models you would import into MadGraph.
- **Speed.** Pure Python: a model with a few hundred vertices takes seconds; models with thousands of multi-leg
  vertices can take many minutes.

## Tests

```
pip install pytest
python -m pytest tests
```

The tests build small synthetic UFO models (`tests/ufo_builder.py`) and check that each defect class above is caught
and correctly labelled, that the false-alarm classes (rounding residues, quantities treated as real, input matrices
assumed symmetric, one-sided derivatives, explicit imaginary inputs) stay silent or are labelled as conventions, that
a clean model with a complex mixing matrix, a four-fermion contact term and a reversed-order conjugate pair passes,
and that the command-line exit codes are as documented. No third-party model files are needed.

## Licence

MIT, see `LICENSE`.
