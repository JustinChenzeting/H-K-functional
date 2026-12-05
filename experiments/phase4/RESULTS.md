# Phase 4 · Fisher transport on Dirichlet grids

## Two same-spin electrons in a 2D box

**[Numerical only]** Excluding the coincidence sites recovers 42.5% of the fermion–boson gap at 8 sites per axis and 31.7% at 24. Its energy cost falls on every refinement. The cost of full exchange antisymmetry stays between 0.48587 and 0.49606 hartree. Page 2 of the figure shows both costs and the logarithmic fit.

| Sites per axis L | Fermionic F | Bosonic F | Bosonic F with coincidence excluded | Coincidence penalty | Fermion − boson |
|---:|---:|---:|---:|---:|---:|
| 8  | 3.097017 | 2.611147 | 2.817458 | 0.206312 | 0.485870 |
| 16 | 3.142848 | 2.648528 | 2.821657 | 0.173129 | 0.494320 |
| 24 | 3.152582 | 2.656528 | 2.813697 | 0.157169 | 0.496053 |

**Matched density.** Use a 4 × 3 bohr rectangle with Dirichlet walls, nearest-neighbor kinetic energy −½Δ and repulsion 1/√(1+|r₁−r₂|²) in atomic units. The unequal side lengths select an orientation for the first excited orbital. At zero external potential, take the interacting same-spin ground-state density on the 24 × 24 mesh. Sine-interpolate its square root once, square it, and sample that fixed density on each even mesh from 8 to 24. Normalize each sampling to two electrons. The largest quadrature correction to total mass was 6.7 × 10⁻⁶ electrons, at L = 8. All three searches on each mesh use identical site masses.

**Energy checks.** Optimize the Lieb dual independently in the alternating, symmetric, and coincidence-excluded symmetric spaces. For the last space, delete the coincident configurations while keeping the full kinetic diagonal, imposing zero amplitude there. In each bosonic space taking the modulus lowers or preserves the nearest-neighbor kinetic energy, which yields the square-root Fisher search. Use reflection-symmetric potentials and verify the lowest fermionic eigenvalue independently over the full exchange sector at the final potential. Reweight each computed amplitude to match the target and evaluate its feasible internal energy. **[Numerical only]** Across 27 searches, the largest absolute difference from the dual was 5.1 × 10⁻¹⁴ hartree. The largest feasible density residual was 2.3 × 10⁻¹⁵ electrons per site.

**[Numerical only] Fits.** With equal weights on the nine computed energies, the coincidence penalty is described by 0.67492 / [ln(L+1) + 1.06840] hartree (RMS residual 0.00021 hartree). The fermion–boson gap fits 0.49759 − 0.94884/(L+1)² hartree. Keeping only L = 16–24 gives 0.65767 / [ln(L+1) + 0.96519] and a fermion–boson intercept of 0.49755 hartree. Inverse-logarithmic decay is the expected two-dimensional capacity scaling for a shrinking coincidence hole. The fitted model assumes a zero limiting penalty. At the finest mesh the penalty is still 0.15717 hartree, so the data resolve its decrease and are consistent with the zero-capacity interpretation. Establishing the continuum limit requires an argument beyond these extrapolations.

## Three-electron refinement in 1D

**[Numerical only]** At the same prescribed three-electron density the unconstrained bosonic energy lies below the fermionic energy on every grid. For a stencil that crosses the equal-spin node, the Fisher-plus-interaction energy of T's reconstructed probability approaches the fermionic value with a measured exponent near one. This evaluates one reconstructed probability at each density. The three-electron calculations use one spatial dimension and soft Coulomb repulsion.

## Three electrons at fixed density

**[Numerical only]** Finest grid, 31 interior sites. All energies are in hartree. The last column fits the 15-, 23- and 31-site grids separately at each compression.

| Compression γ | Fermionic Lieb value | Bosonic Lieb value | Fisher + interaction of Q | Fermion − boson | Fermion − Q | Slope vs. h |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.893000 | 3.265865 | 3.882319 | 0.627136 | 0.010681 | 0.924 |
| 2 | 9.928141 | 7.071353 | 9.881322 | 2.856788 | 0.046818 | 0.931 |
| 4 | 32.286117 | 20.594688 | 32.096488 | 11.691429 | 0.189629 | 0.932 |

