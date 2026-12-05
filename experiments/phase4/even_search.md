# Uniform site density in Hubbard ground multiplets

**[Numerical only]** All 44 even-particle cases admitted a uniform pure ground-state candidate. The only positive minima in 88 cases were the two three-electron controls on the line graph of K₆. **[Proved here]** At both tested couplings these controls have a strict pure–ensemble energy gap at uniform site density. The exact certificate below is independent of the numerical eigensolver.

## Census

**[Numerical only]** Each entry gives (total spin S, spatial irrep dimension D). The census and uniform-density classification were the same at U/t = 1 and 4. Each entry contributes (2S+1)D to the full ground degeneracy. The two multiplets shown together at K₄, N = 6 are degenerate with one another. Bold marks the certified gap.

| Graph | N = 3 | N = 4 | N = 5 | N = 6 |
|---|---|---|---|---|
| Cycle C₅ | (½,2) | (1,1) | (½,2) | (0,1) |
| Cycle C₆ | (½,2) | (1,1) | (½,2) | (0,1) |
| Triangular prism | (½,1) | (0,1) | (½,2) | (1,1) |
| K₄ | (½,3) | (0,2) | (3/2,1) | (0,2) + (1,3) |
| K₃,₃ | (½,4) | (0,4) | (½,4) | (0,1) |
| Octahedron | (½,3) | (0,3) | (½,2) | (0,3) |
| Cube | (½,3) | (0,2) | (3/2,1) | (0,2) |
| Pentagonal prism | (½,2) | (1,1) | (½,2) | (0,1) |
| Petersen | (½,5) | (0,5) | (3/2,6) | (2,5) |
| Icosahedron | (½,3) | (1,3) | (3/2,1) | (1,3) |
| Line graph L(K₆) | **(½,5)** | (1,10) | (3/2,10) | (2,5) |

**[Numerical only]** Hopping is −t on each edge, t = 1, and the interaction is U times the double-occupation count. Diagonalize at minimum nonnegative S_z, which includes every possible total spin. For sparse matrices, repeat the lowest-eigenvalue search on the orthogonal complement to recover missed degenerate directions. Resolve S² in the resulting space. Verify that each reported spatial block has scalar commutant over the complex numbers under generators of the full graph automorphism group. The largest ground eigenvector residual was 4.7 × 10⁻¹⁰ t, and the smallest measured excitation gap exceeded 0.0050 t.

**[Numerical only]** Minimize the squared residual R = Σᵢ(⟨nᵢ⟩−N/V)² with 16 seeded random starts per case, allowing all complex amplitudes over the full spin multiplet. The largest best residual among the 86 uniform cases was 2.19 × 10⁻²⁴. The CSV lists every energy, spin block, full degeneracy, transition-map rank, residual and estimated lower bound. A best residual alone is an upper bound on the minimum.

## Test of the rank criterion

**[Proved here]** In a real spin-S spatial block of dimension D let Aᵢ be the compressed site operators minus (N/V)I. Their traces vanish because the ground projector is invariant under the transitive site action. This also gives the uniform ensemble. A pure state on the spatial and spin factors has site residuals tr(AᵢM), where M is positive, real symmetric, has trace one and rank at most r = 2(2S+1). Indeed M sums the outer products of the real and imaginary amplitude vectors for each spin projection. Every such M can be realized by packing its real factors into these complex columns. Different total spins contribute without interference.

- When D ≤ r the state realizing M = I/D is uniform. If the map X ↦ (tr AᵢX)ᵢ is injective on traceless real symmetric matrices, uniformity forces M = I/D. For a single such multiplet the exact criterion is therefore D > r for a gap. Writing σ for its least singular value in the Hilbert–Schmidt norm gives R ≥ σ²(1/r − 1/D) when D > r.
- With charge-map rank q, an extreme feasible M of rank k obeys k(k+1)/2 ≤ q+1. Otherwise a nonzero symmetric perturbation supported on its range preserves the q density constraints and trace, in both directions for sufficiently small steps. Compactness gives an extreme point. Thus even a deficient map can certify existence of a uniform pure state when this rank bound fits in r.

