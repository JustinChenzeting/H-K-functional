# Independent three-electron test of exchange-constrained Fisher transport

**[Numerical only]** On three fixed densities sampled on two Dirichlet grids, independently optimizing the all-spin Fock dual and the ordered-chamber probability primal gave a largest absolute difference of 1.12 × 10⁻¹⁴ hartree. Removing the exchange constraint lowered the optimum by 0.31001–0.62367 hartree. Agreement is between two evaluations on the same grid.

| Density | Sites | Fermionic Lieb dual | Chamber Fisher primal | Primal − dual | Bosonic Fisher primal | Exchange gap |
|---|---:|---:|---:|---:|---:|---:|
| box | 7 | 3.833784549678 | 3.833784549678 | 6.66e-15 | 3.235694243 | 0.598090307 |
| tilted | 7 | 3.901347874379 | 3.901347874379 | 8.88e-15 | 3.296949138 | 0.604398736 |
| two-lobed | 7 | 3.943588637732 | 3.943588637732 | 1.11e-14 | 3.633577754 | 0.310010884 |
| box | 11 | 3.872464641217 | 3.872464641217 | 4.00e-15 | 3.255235032 | 0.617229609 |
| tilted | 11 | 3.943704396550 | 3.943704396550 | 0.00e+00 | 3.320041012 | 0.623663384 |
| two-lobed | 11 | 4.004742476746 | 4.004742476746 | -3.55e-15 | 3.693860145 | 0.310882332 |

All energies are in hartree. The maximum absolute site-mass residuals were 1.10 × 10⁻¹⁴ for the Fock dual's ground state, 4.45 × 10⁻¹⁶ for the chamber primal, and 4.22 × 10⁻¹⁵ for the bosonic primal.

## Exact identity on a nearest-neighbor grid

**[Proved here, finite grid]** For three spin-½ electrons in an open 1D chain with nearest-neighbor kinetic operator −½Δₕ, spin-independent site potentials, and a permutation-invariant diagonal interaction, the ensemble constrained minimum at any representable site density equals the convex probability minimum below.

1. **Reduce the spin variables.** Three spins have total spin S = ½ or 3/2, and both contain M = +½. In the decomposition into total-spin spaces, the Hamiltonian and every total site occupation act as the identity on each spin multiplet's magnetic index. Discard coherences between different S, trace over the magnetic index in each block, and attach its M = +½ vector. This preserves the energy and every site occupation. Thus the two-up, one-down sector suffices for the ensemble minimum. The numerical dual retains all four M sectors independently.

2. **Reduce to the ordering chamber.** Label the up coordinates i,j and the down coordinate k, and set C = {(i,j,k): i < j}. A normalized chamber amplitude a extends isometrically to the labelled two-up sector as a/√2 on C, its exchanged negative on i > j, and zero on i = j. Every nearest-neighbor edge either stays on one side or ends at the coincidence plane or a box wall. No edge connects the two open chambers. Hence the extended fermionic kinetic energy equals the chamber Dirichlet form, with every edge to a zero node retained. The diagonal interaction and summed one-body marginal are preserved as well.

3. **Pass from an ensemble to one probability.** For chamber ensemble amplitudes aₗ with weights pₗ, set q(x) = Σₗ pₗ|aₗ(x)|². On each edge the reverse triangle inequality for the vectors (√pₗ aₗ(x))ₗ gives
   Σₗ pₗ|aₗ(x)−aₗ(y)|² ≥ |√q(x)−√q(y)|². Conversely the chamber amplitude √q followed by the alternating extension realizes equality for each feasible q. With t = 1/(2h²) the common minimum is therefore

   **min** J(q) = t Σ_{interior edges {x,y}} (√q(x)−√q(y))² + t Σₓ b(x)q(x) + Σₓ W(x)q(x),

   over q ≥ 0 with summed site marginal n. Here b(x) counts omitted directed nearest neighbors (wall or coincidence), and Σq = 1 follows from Σn = 3. The edge term is convex because the geometric mean is concave. A single chamber probability thus absorbs all mixture weights in this 1D model. On the labelled cube without the ordering condition the same edge argument gives the bosonic problem: averaging q over permutations preserves the summed density and cannot increase J.

**Scope of the identity.** Node alignment alone is insufficient. If u is the real alternating lift of a positive chamber amplitude, write u = u₊ − u₋. Its kinetic energy minus the Fisher kinetic energy of Q = 2u₊² is −2⟨u₊,Tu₋⟩. This vanishes for the nearest-neighbor chain. A negative hopping matrix element joining opposite open chambers makes it strictly positive. On three sites a two-step hop from (1,2,k) to (3,2,k) does precisely this. This can change the optimum as well: at zero site potential the connected nearest-neighbor chamber has a simple, strictly positive ground amplitude. Adding a small positive weight to a two-step kinetic stencil gives different first energy derivatives for the alternating lift and the zero-extended chamber, by the preceding cross term. Their ground energies then differ, so their fixed-density functionals cannot coincide at every density for that stencil.

## Independent optimizations

The box is (0,4) bohr, h = 4/(m+1), with W = Σᵢ<ⱼ [1+(xᵢ−xⱼ)²]⁻¹ᐟ². For the normalized box sine orbitals φ₁, φ₂, φ₃, each continuum target is n = φ₁² + φ₂² + b². The three b's are φ₁, (φ₁+0.35φ₂)/√(1+0.35²), and (φ₁+0.65φ₃)/√(1+0.65²), respectively. The grid uses h n(jh), of total mass three on both meshes.

- **Dual.** Assemble the Hamiltonian in the signed site–spin determinant basis and maximize E(v)−v·n over all m−1 nonconstant site-potential modes. At each trial potential diagonalize all four spin-projection blocks and take the lowest energy. Recheck the fitted potential with fresh eigensolver starting vectors.
- **Primals.** Optimize probability masses directly by equality-constrained Newton steps with positivity-preserving line search. The chamber starts from the analytic Slater trial; the bosonic cube starts from the product of n/3. Neither uses the dual state or fitted potential. At each positive iterate, convexity and homogeneity give a lower estimate minₓ[∂ₓJ(q) + (Aᵀv)ₓ] − v·n, where A sums site occupations and v is the primal solver's multiplier. The largest primal minus tangent lower estimate was below 3 × 10⁻¹⁴ hartree in the chamber and 1.2 × 10⁻¹² on the bosonic cube.

**Reproduction.** From the project root, the following command regenerates the six-row CSV, including both density residuals and the probability-solver bounds.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B experiments/phase4/form_check.py
```
