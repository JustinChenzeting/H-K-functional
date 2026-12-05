# Experiment results

The physical dimer energy is the constrained minimum at a fixed spin-summed density. The algebraic comparison uses the least real zero of the design polynomial, counting distinct real values. Energies use Hartree atomic units unless stated otherwise.

The script and acceptance tolerance are specified in each section. Exact identities use zero tolerance. The final experiments include the additional finite-order checks requested in the theory ledger.

## Dimer pilot for the theorist

Reproduce this entire section with `.venv/bin/python experiments/pilot_dimer.py`. Polynomial coefficients, prime fields, multiplicities and discriminants use exact SymPy integer or rational arithmetic with zero tolerance. The real-root routine uses exact rational isolating intervals of width at most `1e-55` in the scaled variable and displays rounded midpoints.

At `(U,t,d)=(1,1,1/3)`, put `y=3F`. The monic integer polynomial `3^6 P(y/3)` equals

```text
y^6 - 6y^5 - 17y^4 - 36y^3 + 447y^2 + 2250y - 7951.
```

Its discriminant is `2^43 · 17 · 127^3`, positive and nonsquare. The following factorizations comprise irreducible monic factors over the indicated prime fields.

| Prime | Factorization |
|---|---|
| 5 | y^6 − y^5 − 2y^4 − y^3 + 2y² − 1 |
| 19 | (y+1)(y^5 − 7y^4 + 9y³ − 7y² − 2y − 9) |
| 271 | (y+17)(y+33)(y−38)(y−32)(y²+14y+89) |

The first reduction proves irreducibility over the rationals. The other reductions give a five-cycle and a transposition. Transitivity and the five-cycle imply primitivity, since a nontrivial block system would have two or three blocks of size three or two. A primitive group containing a transposition is symmetric (the graph of all its conjugate transpositions is connected). Thus the specialized group is S₆. The monic generic polynomial is also irreducible over the rational function field: a proper monic factorization would have polynomial coefficients by Gauss's lemma and retain its positive factor degrees under this specialization.

Exactly two roots are real at this point. In increasing order they are approximately `−1.3733472573985771841361118835161856777657414720608` and `2.4891674720613890515999977802131928234080547777610`. At balanced density the exact factorization is `P=F³(F−U)(F²−UF−4t²)`. For positive hopping and repulsion the repeated zero is distinct from the simple negative ground-state root.

The theory ledger's resultant sign depends on the determinant convention. At the pilot specialization the exact ratio `Res_x(q,q')/P` is `+32/27` for `q=det((F+dx)I−H)`. Reversing the characteristic polynomial changes the resultant sign, giving `−32/27` for the convention in the design probe.

### Branch-selection argument for review

Write `a=|d|` and `F₀=(U−√(U²+16t²))/2`. A proposed isolating window for the physical root is

$$
U a-2t\sqrt{1-a^2}\;\le F(d)\le\; Ua+(1-a)F_0 < Ua .
$$

The lower endpoint adds the least possible kinetic energy and the least possible double occupancy at this density. The upper endpoint mixes the balanced ground state with the doubly occupied state on the denser site. The Legendre minimum attains the pure constrained minimum once the ground-state density map covers the open interval.

Here is why the other branches lie above this window for positive hopping and repulsion. By reflection take positive density difference. Every real resultant root at an interior nonzero density comes from a real repeated root of the cubic in the bias: complex multiple roots of a real cubic would occur in a conjugate pair, exceeding its degree. The three eigenvalues are simple for real bias by the unreduced tridiagonal form. Thus a real root corresponds to a tangent intercept of an eigenvalue branch at slope `d`. The upper eigenvalue is at least `U+|x|` by interlacing with the double-occupancy block. The middle eigenvalue `M` is positive (ground energy negative, top energy positive, determinant negative), and interlacing gives `M≥U−|x|`. For `p(E,x)=det(EI−H)`, differentiation gives `M'=2xM/p_E(M,x)`. The denominator is negative, so positive slope requires negative bias. Its intercept is therefore `M+d|x|>Ud`: when `|x|≥U`, use positivity; otherwise use `M≥U−|x|` and `d<1`. The ground eigenvalue is strictly concave by its second-order perturbation formula: strictness holds because the ground eigenvector has nonzero components at different density differences. Its limiting slopes are the two extreme densities, so it has exactly one tangent with the required slope. This proves separation from all other real root values. At balanced density the displayed exact factorization gives the same conclusion, including the strict gap to zero.

In particular the separation from the next distinct real root is at least `(1−a)|F₀|`. This argument concerns the repulsive interior. The full root classification appears below.

## Exact algebra and independent Galois survey

All computations in this section use `.venv/bin/python experiments/dimer_algebra.py`, exact integer, rational and finite-field arithmetic, tolerance zero. The generated prime certificate includes independently checked Frobenius irreducibility for each listed modular factor. The point-by-point survey is in `galois_survey.csv`.

