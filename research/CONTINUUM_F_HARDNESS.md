# A scalar continuum functional evaluator would give classical witnesses for a QMA-hard energy problem

**Verdict, 4 December 2026.** Yes for a specific finite input encoding of the *full continuum*, fixed-particle-number ensemble functional. The September unit-charge construction supplies a finite-space YES trial state, an effective description of its orbital space and a large enough physical promise gap. The state itself need never be computed. The proposed occupation bound needs a spin index. At half filling, imposing $0\le D\le I_m,\ \operatorname{tr}D=m$ on the matrix of the $m$ *spatial* modes forces $D=I_m$. The construction gives no such restriction on its trial densities.

## Statement to use

Fix the kinetic operator $-\frac12\sum_i\Delta_i$, the unit Coulomb repulsion and spin multiplicity two. Write $F_{L,N}$ for the exact canonical ensemble constrained search in the entire continuum over states with scalar, spin-summed density $n$. Particle number varies across inputs. Let $s$ denote the bit length of the hard spin source instance (at least two). Run the deterministic unit-charge reduction, retaining its rational scale $\lambda$, rational planar centers $u_1,\ldots,u_m$ and fixed well prescription below. These give $m=\mathrm{poly}(s)$ real orthonormal physical spatial orbitals $b_i$. Put $N=m$.

Suppose one uniform deterministic algorithm takes this finite orbital descriptor and a rational real symmetric matrix $D$ satisfying
$$
   0\preceq D\preceq 2I_m,\qquad \operatorname{tr}D=N,\qquad
   n_D(x)=\sum_{i,j=1}^m D_{ij} b_i(x)b_j(x).
$$
On polynomial-bit inputs from these families it returns a rational estimate of $F_{L,N}[n_D]$ in polynomial time, with absolute error at most $1/16$ Hartree. An evaluator with inverse-polynomial error in input length suffices if its guarantee reaches this tolerance on the family (one may handle finitely many small lengths separately). Equivalently, a precision-parameter evaluator can be called at $1/16$, or at smaller inverse-polynomial tolerance. Then **$\mathrm{PromiseQMA}\subseteq\mathrm{PromiseNP}$**, hence the corresponding language inclusion. This is a classical nondeterministic reduction with a pointwise evaluation subroutine. It gives no deterministic many-one hardness classification of the evaluation of a prescribed single density.

The spin-orbital version in the question works with $2m$ orthonormal functions $\chi_{i\tau}(x,\sigma)=b_i(x)\delta_{\tau\sigma}$, trace $m$ and upper occupation bound $I_{2m}$. Contract the transverse spin index in the density: $D_{ij}=\sum_{\sigma}\gamma_{i\sigma,j\sigma}$ for real matrices. All queries below can take $\gamma=(D/2)\oplus(D/2)$ in spin-major order. Exact rational entries suffice in both conventions. The “explicit orbital” assumption means the descriptor denotes exact functions by a fixed evaluation rule, including the Gram correction. A table of rounded function samples or of rounded, nonorthogonal coefficients would be a different oracle interface.

## What the preprint supplies

