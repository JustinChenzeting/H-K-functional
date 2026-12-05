# Three-electron exchange gap at strong lattice Coulomb coupling

**[Numerical only]** At a fixed uniform density, the gap Δ = F_F − F_B decreased at all 13 sampled couplings on both grids. At λ = 1000 the two gaps differ by a factor of 2.21, while the bosonic inverse-square estimates differ by 0.03%. The gap is unresolved under grid refinement at this coupling. The experiment favors decay over growth on these lattices and leaves the continuum decay law open.

| λ | Δ, 6 × 6 | Δ, 8 × 8 | (2/3)H(P_B), 6 × 6 | (2/3)H(P_B), 8 × 8 |
|---:|---:|---:|---:|---:|
| 1 | 0.383743 | 0.410940 | 0.394407 | 0.418040 |
| 8 | 0.293746 | 0.333515 | 0.269581 | 0.282575 |
| 64 | 0.045069 | 0.098481 | 0.190557 | 0.202221 |
| 250 | 0.003971 | 0.006596 | 0.185519 | 0.186501 |
| 1000 | 0.00024117 | 0.00010910 | 0.185204 | 0.185259 |

**Model and dual.** The box is a periodic square of side 6 bohr with constant areal density 1/12 electrons per square bohr. On an m × m mesh each site has mass 3/m². Use nearest-neighbor −½Δ, minimum-image Euclidean r and lattice repulsion λΣ₍ᵢ<ⱼ₎1/rᵢⱼ. Assign infinite cost to coincidence for every spin and both statistics, retaining the original kinetic diagonal. This makes H(P_B) = ⟨Σ₍ᵢ<ⱼ₎1/rᵢⱼ²⟩ well defined on both grids.

For both ensembles the full Lieb dual maxᵥ[E(v)−v·n] attains its maximum at v = 0. Translating v leaves its dual value invariant, and averaging its translates gives a constant potential with at least that value by concavity. Averaging a zero-potential ground state over translations supplies a primal with exactly the target density. Use relative positions from particle three and resolve all total momenta up to square symmetries. Alternating particles one and two in the two-up, one-down sector includes both allowed spins, S = ½ and 3/2. The positive bosonic ground state occurs at zero momentum and is permutation symmetric. Shift the common classical energy λ min W out of both matrices before subtracting eigenvalues.

**[Numerical only] Verification.** At λ = 1 on the 6 × 6 mesh, independent laboratory-coordinate calculations reproduced both dual maxima within 6.1 × 10⁻¹⁵ hartree. A cosine site potential of amplitude 0.2 reduced the two dual values by 0.05017 (boson) and 0.05592 (fermion) hartree. Across both meshes, the maximum computed eigenpair residual was 7.7 × 10⁻¹¹ hartree. The recorded bosonic marginal errors were below 10⁻¹⁶ electrons per site.

**[Numerical only] Sandwich diagnostic.** The (2/3)H(P_B) column evaluates the continuum sandwich expression on the lattice minimizer. It lies above the gap on both meshes at every sampled λ ≥ 32. It lies below the gap at λ = 2, 4, 8 on both meshes and also at λ = 16 on the finer grid. Periodic hopping, the collision rule and the two-dimensional geometry differ from the continuum theorem. In particular, boundedness at fixed mesh is automatic: the diagonal mixture of site configurations with the bosonic probabilities has the same interaction and marginal and a finite kinetic cost of 6/h². The strong-coupling question needs control uniform in h.

## Tail fits

**[Numerical only]** Fit unweighted energy residuals at λ = 64, 100, 160, 250, 400, then predict λ = 630 and 1000 without refitting. The table gives held-out RMS errors in hartree. The bounded plateau model allows a nonnegative limit, the square-root model requires a nonnegative growth coefficient, and the exponential allows a nonnegative decay rate. A power law provides a finite-grid comparison.

| Model | 6 × 6 | 8 × 8 |
|---|---:|---:|
| d + a/√λ, d,a ≥ 0 | 0.00795 | 0.01805 |
| a + b√λ, b ≥ 0 | 0.01609 | 0.03545 |
| A exp(−c√λ) | 0.000365 | 0.0000972 |
| A(λ/64)⁻ᵖ | 0.000310 | 0.00134 |

The plateau limit and the square-root growth coefficient both fitted to zero to solver precision. The fitted exponential rates were 0.3336 and 0.3343. The power law gave the smaller held-out error on the coarse mesh and the exponential on the fine mesh. The final three points alone give power exponents 2.02 and 3.01 respectively. The absolute errors, mesh dependence and limited range qualify any interpretation as tunnelling.

## Reproduction

Run from the project root. The first script saves all 26 energies, gaps, moments and residuals. The second writes the fit parameters, held-out scores and gap figure.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MPLCONFIGDIR="$PWD/experiments/phase4/.mplconfig"
.venv/bin/python -B experiments/phase4/strong_gap.py
.venv/bin/python -B experiments/phase4/strong_gap.fit.py
```
