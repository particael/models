# Sensitivity to the scalar trilinear order

**All four candidates passed the [A1 criterion](SLR-criterion.md). All four earlier implementations failed.** The earlier inclusive rate test accepted both versions. Its result alone cannot validate the order assignment.

| Model | Charged Higgs–scalar vertices with explicit Atri | Conjugate pairs | Retained in candidate | Retained in previous version | Retained after synthetic change |
|---|---:|---:|---:|---:|---:|
| SLR[2] | 4 | 3 | 3 | 0 | 0 |
| SLR[6] | 4 | 3 | 3 | 0 | 0 |
| SLR[7] | 8 | 6 | 6 | 0 | 0 |
| SLR[10] | 8 | 6 | 6 | 0 | 0 |

The physical Higgs is neutral. The two other scalar legs carry opposite nonzero charges. Two vertices with conjugate particle content supply the ends of the Higgs propagator. A vertex containing a particle and its own antiparticle can supply both ends. The count uses unordered pairs of field sets and does not count diagrams or numerically distinct rates.

The candidate input coefficients have orders one for Atri and two for the portal quartic. The associated exported Higgs couplings all have order one. In the previous implementations both input coefficients have order two, and all selected couplings have order two. A separate synthetic perturbation changes only the selected exported orders in memory, retaining the source declarations. This also excludes every pair. [Machine-readable records](SLR-results.json) include the criterion digest and input hashes for each observation.

## Reproduction

Use Python 3.9 or later. Supply the original model input and the directory containing your corresponding tree-level model tables. Repeat with the previous input and export to reproduce the historical control. Generate any required model files locally with your own tools.

```
python3 -I -B check_atri.py model.fr local-model-directory
```

The script parses the relevant parameter declarations and reads the particle, coupling and vertex tables as syntax trees. It never imports the supplied model. It recognises the specific SLR export convention, including the physical Higgs with PDG identifier 25 and new scalars with absolute identifiers of at least 9900000. Use only these implementations and inspect the vertex counts alongside the verdict. The script does not interpret general symbolic model files or prove completeness of missing vertices. Exit status 0 means pass, 1 means a failed criterion and 2 indicates incomplete or unsupported input.

The test concerns the explicit coefficient at fixed mixing. It checks order metadata and conjugate field content. It does not check numerical conjugation of the coupling values, diagonalisation, interference, automatic diagram selection or cross sections.