**Density and Hamiltonian.** Use a box of length L = 4/γ bohr, h = L/(m+1), zero Dirichlet data and w(x,y) = 1/√(1+(x−y)²) with softening length one bohr throughout. For the normalized first two box sines φ₁, φ₂ prescribe n = 2φ₁² + φ₂². The grid constraint uses site masses h n(jh). These are exact dilations nγ(x) = γ n₁(γx), with the same site masses at fixed m. The fermionic sector is 2↑1↓ with the first two coordinates alternating. The bosonic sector is symmetric in all three coordinates.

**Lieb searches.** Independently maximize E(v) − v·n over reflection-symmetric site potentials for each sector. Reflection averaging preserves the potential pairing and can only raise the concave dual objective at this density. At the fitted potential, rediagonalize from a fresh initial vector. Reweight the squared ground amplitudes by the exponential of a sum of site potentials to recover the target to within 2 × 10⁻¹⁴ per site. This preserves the sector and supplies a feasible internal-energy upper estimate. For the gap, subtract the bosonic upper estimate from the fermionic dual value and conversely for the upper endpoint.

**[Numerical only]** Across all 16 three-electron comparisons the largest absolute primal–dual difference in either sector was 3.8 × 10⁻¹³ hartree. The largest eigenpair residual was 2.0 × 10⁻¹² hartree. The smallest fermionic-dual minus bosonic-primal value was 0.54764 hartree. These are floating-point variational checks.

## What the refinement measures

**[Proved here, discrete identity]** Write the real lifted fermionic ground amplitude as u = a − b, where a and b are its nonnegative positive and negative parts. Exchange takes a to b. T's prescription gives Q = 2a². For the full labelled internal Hamiltonian H, exchange symmetry gives ⟨a,Ha⟩ = ⟨b,Hb⟩. Thus ⟨u,Hu⟩ − ⟨√Q,H√Q⟩ = −2⟨a,Hb⟩, where both internal energies include the interaction. Only hopping edges with opposite-sign endpoints can contribute. The diagonal interaction gives zero in this cross term.

**Stencil choice.** K₁ denotes the ordinary centered approximation to −½∂² at spacing h. The primary calculation uses the average of the centered h and 2h kinetic stencils with odd extension at the walls, equivalently K = K₁ − h²K₁²/4. Both the Lieb and Fisher evaluations use the same K. The 2h hops can connect opposite orderings across the equal-spin coincidence plane. A nearest-neighbor calculation at m = 15, γ = 1 provides the aligned-node control.

**[Numerical only]** On the aligned mesh the state and Q internal energies agreed to 5 × 10⁻¹⁶ hartree. On the crossing stencil the fermion-minus-Q discrepancy decreased at every refinement (m = 7, 11, 15, 23, 31). The final two-mesh slopes were 0.953, 0.958 and 0.958 at γ = 1, 2 and 4. Q came directly from the ground state before density reweighting. Its exchanged-support overlap was zero, its mass error was below 8 × 10⁻¹⁵ and its total-site-density error was below 5.3 × 10⁻¹³. The reported slopes measure the difference between the two evaluations on a common grid.

## Two-electron positive control

**[Numerical only]** In a four-bohr box centered on zero, use v(x) = 0.35x + 0.15x² and the same soft interaction. Full spinful diagonalization fixes the target n and the dual lower estimate. Independently minimize the square-root Dirichlet energy and interaction over symmetric pair masses P with row sums n/2, starting from the product of the prescribed marginals. Include the zero boundary in the nearest-neighbor kinetic energy. Agreement with the dual checks global optimality to the reported precision.

| Interior sites | h (bohr) | Pair Fisher + interaction (hartree) | Absolute primal–dual difference (hartree) | Max row-sum error |
|---:|---:|---:|---:|---:|
| 7 | 0.50 | 1.466563031 | 6.7 × 10⁻¹⁶ | 1.8 × 10⁻¹⁸ |
| 15 | 0.25 | 1.470791584 | 6.3 × 10⁻¹⁵ | 5.4 × 10⁻¹⁶ |

## Reproduction

Run from the project root using the existing Python environment. The three experiment scripts write the CSV tables. The plot script prints the fits and produces the two-page figure.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MPLCONFIGDIR="$PWD/experiments/phase4/.mplconfig"
.venv/bin/python -B experiments/phase4/pair_control.py
.venv/bin/python -B experiments/phase4/three_electrons.py
.venv/bin/python -B experiments/phase4/coincidence_box.py
.venv/bin/python -B experiments/phase4/plot_transport.py
.venv/bin/python -B -m unittest discover -s experiments/phase4 -v
```