Eliminating the eigenenergy independently of the design's bias elimination gives precisely the design polynomial. Set `B(E)=E(E−U)²−4t²(E−U)` and `A=EB′−B`, so that `x²=B/E`. The resultant in E of `(F−E)A+2EB` and `d²A²−4E³B` is `2¹⁸U⁴t¹²(U²+16t²)P`. Direct bias elimination with the design convention independently gives `Disc_x(q)=4P` and `Res_x(q,q')=−4d(1−d²)P`. Both balanced-density and zero-repulsion factorizations pass exactly. SymPy also verifies irreducibility in the polynomial ring and the rational-function coefficient field.

**Absolute irreducibility follows as well.** At the rational zero `(F,U,t,d)=(1,1,1,0)`, the exact partial derivative `P_F=−4`. For a rational irreducible hypersurface, the geometric components are transitively permuted by the absolute Galois group. A rational point on one lies on all its conjugates. A product of two or more distinct component equations has vanishing gradient there. The smooth rational point thus rules out geometric splitting (characteristic zero).

At the certified separable specialization the generic splitting cover is finite étale after inverting the discriminant. The specialized Galois group acts through a subgroup of the generic permutation group. Since the specialization already has group S₆, the generic group is S₆.

All 64 distinct random rational interior specializations at unit hopping gave irreducible sextics and exact group S₆ (seed 20261204). The seed, parameter sampling law and every specialization are retained. The sample excludes balanced density and zero repulsion, where the displayed polynomial factors.

## Dimer energies and the director's line-intersection test

`experiments/dimer_grid.py` uses mpmath at 85 decimal digits for kinetic-plus-interaction minimization in s and Legendre maximization from the ground eigenvector of the full singlet matrix. All input decimals are exact rationals for polynomial isolation (interval widths ≤10⁻⁷⁰). Absolute energy tolerance is 10⁻⁶². At 130 points (the nine requested positive couplings plus zero, crossed with 13 signed densities including zero and ±0.999999), the maximum errors were 7.670×10⁻⁸³ for constrained versus Legendre, and 4.449×10⁻⁷¹ for either versus smallest real root. These are upper-rounded observed errors. Every energy, real-root count and next-root gap is in `dimer_grid.csv`.

At each of the 120 nonzero-density points, exact rational cubic root counts at two levels below the physical root gave three simple intersections. Just above it, before the next tangency, there was one real intersection. At the algebraic physical root the cubic discriminant vanished and its exact triple-root test excluded a triple zero, giving one double and one simple real intersection. The double bias agreed with the independent Legendre maximizer to within 9.391×10⁻⁶⁵ (acceptance 10⁻⁴⁸). Balanced density has a different polynomial degree and was checked by its exact factorization.

At unit hopping and |d|=0.5, subtracting U|d|−2√(2|d|(1−|d|)) from the constrained energy gave −0.00496440 at U=100 and −0.000000500000 at U=10⁶. At the latter U the balanced value U F(0) was −3.99999999998. At U=2 and 1−|d|=10⁻¹², (U−F)/√(1−|d|)=2.82842912475, approaching 2√2. These are finite-parameter asymptotic checks, rounded as displayed, using the same precision and solver. The exact zero-coupling and balanced formulas passed throughout their grid slices.

## Structural bounds for separated densities

`experiments/blob_bounds.py` uses exact fractions. For the soft kernel each reciprocal square root is enclosed by integer square roots with outward endpoint error ≤10⁻³⁶. All interval sign tests use zero tolerance. Decimal endpoints here are rounded outward. The bounds apply to both pure and ensemble search. Disjoint supported orbitals attain the stated kinetic trial value. In the two unit-blob case all electron distances are bounded by the distance between the outermost support endpoints.

For the director's mixed second difference take a∈{0,100}, b∈{10,110}, support radius 1. Unit blobs have soft-Coulomb Δ²F in [0.14546919, 0.22827234]. Using the Coulomb kernel, the corresponding exact lower bound is 347/2376. With half blobs at a,b and a unit blob at c, the absolute bound decreases from 0.00212694 at c=1000 to 2.000002×10⁻⁸ at c=10⁸. The kinetic contribution cancels exactly, and the analytic support estimate tends to zero as c tends to infinity. Thus these tests resolve the different cross coefficients using the soft kernel directly.

For T's eight four-half-blob configurations (radius 0.001, remote center 1000), the Coulomb point sum is exactly 5/48. The signed finite-support bounds for the third mixed difference are [0.10164311, 0.10669065] for Coulomb and [0.07972253, 0.08459138] for soft Coulomb. The script prints the eight individual enclosures. At least half the pair mass lies in the three near blobs, giving the lower bound using their maximum possible separation. Pairing the outer near centers and pairing the remaining center with the remote blob gives the upper bound. Both intervals exclude zero, independently of a matching-polytope approximation.

In `figs/no_go_blobs.png` the separated half-blob interaction correction lies between zero and 1.001×10⁻⁵ over R∈[3,100], with the spectator at 10⁵ and support radius 0.1. Its Hartree A–B term falls from 0.0790724 to 0.00249988. The plotted Hartree integral uses binary64 Gauss–Legendre quadrature on the normalized compact bump, cross-checked at orders 64 and 100 to absolute tolerance 10⁻¹². The support inequalities above supply the certificate.

The director's moving-pair G5b geometry gives a second, independent test in `experiments/blob_bounds.py` with the same rational bounds. For half charges at a∈{0,1}, b∈{7,10}, the other half charges at 3 and 1000, radius 0.001, the mixed second difference lies in [−0.00709636,−0.00495347]. Replacing the latter two blobs with a unit spectator at 10⁷ leaves the same moving half-charge pair and gives an absolute bound of 2.000001×10⁻⁷.

**Qualification to the director's G5b sketch.** The block-mass polytope allowing same-blob pairs has vertices beyond perfect matchings. Put unordered mass 1/4 on each edge of a triangle and 1/4 on a loop at the fourth site. Every site then has charge 1/2. The four incidence columns on this support have determinant 4 in absolute value, proving extremality. The script checks these identities exactly. The energy bounds and mixed differences above bypass this issue.

T's later finite-order check is in `experiments/finite_order.py`. All mass arithmetic is exact, with zero tolerance and soft-kernel outward endpoint error ≤10⁻³⁶. For every proper subset of the relocations the script constructs the antipodal coupling explicitly, checks every marginal and verifies the minimum center separation for every occupied pair. Using radius 1/10 gives the following lower bounds for the signed difference of F. Displayed decimals are rounded down.

| Relocated blobs | Configurations | D | Coulomb lower bound | Soft-Coulomb lower bound |
|---:|---:|---:|---:|---:|
| 2 | 4 | 31 | 0.1803751 | 0.1159922 |
| 3 | 8 | 178 | 0.0515390 | 0.0433905 |
| 4 | 16 | 719 | 0.0237747 | 0.0217425 |
| 5 | 32 | 2422 | 0.0136546 | 0.0129352 |
| 8 | 256 | 55298 | 0.00464786 | 0.00455982 |
| 12 | 4096 | 2110262 | 0.00194147 | 0.00192608 |

## Complete real-root classification for the repulsive dimer

`experiments/dimer_algebra.py` produces the following identities and the two reference Sturm counts in exact rational algebra, tolerance zero. Set u=U/t, z=d² and use F/t as the polynomial variable. The dimensional discriminant is t³⁰ times the normalized discriminant
`2^16 u² z² (u²+16)(1−z) Q(u,z)³`, where

```text
Q = 4u⁶z(z−1)³ + 12u⁴z(z−1)²(9z−5)
    + 3u²(z−1)(243z³−189z²+z+9) + 256z.