**[Numerical only]** In 72 cases the spin multiplicity alone sufficed. In 12 more the extreme-point bound sufficed with D > r. The remaining four cases were the Petersen singlets and the two line-graph positives. Among the even cases the K₃,₃ singlet at N = 4 measured only 4 of 9 traceless directions, the octahedral singlets at N = 4,6 measured 2 of 5, and the Petersen singlet at N = 4 measured 9 of 14. The L(K₆) triplet at N = 4 measured 14 of 54. These are explicit checks of the independence hypothesis. This finite screen does not settle even-N equality for other densities, graphs or the continuum.

**[Proved here, conditional on the identified Petersen irrep]** The Petersen vertices are the 10 unordered pairs of five labels. In a five-dimensional irreducible S₅ representation, a 5-cycle has a one-dimensional fixed space. Its four nontrivial eigenvalues have equal multiplicity because the nonidentity powers are conjugate. The cycle acts nontrivially, since its normal closure is A₅ and S₅/A₅ has only one-dimensional irreps. The normalizer preserves that fixed line. It contains all affine permutations x ↦ ax+b of the labels mod 5, which act transitively on pairs. Any unit vector on the fixed line consequently has exactly uniform site density. The spin and irrep identifications in the census remain numerical. **[Numerical only]** Directly projecting onto this fixed line gave maximum site errors below 6.7 × 10⁻¹² at both couplings. A separate full-spin diagonalization also reproduced the 11-fold K₄ ground space at N = 6.

## Exact certificate for the two positive controls

| U/t | Best R in ground space [Numerical only] | Certified R lower bound [Proved here] |
|---:|---:|---:|
| 1 | 0.0019983115 | > 0.0019859 |
| 4 | 0.0018128553 | > 0.0017754 |

**[Proved here]** At zero coupling the constant orbital has energy −8, the five-dimensional standard representation of S₆ has energy −2, and the remaining nine orbitals have energy +2. The ground at N = 3 consists of a doubly occupied constant orbital and one standard valence orbital (S = ½, D = 5). Every free level outside this multiplet is at least −14. Positivity of the Hubbard interaction preserves this lower bound on the first level beyond the lowest ten states, counting both spin projections.

**[Proved here]** Start in one spin projection with integer determinant columns for the five differences of successive incidence columns of K₆, together with the doubly filled core. Apply the polynomial (14I−H)³⁰ to obtain B. Exact products give BᵀHB = eG and Bᵀ(H−e)²B = vG, where G = BᵀB is positive definite and e < −14. Rayleigh–Ritz places five states below −14 in this spin projection. Spectral projection onto them is an injective intertwiner on the filtered standard irrep: a vector entirely outside would have expectation at least −14. The low subspace is therefore exactly this irrep, and its energy is scalar. Spin rotation supplies the other five states. The largest sine of a principal angle between the trial and true ground spaces is bounded by η = √v/(−14−e) by the spectral theorem; the bound applies to both spin copies.

**[Proved here]** On the filtered spatial space compute the 15 × 15 Gram matrix of the centered site operators in the Hilbert–Schmidt metric, using G⁻¹ to account for the column metric. Its entries depend only on whether two K₆ edges coincide, meet, or are disjoint. The line-graph adjacency eigenvalues 2 and −2 on the constant-orthogonal subspace give both nonzero Gram eigenvalues exactly. Their smaller value λ is positive, so the trial residual norm is at least √(λ/20) by the rank bound. Mapping a true ground state to its corresponding trial state changes the density norm by at most 2Nη. This follows from pure-state trace distance and ‖Σᵢwᵢnᵢ‖ ≤ N for ‖w‖₂ = 1. Exact arithmetic with outward-rounded square roots gives the displayed lower bounds on R. Compactness then gives a strict constrained-energy gap. Quantitatively, a uniform pure state with probability p outside the exact ground space must have 2N√p ≥ √R_min, so its energy excess is at least (−14−e)R_min/(4N²).

## Reproduction

Run from the project root. The default search writes the 88-row CSV. The independent certificate uses integers and rational arithmetic. The figure reads the saved CSV.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MPLCONFIGDIR="$PWD/experiments/phase4/.mplconfig"
.venv/bin/python -B experiments/phase4/even_search.py
.venv/bin/python -B experiments/phase4/even_search.certificate.py
.venv/bin/python -B experiments/phase4/even_search.py --figure
```
