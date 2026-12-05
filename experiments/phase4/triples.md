# Second-neighbor encounters at fixed bosonic density

**[Numerical only]** The largest per-particle triple probability across the four couplings was 3.84%, 5.90%, 6.40% and 6.58% at N = 3, 4, 5 and 6, respectively. Each maximum occurred at λ = 1. Across all 16 cases, S₂/N ranged from 0.23147 to 0.37379 bohr⁻², while S₁/N ranged from 0.25000 to 0.70565 bohr⁻² (outward-rounded endpoints). The triple probability fell with each increase in λ for every N. At N = 5, λ = 1000, a tagged particle had a nearest neighbor within one step with probability 0.38824, but had two such neighbors with probability only 4.63 × 10⁻⁷.

| N | λ | Triple probability | Pair probability | S₂/N (bohr⁻²) | S₁/N (bohr⁻²) |
|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 0.038387 | 0.4458 | 0.33717 | 0.70564 |
| 3 | 10 | 0.0045486 | 0.29504 | 0.28855 | 0.62256 |
| 3 | 100 | 4.7129e-06 | 0.059887 | 0.29245 | 0.52138 |
| 3 | 1000 | 4.4678e-10 | 0.0011685 | 0.29984 | 0.50041 |
| 4 | 1 | 0.058953 | 0.45061 | 0.36399 | 0.68868 |
| 4 | 10 | 0.00080895 | 0.0943 | 0.23988 | 0.32899 |
| 4 | 100 | 2.2443e-08 | 0.00068991 | 0.24996 | 0.25052 |
| 4 | 1000 | 2.1953e-12 | 6.8372e-06 | 0.25000 | 0.25001 |
| 5 | 1 | 0.063983 | 0.45512 | 0.37253 | 0.69175 |
| 5 | 10 | 0.0065347 | 0.2378 | 0.27582 | 0.52683 |
| 5 | 100 | 4.3693e-05 | 0.26136 | 0.24786 | 0.49880 |
| 5 | 1000 | 4.6256e-07 | 0.38824 | 0.23148 | 0.54559 |
| 6 | 1 | 0.065849 | 0.45748 | 0.37378 | 0.69306 |
| 6 | 10 | 0.0014478 | 0.089086 | 0.25469 | 0.34159 |
| 6 | 100 | 8.5941e-08 | 0.00073539 | 0.25002 | 0.25073 |
| 6 | 1000 | 8.5847e-12 | 7.3576e-06 | 0.25000 | 0.25001 |

**Counting rule.** Choose a particle uniformly at random, and let d₁ and d₂ be the minimum-image Euclidean distances to its nearest and second-nearest *other* particles. The reported probabilities are Pr(d₂ ≤ h) and Pr(d₁ ≤ h), including the tagged particle in the count of three or two. A neighbor can occupy any of the four axial sites one step away. Sₖ/N is the ground-state expectation of dₖ⁻² over tagged particles, including separations beyond the first shell.

**Ground state and density.** Use N × 4 periodic rectangles, one bohr lattice spacing, and one particle per four sites for every N. The Hamiltonian is nearest-neighbor −½Δ plus λ times the sum of inverse minimum-image pair distances. Coincidence has infinite Coulomb cost. Hops into occupied sites are excluded and their kinetic diagonal is retained. The connected hard-core bosonic hopping matrix has a unique positive ground vector, invariant under box symmetries. Translation invariance gives the prescribed uniform one-body density at zero external potential. Diagonalize in the normalized basis of configuration orbits and average the tagged observables with ground-state probabilities.

**[Numerical only] Validation.** Independent full-configuration diagonalizations without symmetry projection at N = 3, 4 and λ = 1, 10 reproduced the four observables within 5.1 × 10⁻¹⁵ and the uniform site masses within 3.9 × 10⁻¹⁵. The largest eigenpair residual across the campaign was 2.4 × 10⁻¹³ hartree.

**Scope.** The data give a finite-size envelope across the four sampled couplings. Hard-core spacing already implies S₂/N ≤ S₁/N ≤ h⁻² for any lattice state, so uniform boundedness at fixed h is automatic. The measurements quantify how far the bosonic ground states lie below that ceiling. Box shape changes across this sequence and the pilot does not control the limit h → 0 or the three-dimensional continuum conjecture.

The accompanying CSV includes the energies, box dimensions, basis sizes, symmetry-sector gaps and residuals. Reproduce it from the project root with the existing environment.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B experiments/phase4/triples.py
```