Page numbers refer to the printed pages of the [unit-charge primary preprint, 24 September 2026](https://raw.githubusercontent.com/openai/math/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf).

| Input to the argument | Exact source location and content |
|---|---|
| Hard source and NO bound | §1.1, Table 1 and Theorem 1, p. 2; §2, pp. 3–4. The target is the full antisymmetric spinful continuum, with distinct rational unit nuclei, unary particle number, electronic energy only and rational thresholds $a<b$. The general decision gap is at least $1/L$ for target length $L$. The reduction produces $\Delta=b-a\ge1$. NO gives $E_0\ge b$ in the entire form domain. |
| Finite fermion model | §3.1, Eq. (1), p. 5; §§4.1–4.3, Eqs. (C), (2), (3), pp. 7–10. There are $m$ sites and $m$ electrons in $2m$ spin modes. The penalty has singly occupied kernel. Virtual double occupancy and hopping produce the spin coupling with denominator $U-v_{ij}$. The trial space is the whole $m$-electron exterior power of the modes. Simply assigning one electron to each localized orbital discards the virtual sector. |
| Exact basis and scaling | §§4.1, 4.3–4.4, pp. 7–10; §5.2, p. 12, immediately before Prop. 3; §§8.1–8.4, pp. 19–21. Fixed well, rational centers and polynomially large rational dilation. The Gram matrix is close to the identity. The centers and scales are intermediate data computed by the reduction. Its final molecule input does not include them. |
| Point nuclei | §6.1, p. 14; Prop. 4, Eq. (7), p. 15; compressed kernel $K_{ij}$, pp. 15–16. The form comparison and the stronger projected comparison include rounding the physical nuclear positions. The verifier uses the actual output rationals, including that rounding. |
| Finite trial and physical thresholds | §7, pp. 16–17; §7.1, Prop. 5, Eq. (8) and last sentence of proof, p. 17; §7.2, Prop. 6, Eq. (9), p. 18; §7.3, Eq. (10), pp. 18–19. The projected energy is a finite minimum. Prop. 5 bounds its deviation from the continuum infimum in *dilated and shifted* units. §7.3 supplies the physical scale and margins. |

### Physical upper bound on a YES trial

Let $E_\Pi$ be the minimum in the preprint's shifted, dilated operator on the exterior power. Let $e_\Pi=\lambda^2[m(C_H+e_*)+E_\Pi]$ be the corresponding physical energy. The same formula with $\inf\operatorname{spec}H$ in place of $E_\Pi$ gives $E_0$. Eq. (8) implies
$$
       0\le e_\Pi-E_0\le p(s,\log\lambda)\lambda^{2/3}.
$$
In particular, a small error in Eq. (8) does **not** imply a small absolute physical error. Write $\gamma_s=\min(1,b_s-a_s)$ for the normalized source gap and $\tau$ for the inverse-polynomial hopping scale. Section 7.3 (p. 19, after Table 2) gives
$$
  \Delta\ge(7/16)\lambda\tau^2\gamma_s,\qquad \lambda\tau^2\gamma_s\ge8.
$$
Thus $(e_\Pi-E_0)/\Delta\le(16/7)p(s,\log\lambda)\lambda^{-1/3}/(\tau^2\gamma_s)$. Choose the fixed scale constants in §4.4 and §8.1 large enough that this is at most $1/8$, alongside the paper's bounds. This is one additional inequality of precisely the permitted fixed-exponent kind. It preserves the deterministic polynomial reduction and all threshold margins. On a YES source, $e_\Pi\le a+\Delta/8$, stronger than the requested $a+\Delta/4$. There is also a direct check independent of the sign of the complement estimate. The proof of Prop. 6 compares $\lambda E_\Pi$ with $E(H_d)$ before adding the complement error. Choose its bound at most $\tau^2\gamma_s/100$. Eq. (1) contributes $4\tau^2\gamma_s/100$ and Eq. (3) contributes $2\tau^2\gamma_s/100$ in the same units. With $\mathcal A$ the affine physical energy map called $F$ in Eq. (10), a YES trial consequently obeys $e_\Pi\le\mathcal A(a_s)+(7/100)\lambda\tau^2\gamma_s$. The output threshold obeys $a\ge\mathcal A(a_s)+(1/4-1/32)\lambda\tau^2\gamma_s$, so the trial even lies below $a$. No continuum ground eigenvector, preparation algorithm, polynomial determinant expansion or electronic spectral gap is used.

The verifier is for the original hard spin source, composed with its known reduction. It reruns that reduction and keeps the centers. The argument does not reconstruct centers from an arbitrary list of nuclei or put every instance of the full continuum energy problem in NP.

## Orbital data and the nuclear matrix

In $y=\lambda x=(r,z)$, let $f(r)=(1-|r|^2)_+^{16}$, $\varphi=(-\Delta_r+1)^{-1}f$, $\phi=\varphi/\|\varphi\|_2$, $g(z)=(\omega/\pi)^{1/4}e^{-\omega z^2/2}$, $\omega=\sqrt{4\pi\rho}$, for the fixed positive integer $\rho$ of §5.1. Set $\psi_i(y)=\phi(r-u_i)g(z)$, $G_{ij}=\int \psi_i\psi_j$ and $S=G^{-1/2}$, the positive inverse square root. The exact orthonormal orbitals are
$$
          b_j(x)=\lambda^{3/2}\sum_i\psi_i(\lambda x)S_{ij}.
$$
The rational tuple $(m,\lambda,u_1,\ldots,u_m)$ and the fixed rule suffice. Section 8.2 gives a regular heat-kernel quadrature for $\varphi$ with substitution $t=s'^2$, and polynomial cutoffs and grids for the normalization and other integrals. This is an explicit computable function prescription. An elementary closed-form antiderivative is unnecessary. [§§4.1, 5.2, 8.2, pp. 7–8, 12, 20](https://raw.githubusercontent.com/openai/math/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf#page=20)

For the actual physical $v(x)=-\sum_{\alpha=1}^M|x-R_\alpha|^{-1}$, compute
$$
  A_{ij}=-\lambda\sum_{\alpha=1}^M\int_{\mathbb R^3}
        {\psi_i(y)\psi_j(y)\over |y-\lambda R_\alpha|}\,dy,\qquad V=SAS,\qquad
  \int vn_D=\operatorname{tr}(VD).
$$
This coefficient is the external potential alone. Using the hopping matrix from §5.3 would also include kinetic energy and scalar shifts. The following details extend the paper's numerical procedures to the verifier.

1. Cap each inverse distance at $\epsilon^{-1}$. For a bounded product $h=\psi_i\psi_j$, the one-center absolute error is at most $2\pi\|h\|_\infty\epsilon^2$. Translation of the nucleus changes no constant. After capping, truncating to a polynomial box containing the orbital centers with a polynomial margin costs at most $\epsilon^{-1}\int_{\rm outside}|h|$; §4.1 gives exponential/Gaussian tails. The capped kernel is globally Lipschitz with constant $\epsilon^{-2}$. On the box the integrand has polynomial bounds on its size and Lipschitz constant. Riemann sums in fixed dimension, using §8.2 for each orbital, achieve any inverse-polynomial absolute precision in deterministic polynomial time. Take per-integral error smaller than the desired entry error divided by $\lambda M$, allowing guard factors. Counts, domain lengths, amplification factors and precision reciprocals are polynomial in $s$. Apply the same smooth quadrature to $G$. No assumption of separated Coulomb singularities is needed for this computation.
2. By §5.2, $ \|G-I\|_{\rm op}\le p(s,\log\lambda)\lambda^{-0.8}\le1/2$ at the chosen scale. Approximate $S$ by the binomial series for $(I-(I-G))^{-1/2}$. Coefficients $\binom{2k}{k}4^{-k}\le1$. $O(\log(1/\epsilon'))$ terms suffice for operator error $\epsilon'$ with fixed spectral margin. Compute $G$ to polynomial guard precision so the approximate matrix stays within $3/4$ of $I$; telescoping matrix powers bounds the propagated error by a constant times the Gram error. Rational matrix operations with polynomial guard bits suffice. $\|A\|$ is polynomial, by the entry bounds above or translated Hardy, so the two matrix multiplications preserve inverse-polynomial accuracy with polynomial guard factors.
3. For example, target operator error $\|\widehat V-V\|\le 1/(16N)$. Entrywise accuracy $1/(16Nm)$ suffices for this final matrix. Then $|\operatorname{tr}((\widehat V-V)D)|\le1/16$ since $D\succeq0$ has trace $N$. The result is a rational approximate pairing. The underlying density descriptor continues to denote the *exact* orthonormalized orbitals.

## A polynomial-bit certificate, including boundary occupations

Use the spinful $d=2m$ space. Any Hermitian contraction $0\preceq Q\preceq I_d$ with trace $N$ is the 1RDM of a canonical ensemble in its exterior power. Indeed the eigenvalue polytope $0\le q_j\le1,\sum q_j=N$ has only zero–one vertices: two fractional entries allow opposite perturbations, and a single fractional entry is incompatible with integer trace. A convex decomposition therefore lifts to a mixture of $N$-orbital determinants. They are finite-kinetic-energy continuum states. Conversely every such 1RDM obeys the contractions by the fermionic occupation bounds. A spatial $D$ in the stated domain lifts to $(D/2)\oplus(D/2)$.

There is a known polynomial bound $K\ge1+\|H_{\rm phys}|_{\Pi}\|$, where the norm here and below means the *compressed form matrix*. For instance the raw translates have a fixed gradient norm in $y$, and $\|S\|\le\sqrt2$, so a normalized one-electron orbital in their physical span has gradient norm at most $L_1=C\lambda\sqrt m$, also allowing both spins. This gives $\|\nabla_i w\|\le L_1\|w\|$ for every many-electron vector in the span (apply the single-particle bound on each fiber in the other coordinates). Translated Hardy and Cauchy–Schwarz give absolute nuclear expectation at most $2NM L_1$ and repulsion expectation at most $N(N-1)L_1$ on unit vectors. Add $NL_1^2/2$ for kinetic energy. A fixed rational upper bound on the well constant $C$ can be hardwired: $\|\nabla\varphi\|_2\le\|f\|_2$ by the resolvent multiplier, $\|\varphi\|_2>0$ has a fixed computable lower bound by the positive heat integral, and the Gaussian gradient is explicit. These give a rational polynomial majorant $K$ independent of the unknown trial vector.

Choose a minimizing vector of the compression with physical energy $e_\Pi$. Its spatial spin trace $D_*$ is real symmetric after averaging its state with its complex conjugate, which preserves energy in the real spin basis. Averaging over the spin flip and the relative spin phase (or over spin rotations) gives an ensemble of the same energy whose spin 1RDM is $Q_*=(D_*/2)\oplus(D_*/2)$. The Hamiltonian and trial space have these symmetries. This step permits queries in the smaller real spin-balanced class even if the trial vector has arbitrary total spin.

Here is the rounding directly in spatial coordinates. Put
$$
  \theta=\min(1/2,\Delta/(16K)),\qquad
  \widetilde D=(1-\theta)D_*+\theta I_m.
$$
Round the independent upper-triangular real entries to a dyadic mesh $h\le\theta/(8m)$, mirror them, and set the last diagonal by the exact trace. The last diagonal incurs at most $(m-1)h$; each off-diagonal error is at most $h$. Consequently $\|\widehat D-\widetilde D\|_{\rm op}\le2mh\le\theta/4$. The residual $D'=I_m+(\widehat D-\widetilde D)/\theta$ has trace $m$ and eigenvalues in $[3/4,5/4]$. It lifts to an ensemble in the trial space by the determinant argument. Mixing that ensemble with the trial ensemble with weights $\theta,1-\theta$, respectively, gives exactly $\widehat D$ and energy at most
$$
     e_\Pi+2K\theta\ \le\ a+\Delta/4 .
$$
In particular the supplied density itself has a feasible rational matrix, with $O(\log m+\log^+(K/\Delta)+1)$ fractional bits per entry. Only this small matrix needs to be guessed. No continuity of $F_{L,N}$ at boundary densities has been assumed.

## Verifier and scope

On a source instance, run the reduction with its intermediate orbital descriptor. Guess a matrix of the specified length. Check symmetry, trace and the two positive-semidefinite inequalities by exact rational polynomial-time arithmetic. One implementation tests the monic characteristic polynomials of $-D$ and $D-2I$ for nonnegative coefficients. Their roots are real, so this condition is equivalent to no positive root, including the singular boundary cases. Determinant evaluation and interpolation after denominator clearing have polynomial bit complexity by the minor bounds. For a valid guess, compute the nuclear pairing to $1/16$, call the hypothesized continuum evaluator to $1/16$, and accept if their sum is at most $a+\Delta/2$.

* **YES.** The rounded witness has a continuum trial ensemble with this scalar density and energy at most $a+\Delta/4$. The exact $F_{L,N}[n]+\int vn$ can only be smaller. The estimate is at most $a+\Delta/4+1/8<a+\Delta/2$ since $\Delta\ge1$.
* **NO.** Every feasible guess denotes a continuum ensemble-representable density. For any state with that density, the external energy is $\int vn$ and the full energy is at least $E_0$. Taking the infimum over its fiber gives $F_{L,N}[n]+\int vn\ge E_0\ge b$. The estimate is at least $b-1/8>a+\Delta/2$. This uses the global variational principle, even when the full continuum infimum is unattained. [Lieb 1983](https://doi.org/10.1002/qua.560240302); [Lewin–Lieb–Seiringer, §§2–3](https://arxiv.org/pdf/1912.10424)

**Dependencies and outstanding limits.** This is a deduction from the unit-charge paper's specific construction and quantitative lemmas, beyond the bare statement of Theorem 1. It applies to a varying $N$, a variable exact orbital descriptor, and one universal internal Hamiltonian. An evaluator restricted to a different basis, only densities known in advance to be ground-state densities, fixed $N=2$, fixed machine-precision grids, or strictly diagonal occupation inputs lacks the stated guarantee. The exact 1RDM of a near-optimal pure state can be irrational; representability and the mixture proof bridge that gap for the ensemble functional. No separation of complexity classes or unconditional lower bound has been established.

The source was released as a model-generated research preprint. Family 275 documents a Lean formalization for the electronic **energy hardness theorem**; the comparator contains the physical energy promise problem. The rational density encoding, nuclear-pairing algorithm for these queries, and witness transfer above are separate arguments. No peer-reviewed version was verified and no independent end-to-end Lean build or reproduction of the gadget reduction was performed for this note. [Release](https://github.com/openai/math#readme) · [formalization scope](https://github.com/openai/math/blob/main/lean/docs/275.md) · [comparator](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ContinuumCoulombHardness.lean)