```

For each u>0 the quartic Q has a unique root z*(u) in (0,1). Its discriminant in z is −330225942528 u⁴(u²+16)²(u⁶+8u⁴+11u²+27)², strictly negative, hence the quartic has two real roots. Its positive leading coefficient, Q(u,0)=−27u², and Q(u,1)=256 put the other root on the negative axis. The root z* varies continuously with u. The off-axis discriminant can vanish only on z=z*. The leading coefficient of the degree-one subresultant of P and P′ has nonzero resultant with Q for every u>0 (the script gives the exact factors). The common divisor on the curve therefore has degree one. A unique double root must be real, since a complex root brings its conjugate.

| Density | Distinct real roots of P | Multiplicity |
|---|---:|---|
| z=0 | 4 | Zero has multiplicity three. |
| 0<z<z* | 4 | All simple. |
| z=z* | 3 | One double excited root. |
| z*<z<1 | 2 | Both simple. |

Exact counts at (u,d)=(1,1/10) and (1,1/3) fix the two connected open regions. The unique double root joins their real-root counts on the boundary. At a ground-state tangency the curvature is strictly negative and the eigenvalue is simple, so the cubic has an ordinary double zero in x with nonzero F derivative. Its discriminant has a simple zero in F. Thus the physical root never collides throughout the open domain. The isolating window and explicit gap lower bound are given above. There is no uniform positive gap as |d| approaches one: both extremal-branch intercepts tend to U. This follows from the large-bias eigenvalue asymptotics or the endpoint and variational formulas.

`experiments/dimer_grid.py` gives a smallest sampled gap of approximately 0.00565685283528 at positive U/t=0.01 and |d|=0.999999 (exact rational isolation with width ≤10⁻⁷⁰). Its plot `figs/dimer_roots.png` also resolves each smooth part of the gap curve separately. At both sampled levels below F the three intersections fell twice on the ground branch and once on the middle branch. Just above F the single intersection fell on the middle branch. Above the largest sextic root the cubic again had three real intersections, twice on the top branch and once on the middle branch. The branch-identification residual tolerance is 10⁻³⁰ using 85-digit arithmetic.

## Full Fock-space dimer and small lattices

`experiments/dimer_fock.py` uses binary64, three seeded complex random starts per density and per model (seed 543831). It minimizes over all six determinants for a pure state and over an unrestricted complex six-by-six factor Z for the ensemble Γ=ZZ*. A charge-block parametrization enforces normalization and target charge at every iteration. Triplet components are free. The independent dual solver diagonalizes the full sector and optimizes the bias. The run uses `dimer_grid.csv` as its high-precision reference.

| Check across 130 densities/couplings | Pure | Ensemble |
|---|---:|---:|
| Maximum absolute best-start energy error (acceptance 2×10⁻⁸) | 6.925×10⁻¹⁰ | 6.831×10⁻¹⁰ |
| Maximum normalization or density residual (acceptance 10⁻¹²) | 5.56×10⁻¹⁶ | 4.45×10⁻¹⁶ |
| Maximum triplet population in selected state (acceptance 10⁻⁶) | 1.10×10⁻¹⁶ | 1.13×10⁻¹⁶ |

The independent full-sector dual energy differed from the reference by at most 5.43×10⁻¹³ (acceptance 2×10⁻⁹). Individual local starts sometimes stopped high: the worst excesses were 0.223 and 0.271, respectively. The three-start minima and the independent lower bound support the reported comparison. `dimer_fock.csv` retains both best and worst errors for every case.

`experiments/lattices.py` uses binary64, unit hopping, U=2.3, seed 230948 and four complex starts per target. It treats both chains and rings, each at three and four sites, with two and three particles. The Legendre calculation uses the exact-diagonalization supergradient in a fixed potential gauge. For HK2 an outer minimization over the independent density components calls the inner Legendre optimizer, starting from the density of a different potential. The independent reference is the lowest eigenvalue at the target potential. The largest HK2 energy error was 1.78×10⁻¹⁵ (acceptance 2×10⁻⁸). At the eight interior mixtures tested, the smallest Jensen slack was +0.14746576 (allowed lower bound −10⁻⁹). Complete energies and target densities are in `lattices.csv`.

Across 32 targets the largest absolute difference between direct pure and Legendre energies was 5.14×10⁻¹³ (acceptance 3×10⁻⁷), with density-constraint residual at most 1.78×10⁻¹³ (feasibility tolerance 10⁻⁹). In the fourfold-degenerate three-site ring at N=3, a full-rank ground-space mixture had density (0.96067638, 1.01378026, 1.02554336); pure and ensemble energies both round to −1.788510475185. In the four-site ring at N=3, another fourfold ground space gave density (0.71985165, 0.78014835, 0.71985165, 0.78014835) and energy −3.123113821836. The projected ensemble construction is independent of the diagonalizer's choice of basis in the degenerate space.

There is an analytic reason the requested real-hopping examples cannot show a strict pure–ensemble gap. Complex conjugation preserves the Hamiltonian and densities, so averaging an optimizer with its conjugate gives a real positive semidefinite optimizer. Choose an extreme optimum of that real feasible set. For L sites there are at most L independent affine constraints (normalization and L−1 densities). If its rank r had r(r+1)/2>L, a nonzero real symmetric perturbation supported on its range would preserve all constraints in both directions, contradicting extremality. Thus r≤2 here. For a real optimizer uuᵀ+vvᵀ, the single complex vector u+iv has the same expectation of every real symmetric observable, including the densities and the Hamiltonian. This covers every feasible density on these lattices.

For T's complexity check, the same script measured the complete local spin density matrices of 16 random complex states on each half-filled three- and four-site lattice. All eigenvalues fell between 0.22068 and 0.84584. The maximum total trace or affine field-energy discrepancy was 2.23×10⁻¹⁵ (acceptance 10⁻¹², eigenvalue slack 10⁻¹³). These tests check the witness observables at finite size.

## Continuum inversion and superexchange

`experiments/continuum.py` uses binary64 with Dirichlet boundaries. For one electron, four seeded smooth positive interior amplitudes (seed 3029) were sampled on grids with 64, 128, 256 and 512 intervals. Inverting the positive orbital gives a global Lieb maximizer by ground-state positivity. The code independently diagonalizes at that potential. The largest discrete Lieb versus discrete von Weizsäcker error was 2.19×10⁻¹³ (acceptance 6×10⁻¹²). Direct continuum quadrature of ½∫|ψ′|² used absolute and relative tolerances 10⁻¹³. Halving grid spacing reduced the continuum discrepancy by factors 3.989–4.000 (acceptance >3.8). On the finest grid the largest error against the continuum integral was 2.58×10⁻⁶.

For the interacting soft-Coulomb singlet, the same script uses 17, 25 and 33 interior nodes on [−6,6]. It obtains the target from a specified potential, then inverts from zero potential in the full space of site biases using the many-body density response. On the finest grid F_L=0.5321917310999067 and ⟨T+W⟩=0.5321917310999057. Across the grids the maximum energy discrepancy was 1.00×10⁻¹⁵ and maximum site-mass residual was 2.60×10⁻¹³ (both acceptance tolerances 10⁻¹¹). These tolerances compare two calculations on each finite grid.

`experiments/superexchange.py` uses binary64 for open, half-filled chains of 4, 5 and 6 sites at t=1 and U∈{20,40,80,160,320}. The noncollinear local magnetic fields scale with J=4t²/U. The spin model includes J∑(Sᵢ·Sⱼ−1/4) and the identical fields. At U=320 the signed Hubbard-minus-spin energy differences were 1.18418×10⁻⁶, 1.53568×10⁻⁶ and 1.90590×10⁻⁶, respectively. The exponents from the last two couplings were all 2.99970 (acceptance within 0.012 of 3). The largest Hubbard eigenvector residual was 3.72×10⁻¹³ (acceptance 10⁻⁹). This tests the t⁴/U³ error for exchange-scale fields; `superexchange.csv` gives all energies and residuals.

## Additional checks in the completed theory ledger

- **K1.** `experiments/continuum.py`, binary64, absolute tolerance 10⁻¹². For two opposite spins in each sampled orbital the kinetic energy and the von Weizsäcker energy of the doubled density differed by at most 4.00×10⁻¹⁵ across all refinements.
- **K2.** `experiments/theory_checks.py`, binary64, vector quadrature over the whole line with absolute and relative targets 2×10⁻¹³, comparison tolerance 10⁻¹¹. For Gaussian mass N=2,3,4 the determinant kinetic energies were 3.31379936423422, 9.50519745693687 and 21.1379936423422. The direct squared-gradient integral agreed with the phase-gradient identity within 3.56×10⁻¹⁵ and satisfied the coarse upper bound in each case. The maximum Gram and reconstructed density errors were 4.45×10⁻¹⁶ and 3.34×10⁻¹⁶. The cubed marginal integral agreed with 1/(π√3) to within 8.33×10⁻¹⁷.
- **L1.** `experiments/lattices.py`, binary64. Across all eight half-way density mixtures the smallest midpoint Jensen slack was +0.15200146 (acceptance ≥−10⁻⁹). The independent ground-state expectation of the internal Hamiltonian agreed with the supporting functional value within 8.89×10⁻¹⁶ (tolerance 10⁻¹¹).
- **ALC.** `experiments/dimer_algebra.py`, exact finite fields, zero tolerance. All four intermediate Frobenius remainders in the paper agree coefficient by coefficient, their printed gcds equal one, and the final Frobenius power returns the variable modulo every nonlinear factor. The remainders are now included in the certificate.
- **C1.** `experiments/theory_checks.py`, exact complex rational arithmetic and zero tolerance. For extremal local spin blocks at M=2,4 and λ=1/16, meshes 1/1024 and 1/2048 preserved exact total trace after repair. Exact principal minors verify the rounded-spectrum interval [0,1] and the reserve-spectrum interval [1/4,3/4]. Mixing recovered every rounded matrix entry exactly. Nonzero imaginary coherences and y-directed field components give the full many-body Zeeman expectations −37/231 and 49618/12243, exactly equal to the local trace pairing.

- **C2.** `experiments/theory_checks.py`, exact complex integer and rational arithmetic, zero tolerance. The coefficient vector (2,1+i) produces the one-particle matrix with numerator rows (4,2−2i) and (2+2i,2) over the common denominator 6. Its exact trace and rank are one and its spectrum is {0,1}.

## Reproduction

From the project root invoke each Python script with the project's virtual-environment interpreter. `dimer_algebra.py` rewrites the modular certificate and survey. Run `dimer_grid.py` before `dimer_fock.py` to regenerate its reference CSV. The lattice, continuum, support-bound, finite-order, superexchange and additional theory checks run independently. The final verification used single-threaded BLAS (`OPENBLAS_NUM_THREADS=1`, `VECLIB_MAXIMUM_THREADS=1`). All data sets, figures and certificates are local to this experiments directory.

## Retro

1. The proposed matching-polytope shortcut admits a loop-and-triangle counterexample. The individual support bounds and explicit couplings give independently reproducible certificates for the structural results.
2. At nearly saturated density, generic equality-constrained optimization lost feasibility in the dimer. Enforcing charge in the parametrization restored machine-precision feasibility. Keeping the worst restart alongside the best and comparing with the dual lower bound exposes local failures.
3. Grid error materially exceeds inversion error in the continuum test. The separate finite-grid energy identity and refinement comparison identify which accuracy a quoted number measures.

## Phase 2 — exact fragment law

**Dual under test.** Start with independent fragment Hilbert spaces and a common fixed total particle number. Dephasing in the joint occupations preserves the energy and site densities of the decoupled system. Each sector ground energy in independent fragment potentials is the sum of its local ground energies. Minimizing over the sectors gives the conjugate of the occupation-law constrained search. Conversely, a feasible occupation law and conditional fragment states give a feasible ensemble of tensor products with this cost. Finite-dimensional compactness and convexity give equality with the double conjugate. In a continuum proof the analogous last step calls for lower semicontinuity in the chosen density topology. The numerical continuum tests below use Dirichlet restrictions to the prescribed supports.

A qualification concerns the interpretation of a sum of translated potentials on one physical space. Arbitrary bounded potentials need not decouple under translation. For example two identical nonzero constant potentials add everywhere and double the one-body energy shift, independent of separation. The occupation dual uses independent local potentials on the direct sum. A free-space translated-potential limit needs additional localization and control of escape channels. This qualification does not affect the fixed-density bound.

### Lattice cross-check

`experiments/fragment_lattice.py` enumerates the fixed-N Fock space and evaluates the optimized supporting potential in that full space. An independent primal LP uses joint occupation probabilities and conditional fragment states. It starts from determinant columns and adds states by diagonalizing separate fragments at the LP reduced costs. The symmetric cases also have exact rational occupation vertices and exact radical sector energies, evaluated at 60 digits for comparison. The diagonalizations and optimizers use binary64, LP feasibility tolerance 10⁻¹⁰, full-ED energy tolerance 8×10⁻¹² and primal–dual tolerance 8×10⁻⁹.

All 56 finite-separation comparisons obeyed the two-sided bound. They span seven targets, two or three clusters, particle numbers two through four, and separations from 0.25 to 10⁶. The 48 symmetric comparisons agreed with the radical reference within 6.58×10⁻¹⁵. The full-space and occupation-block Legendre energies agreed within 5.33×10⁻¹⁵. The independently generated primal LP agreed with the fragment dual within 7.75×10⁻¹¹, with the largest error on the asymmetric density. Direct complex pure-state constrained search agreed within 3.23×10⁻¹³ in 16 tests (four starts, energy tolerance 2×10⁻⁸). Across all 56 cases, including four electrons, coherent superpositions of the occupied sector ground states independently achieved the full-ED lower energy within 6.22×10⁻¹⁵, with maximum site-density residual 8.89×10⁻¹⁶ (acceptance 10⁻¹⁰ and 10⁻⁹, respectively). Complete densities, couplings, primal–dual brackets, laws and residuals are in `fragment_lattice.csv`.

**Why the continuum ensemble dual holds.** Use the finite direct sum of tensor-product occupation sectors on the disjoint union of independently labeled copies of space, with only intrafragment interactions. Its density-constrained ensemble minimum equals the occupation formula by partial tracing in one direction and tensoring conditional states in the other. This functional, extended by infinity on inadmissible density vectors, is convex and lower semicontinuous in the product L¹ topology. Indeed, strong L¹ convergence of the component densities gives uniform tightness of all particle positions; bounded energy bounds the kinetic energy because the remaining interactions are positive. Spatial tightness and the kinetic bound give trace-norm compactness of a minimizing subsequence by finite-rank spatial and momentum approximation, as in the phase-1 compactness lemma. The marginals pass to the limit and the positive energy form is lower semicontinuous. Fenchel–Moreau on the product L¹ space therefore gives the stated supremum already for independent bounded fragment potentials. The usual larger potential class also gives equality by the variational inequality. Attainment of the supremum in continuum space is unnecessary.

`experiments/fragment_precision.py` gives an additional 75-decimal-digit primal and dual certificate for the asymmetric lattice case at all eight separations and at infinity (tolerance 10⁻⁶²). The primal uses optimized one- and two-electron dimer densities and both feasible extremal occupation laws. The spectral dual uses independent bias fields and checks all occupations, so any favorable interior law would also enter the lower bound. The largest absolute primal–dual difference was 2.77×10⁻⁷⁶. The largest discrepancy with full binary64 ED was 1.74×10⁻¹⁵. At R=0.25 the optimum pairs both electrons on one cluster; at R=0.75 the optimum includes split occupation. The separated value is −1.1912179480905757672312572626657.

### Compact-support continuum inversion

`experiments/fragment_continuum.py` uses binary64 Dirichlet second differences on intervals of radius 1.5 at 7, 11 and 17 interior nodes per interval. The fixed shapes are normalized asymmetric cosine orbitals with smooth interior modulation, zero outside their interval. Because the density vanishes in every gap, deleting the empty grid sites leaves the full constrained Hamiltonian with its Dirichlet diagonal terms intact. The inversion varies every retained site potential. Independent offsets per fragment are handled by an exact finite occupation-law duality. The same-fragment singlet and distinct-fragment positional blocks retain the full soft-Coulomb potential at each coordinate pair. The separated calculation uses local zero-, one- and two-electron Hamiltonians. A feasible upper energy is obtained by transporting a symmetric pair probability matrix to the target marginals and taking the nonnegative spatial singlet amplitude. This upper state also bounds the pure search.

Across 96 finite-separation inversions the largest absolute site-mass discrepancy was 1.81×10⁻¹³. The maximum feasible-minus-dual energy was 2.23×10⁻¹⁴ (acceptance 3×10⁻⁸). The independent feasible endpoint for the separated problem was within 6.00×10⁻¹⁵ of its local dual (acceptance 2×10⁻⁹). The finite-separation energies obeyed the sharper soft-kernel band with upper increment 1/√(1+(R−3)²), with numerical slack 3×10⁻¹⁰. Grid refinement changes the energies more than inversion does. The entries below are finite-grid values; the separation coefficient R(F−𝔉) was evaluated at R=514.

| Charges | 𝔉 on finest grid | Discrete T_W | R(F−𝔉) |
|---|---:|---:|---:|
| 1.5, 0.5 | 1.6550649343 | 1.2222558616 | 0.50008723 |
| 1, 1 | 1.1883573465 | 1.1883573465 | 1.00016590 |
| 0.5, 0.5, 1 | 1.1587901087 | 1.1587901087 | 0.75016827 |
| 0.7, 0.6, 0.7 | 1.1710501315 | 1.1710501315 | 0.80016077 |

All sub-unit ensembles attained the discrete von Weizsäcker value within 3×10⁻¹². Positive R(F−𝔉) demonstrates the first-order separation effect in these examples. In the unit/unit case the support lower bound 1/√(1+(R+3)²) also proves the inverse-distance order. The figure is `figs/fragment_law.png`; `fragment_continuum.csv` retains the refinement and convergence data.

### First-order interaction and selection of the occupation law

There is a sharper asymptotic for homothetic separations. Translate the compact fragments to R aₖ, with fixed distinct aₖ. Let 𝒪 be the set of occupation laws of **all** minimizing ensembles of the separated problem at the prescribed densities. Then, for the ensemble functional,

$$
F_L[n^R]=\mathfrak F_N+\frac{1}{R}\min_{\pi\in\mathcal O}
\sum_m\pi(m)\sum_{k<l}\frac{m_km_l}{|a_k-a_l|}+o(R^{-1}).
$$

On the fixed labeled support space the interfragment interaction equals R⁻¹ times the bounded diagonal occupation observable in this formula, up to a uniform operator error O(R⁻²). This follows by bounding each Coulomb pair over the two compact carriers. The same expansion holds for the soft-Coulomb kernel at fixed softening. Writing ε=1/R, the right derivative of the minimum of the unperturbed internal energy plus ε times this observable is its smallest expectation on the minimizing face. For the upper inequality insert a minimizing state attaining that smallest expectation. For the lower inequality take minimizers at positive ε tending to zero. Their unperturbed energies converge to the separated minimum because the perturbation is bounded. Kinetic boundedness and compact supports give trace-norm subsequential compactness. The limit minimizes the unperturbed problem and the expectation of the bounded occupation observable converges. Dividing the variational inequality by ε gives the reverse derivative bound. This argument establishes a first-order coefficient; the remainder of the minimized energy need only be little-o of the leading scale.

`experiments/fragment_leading.py` tests the face selection using four half-charge intervals with centers R times (0,1,3,8). It uses binary64 inversion on nine interior nodes per interval; energy-bracket tolerance is 3×10⁻⁹, density tolerance 10⁻⁸ and coefficient tolerance 2×10⁻⁵ at the largest R. Separated kinetic minimizers include all three perfect matchings. Their exact rational coefficients are 3/5, 5/21 and 5/16. The finite-separation inversion selected the 5/21 matching at every tested separation, with both occupied patterns at probability one half. R(F−𝔉) moved from 0.23992006 at R=8 to 0.23810223 at R=2048, within 7.00×10⁻⁶ of 5/21. Choosing a different optimal law at infinite separation would predict a different leading energy.

### Fixed-shape charge profile

`experiments/fragment_profile.py` uses binary64, with acceptance 2×10⁻⁵ for each one-sided derivative from neighboring charges and 2×10⁻¹⁰ for the chord inequality. It sweeps 89 charges on [0,2], including points 10⁻⁶ to each side of the integer, for three independent fragment pairs. The continuum case uses 11 nodes per interval. Energies and endpoint chords are tabulated in `fragment_charge_profile.csv`; the figure is `figs/fragment_charge_profile.png`.

| Model and fixed shapes | Left slope at 1 | Right slope at 1 | Jump | Maximum sampled chord excess |
|---|---:|---:|---:|---:|
| Soft-Coulomb intervals | −0.77539751 | 0.93041454 | 1.70581205 | 0.000364027 |
| Uniform Hubbard dimers | −1.17157288 | 1.00000000 | 2.17157288 | 2.23×10⁻¹⁶ |
| Asymmetric Hubbard dimers | −1.42765321 | 1.09074555 | 2.51839876 | 0.16978136 |

The slopes also follow independently from single-fragment spectra. In the finite grids each positive shape σₖ uniquely fixes a one-electron inversion potential up to a constant. Set its one-electron ground energy to zero. Let Tₖ be its one-electron kinetic minimum and Aₖ the two-electron ground energy in this gauge. At q=1 both single occupations minimize. Shifting the two potentials by constants while preserving this sector as a ground sector gives the supporting slopes from T_A−T_B−A_B through T_A−T_B+A_A. These are the endpoints of the subgradient because any supporting potential must support the one-electron shapes, fixing its nonconstant part. The adjacent finite differences agreed with these spectral values within 4.44×10⁻⁷. The kink survives relaxation of conditional shapes. Straight segments for the uniform Hubbard example result from site symmetry; a general fixed-shape charge path can bow below its integer chord.

### Scaled finite-order witnesses

`experiments/fragment_scaling.py` uses the phase-1 relocation geometries. Write Δ for the alternating difference with the all-near configuration positive. Each blob is a normalized smooth compact orbital squared, of radius 1/10, with total electron number two. In one dimension use nγ(x)=γ n(γx) and softening ε=1/γ. This gives the Coulomb scaling exactly: wε(r/γ)=γw₁(r), while the kinetic term scales as γ². For the fixed-softening Hamiltonian the interaction remains bounded at large γ, so its high-density behavior cannot test Coulomb homogeneity.

The continuum bounds below use exact rational primal and dual LP certificates for the interaction, with square-root endpoints rounded outwards to 10⁻³⁶. The LP uses unordered pair masses with exact prescribed marginals and permits double occupancy. The lower cost is the smallest kernel value on each support pair. The upper bound uses symmetric product orbitals with the feasible pair masses and the largest kernel value on each pair. Their kinetic energy equals T_W since the configuration rectangles have disjoint interiors. The common kinetic energy cancels in Δ. The resulting two-sided bounds hold at **every γ>0**, for both searches. The table's interval endpoints are rounded outwards. The final column is a lower bound, rounded down, on the limiting worst-case relative error for any functional of order below k, with this fixed geometry. The denominator used is the sum of all positive corner energies, which suffices because ΔG=0.

| Relocated blobs k | Certified ΔF/γ | Lower bound as γ→0 |
|---:|---:|---:|
| 2 | [0.20774537, 0.25535825] | 0.62210 |
| 3 | [0.08163407, 0.09602538] | 0.70580 |
| 4 | [0.04242824, 0.04786756] | 0.76537 |
| 5 | [0.02569043, 0.02823212] | 0.80329 |
| 8 | [0.00917003, 0.00969842] | 0.86415 |

An independent three-node-per-blob, two-electron inversion checks the k=3 family at every corner. The signed ΔF/γ was about 0.08707810 at γ=10⁻⁵, 0.08835956 at γ=1 and 0.08835959 at γ=10³. The binary64 primal and dual results include an outward numerical allowance of 128 machine epsilons times an energy-norm scale per corner; the rational continuum bounds above are independent of these inversions. The largest-width grid bracket was below 6.3×10⁻⁷. Thus linear order in γ is resolved at high density, while at low density the signed difference remains comparable even to the sum of all corner energies. `fragment_scaling.csv` and `fragment_scaling_grid.csv` give both sets of results.

The sharp dilute worst-case relative-error supremum is at least one when geometry as well as density scale can vary. Let H denote the all-near energy and S the sum over all other corners. Cancellation gives a worst relative error of at least (H−S)/(H+S). The forced near pair gives H≥γB, and S≤(2ᵏ−1)(γ²T_W+γ/(D−2a)). Taking D large, then γ small, makes S/H arbitrarily small. The zero functional attains the matching minimax upper bound of one. The script checks exact rational parameter choices for k=2,3,5,8 and target fractions 0.9, 0.99, 0.999 and 0.9999. Its kinetic bound follows directly from the compact bump derivative, T_W<128/a². The same dilute bound applies at fixed softening one when γ≤1 because the rescaled kernel then dominates the unit-softening lower estimate and is bounded above by the ordinary inverse distance on separated supports.

**True three-dimensional Coulomb check.** `experiments/fragment_scaling.py` also embeds the centers on an axis in three dimensions and uses the actual 1/r kernel. Both LP certificates use exact fractions and zero tolerance. The upper trial permits only distinct-blob pairs, avoiding a singular same-blob upper cost; the lower LP permits every pair. For k=3 the outward interval for ΔF/γ is [0.08978255, 0.11000789] at every positive γ. The resulting lower bound on the dilute worst relative error for this fixed geometry is 0.69253. At k=8 the corresponding interval is [0.00925807, 0.00980274] and the relative lower bound is 0.86395. `fragment_scaling_coulomb.csv` retains the exact rational coefficients for all five orders. These certificates apply to the actual continuum functionals without a finite-difference approximation.

### Additional theory-ledger checks

`experiments/fragment_claims.py` checks the occupation examples, integer-sector hull and witness inequalities by exact rational or radical arithmetic with zero tolerance. With K=N=2 the two proposed marginal rows each have mean one but fail the required reversal relation. For N=3 and charges (1,¾,½,½,¼), the interval sampler has breakpoints 0, ¼, ¾, 1 and exactly the prescribed marginals with no duplicate fragment. The equally spaced sub-unit examples give the exact leading coefficients ¾ and ⅘. The three- and four-electron lattice cases D, E, F give exact leading coefficients 23/10, 1 and 83/20. Their scaled full-ED excesses at R=10⁶ agree within 7.97×10⁻¹⁰ (binary64 comparison, tolerance 5×10⁻⁸). The relaxed uniform-dimer hull has slopes −4+2√2 and 1. The prescribed multi-bump fixed-shape example gives a strict integer-chord gap of at least 1/(24a) from exact support bounds. For orders 1,2,3,7 the requested absolute-error margins and relative guarantees of ⅓ and 9/11 pass at the indicated scales.

The same script checks the additional orbital-encoding example at 55 decimal digits (norm/pairing tolerance 10⁻⁴⁸). Symmetric Gram orthonormalization of two overlapping real Gaussians preserves their orbital span. Taking the real part of a spin-summed complex spatial density matrix preserved the density at every sampled coordinate and preserved trace two. Its eigenvalues were 0.528595479 and 1.47140452, inside the spatial Pauli interval [0,2]. At dilation 3.7, direct quadrature in physical coordinates gave the nuclear pairing −6.618470282465025, agreeing with the analytically integrated undilated matrix multiplied by 3.7.

### Phase 2 reproduction and retro

Each `fragment_*.py` entry point runs with the project's virtual-environment interpreter. Run `fragment_lattice.py` before `fragment_precision.py` and `fragment_claims.py` to regenerate their full-ED comparison table. `fragment_dual.py` contains the shared inversion routines. The continuum, charge profile, optimal-face and scaling scripts run independently. Binary64 reference runs used single-threaded BLAS.

1. Preserving separate fragment-potential offsets resolves fractional occupations on a degenerate ground face. A single eigenvector can miss the target density there. Independently feasible states and full-system diagonalization checked both sides of the inversion.
2. The charge slope and the first inverse-distance correction probe different degeneracies. Conditional densities can relax along a fixed-shape charge path. At fixed density, different optimal occupation laws can have different electrostatic coefficients.
3. The high-density scaling experiment requires a stated interaction convention. Co-scaling the one-dimensional softening reproduces Coulomb homogeneity; the independent three-dimensional rational bounds remove this modeling choice from the physical conclusion.

## Phase 3

### Pure and ensemble dissociation on finite lattices

The tests below use spin-independent complex hopping and spin-summed site densities. They examine the finite-lattice counterpart of the general-charge question in the fragment theorem.

**An exactly solvable gap.** All parameters and radicals in this example come from `purity_gap.py` (exact arithmetic, tolerance zero, 75-digit decimal evaluation). Use a doubly occupied core site and one valence electron. The valence lattice has three primary sites and four auxiliary sites per primary pair. All fifteen valence densities are 1/15. In the site representation take the spin-independent one-body operator H=A†A. Each row of A forms the difference between the auxiliary amplitude and (uᵢ+z uⱼ)/√2, with z running over exp(iπ/4) times {1,−1,i,−i}. An on-site diagonal can equivalently be subtracted from H and from both density-constrained energies. The core density fixes its unique two-electron state.

For a pure state, divide each site amplitude by √(1/15). The result is a unit two-component spinor at each site. Optimize the four auxiliary spinors of a pair independently by aligning each with its prescribed primary sum. Opposite phases together cost f(x²)/15, where x is one real quadrature of the overlap of the primary spinors and f(s)=4−2√(2+2√(1−s)). The sum of the six squared quadratures equals the sum of the three squared pair overlaps. The three-primary Gram matrix has trace three and rank at most two, so the sum is at least 3/4. The function f is increasing and convex. Jensen's inequality gives the exact lower bound 6f(1/8)/15, attained by three real unit spinors at angles 0, 2π/3 and 4π/3. Three mutually orthogonal primary directions instead give zero energy at the same density as an ensemble. In this energy convention,

$$
F_L=0,\qquad F_{LL}=g=\frac45\left[2-\sqrt{1+1/(2\sqrt2)}-\sqrt{1-1/(2\sqrt2)}\right]
=0.02604626377785130168\ldots .
$$

The same script independently optimizes arbitrary complex amplitudes on all valence sites with 16 deterministic random starts. It uses binary64 and accepts a best feasible energy within 10⁻¹⁰ of the radical. All starts reached it within 4.1×10⁻¹⁵. Site-density and explicit-state energy checks use absolute tolerance 4×10⁻¹³. Per-start values are in `purity_gap.csv`.

**When spectators close the gap.** The following are exact fixed-total, decoupled searches from `purity_gap.py` with zero algebraic tolerance. The spectator is a single site with zero one-body energy. A nonnegative Hubbard penalty can be added on a singly occupied spectator. At saturated double occupancy we take its internal energy to be zero (a Hubbard term there would add the same constant to both columns).

| Fragment charges | Total electrons | Pure decoupled minimum | Ensemble minimum |
|---|---:|---:|---:|
| (3,0) | 3 | g | 0 |
| (3,1), free spectator spin | 4 | 0 | 0 |
| (3,2), closed-shell spectator | 5 | g | 0 |
| (2+q,1−q), 0<q<1 | 3 | qg | 0 |

Zero energy requires three mutually orthogonal primary directions. An isolated pure valence electron has only two spin components. With a spectator spin, the joint spin space has dimension four and contains the three required directions. The script explicitly builds the joint wave function and verifies every site density. Two spectator Schmidt states are necessary and sufficient in the fixed single-occupation sector. The least spectator entropy in that sector is the binary entropy of 1/3, or 0.91829583405449 bits (80-digit evaluation). Indeed the spatial reduction is I/3 on the three orthonormal kernel orbitals. The largest possible spectator eigenvalue is at most 2/3, since at most two orthogonal spin columns fit under any fixed spectator vector. The constructed state attains eigenvalues (2/3,1/3). A doubly occupied single site has one spin-singlet state, so the global pure search factors. For fractional charges with three total electrons, the one valence electron is either on the cluster or on the spectator. The spectator is vacuum in the cluster-occupied sector, so conditional on that event the cluster state is pure. Its weight q multiplies both its densities and its energy. At (5/2,1/2) the exact gap is 0.01302313188892565084. Fractional occupation of a remote site alone does not supply a spin partner in the occupied cluster sector.

**Connected fragment with interior densities.** `purity_connected.py` checks a fifteen-site variant without a saturated core site. Let V collect the three orthonormal kernel orbitals from the construction, c a normalized vector orthogonal to V, and h=I−VV†−2cc†. Its spatial spectrum is −1,0,+1 with multiplicities 1,3,11. The script gives c explicitly. The three-electron ground energy is −2. Prescribe site densities 2|cᵢ|²+1/15. In every pure ground state the pair filling c leaves a valence spatial matrix R of rank at most two. For any traceless Hermitian D the squared norm of diag(VDV†) is at least ‖D‖²/25 in Hilbert–Schmidt norm. This follows by adding the squared primary diagonals and the four squared quadratures per pair. The map has squared singular values 1/25 and 2/25. Taking D=R−I/3 gives squared density error at least 1/150. If a feasible pure state has weight p outside the ground space, the trace-distance bound for the site-occupation POVM nᵢ/3 puts its density within 6√p in ℓ¹ of the normalized ground projection. The excitation gap is one. Consequently the pure energy exceeds −2 by at least 1/5400. A spectator spin gives the ensemble value −2 exactly. The full 4,060-determinant matrix returned maximum ground-vector residual below 3.4×10⁻¹⁶ and purified density error below 1.3×10⁻¹⁵. A feasible determinant bounds the isolated pure excess above by 0.200393 (rounded up). These matrix checks use binary64, tolerance 4×10⁻¹³. The analytic lower bound uses exact constants and zero tolerance.

**An ordinary repulsive Hubbard graph.** `purity_hubbard.py` uses unit real hopping on the connected line graph of the complete graph on six vertices. There are fifteen sites, one for each edge. Adjacency means sharing a vertex. At three electrons prescribe the uniform site density 1/5. At zero repulsion the unique constant orbital has energy −8, the next five orbitals have energy −2, and the remaining nine have energy +2. Filling the constant orbital twice leaves an open shell with five spatial directions, ground energy −18, and first excitation gap four. The site-permutation average of a ground state realizes the uniform ensemble density, also at positive U.

To see the obstruction, write B for the unsigned edge–vertex incidence matrix. The open-shell projector is P=B(I−J/6)Bᵀ/4. The Gram matrix of its projected site observables has entries Pᵢⱼ² and eigenvalues 1/3, 1/24 and 1/8 with multiplicities 1, 5 and 9. These nonzero eigenvalues account for the whole fifteen-dimensional space of real symmetric shell matrices. A pure ground state has two complex spin columns, so the real part R of its spatial reduction has rank at most four. Its squared distance to I/5 is at least 1/20. Its squared site-density distance to the uniform ensemble is therefore at least 1/480. The same projection and trace-distance argument gives ground-space loss at least 1/17280, and pure energy excess at least 1/4320. Adding nonnegative on-site repulsion can only raise the pure energy. The free uniform ensemble trial has mean double occupancy 2/15. Hence the pure–ensemble gap is at least **1/4320−2U/15**, strictly positive for 0≤U<1/576. All projector eigenvalues and rational bounds are checked exactly with zero tolerance. This gives a flux-free interacting example at U=1/1152 with a certified gap of **at least 1/8640**. A closed-shell single-site spectator preserves this strict inequality.

The same script verifies an explicit one-spectator-spin purification of the uniform free graph density. It has energy −18, with spectator weights 4/5 and 1/5. In the decoupled problem the supporting chemical potential −2 supplies a common lower bound even when the singly occupied spectator is allowed to fluctuate in particle number at fixed mean. The interacting uniform ensemble energy at U=1/1152 was −17.9998842658373 (binary64 sparse diagonalization, residual tolerance 2×10⁻¹¹). The CSV `purity_hubbard.csv` includes the independent feasible determinant upper bound. These graph results exhibit strict lattice gaps; a Coulomb continuum counterexample would require a separate argument.
