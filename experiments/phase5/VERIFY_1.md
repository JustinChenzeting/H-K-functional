# VE R1 — spin lift, local field and pooling repair

**Verdict [Proved here].** I find the four statements valid with the qualifications below. The spin lift preserves the entire spatial law. The field lemma controls an inverse **first** power on local contacts. The repair produces a **new** law at the same one-body density. For a fixed unit-mass shape and $n=Nf$, $VP_4/I$ grows as $N^{2/3}$. These results leave the all-density Thomas–Fermi bound open.

## 1. Spin lift

**[Proved here]** In `lem:extensive-spin` (`extensive.tex`, lines 71–135), take integer $N\ge3$, a permutation-symmetric probability density $P$ on $(\mathbb R^3)^N$, first marginal $n/N$, and $s=\sqrt P\in H^1$. Take a fixed real radial $g\in C_c^\infty(B_1)$, $\|g\|_2=1$. With $D(P)=\|\nabla_Xs\|_2^2/2$ and $S_k=\mathbb E_P\sum_i d_{i,k}^{-2}$, the excess kinetic energy is at most
$$
 (32A_g+4B_g)S_2,\qquad A_g=\|\nabla g\|_2^2,\quad B_g=\|(3/2+y\cdot\nabla)g\|_2^2.
$$
There is no coupling, Coulomb comparison, minimum, or density-contrast assumption. The output is a spin-½ ensemble, potentially countable rank. For $N=1,2$ a direct one-particle or singlet lift has zero overhead; the second neighbor is undefined.

**[Proved here]** With packet radius $a_i=d_{i,2}/4$, the third order statistic of all center distances is 1-Lipschitz in the test point. Intersecting balls therefore give $3|x_i-x_j|\le2\min(d_{i,2},d_{j,2})$. Every overlap uses the unique strictly closer neighbor, so the components are singletons or pairs. This includes tangencies. Distinct components are locally separated; a pair may split without invalidating its two-vector estimate. The spin-summed squared wedge norm for a pair is $4-2|\langle b_i,b_j\rangle|^2\ge2$. Its unnormalized squared derivative costs at most eight times the sum of the two packet derivative squares. After normalization the factor is four. Between components the real unit arrays have zero derivative cross terms, even if their widths depend on the same position. This removes any factor from the number of spin strings.

**[Proved here]** The configuration-space Lipschitz constant of $d_{i,2}$ is $\sqrt2$, giving $|\nabla_X a_i|^2\le1/8$ a.e. Radial parity cancels the translation–dilation cross term. Each packet contributes at most $(16A_g+2B_g)d_{i,2}^{-2}$, followed by the factor $4/2$ from normalization and kinetic convention. Expanding $sV$ in a fixed auxiliary basis gives antisymmetric physical spinors with total squared norm $P(X)$ pointwise a.e. This preserves every spatial interaction expectation. The auxiliary Hardy sum in `th:diag-rep` satisfies $S_2\le2\mathbb E\sum_{i<j}|x_i-x_j|^{-2}\le4ND(P)$. Its $N$, and the collision cutoff constant at fixed $N$, enter only the dominated-convergence proof of global $H^1$. Neither survives in the excess energy coefficient.

## 2. Local field and first contact

**[Proved here]** `lem:t3d-field` (`inhom12.tex`, lines 53–99) uses three-dimensional bare Coulomb and the marked one-body densities $n_j=n\chi_j^2$ of `th:t3-localization`. Here $N\ge2$, $R(x)$ is the first radius enclosing mass one, $R_j=R(c_j)$, and the support of mark $j$ is within $R_j/4$ of its center. Mark $j$ sets the shell radius $b=R_j/16$. The field estimate needs $U(P)\le H[n]$; it uses no Fisher bound on the input law itself. At positive coupling a marked minimizer meets this condition since the independent marked product attains the kinetic floor $\sum_j T_W[n_j]$ and has interaction $(1-1/N)H[n]$. The marks need only have the prescribed marginals for the field calculation.

**[Proved here]** Write $L=H[n]-\mathcal C(\mathbb ES,\mathbb ES)/2$. Newton's shell formula bounds a smeared pair by both $1/d$ and $1/\max b$; it agrees with $1/d$ outside shell overlap. Thus the loss per pair is nonnegative and at least $1/(2d)$ for $d\le\max(b_i,b_j)/2$. Expansion of the centered quadratic form gives
$$
 \mathbb E\mathcal C(S-\mathbb ES,S-\mathbb ES)
 +\mathbb E\sum_{i<j}\mathbf1_{d\le\max(b_i,b_j)/2}/d
 \le 2(U-H)+\mathbb E\sum_i b_i^{-1}+2L.
$$
With $M$ the centered maximal operator and $\omega=4\pi/3$, the self sum is at most $20\int n(\omega Mn)^{1/3}$. Charge each lost mean pair once to its larger shell. At this endpoint $2b\le R(x)$, so the mass in a truncated ball of radius $v$ is at most $\min(1,\omega v^3Mn(x))$. Integration against $dv/v^2$ gives $L\le(3/2)\int n(\omega Mn)^{1/3}$. Hence one admissible field-plus-contact coefficient is $23\omega^{1/3}\|M\|_{4/3\to4/3}^{1/3}$ times $P_4=\int n^{4/3}$. Coulomb positivity is used when discarding the centered square. The dimension-three strong maximal inequality is [Imported]. [Strong maximal inequality, Theorem 4.1](https://www.math.uchicago.edu/~may/VIGRE/VIGRE2005/Fefferman.pdf#page=4)

**[Proved here]** Since $b_i\ge R(x_i)/20$, any tagged nearest contact at $d_i\le R(x_i)/40$ qualifies. Choosing one nearest neighbor per tag uses each unordered pair at most twice. The resulting first moment allows arbitrarily short contacts. Dividing it by a length to bound an inverse-square moment requires a lower cutoff on the distances being estimated.

## 3. Pooling and repair

**[Proved here]** In `lem:t3e-pool` (`inhom13.tex`, lines 41–110), the Fisher comparison is with the **joint marked** input energy, summed over mark strings. Selections conditional on the marks and external randomness are position-independent. Marginal Fisher contraction pays the kept coordinates from their original gradients; convexity and homogeneity of Fisher pay $T_W[n_s]+T_W[e]$ from the erased coordinates. A random number of independent inserted draws then costs exactly that much on average. Comparing directly to a spatial law before configuration-dependent marking would miss the marking cost.

**[Proved here]** For $0<m=\int n_s\le N/2$, round $m$ independently of the row to $K\in\{\lfloor m\rfloor,\lceil m\rceil\}$ with mean $m$. With $f=\{m\}$, $\mathbb E K(K-1)=m^2-m+f(1-f)\le m^2$. When trimming is necessary there are at least $N-K+1\ge N/2$ original large points, including for odd $N$. The subsequent random deletion gives $(m/N)n_l\le e\le(3m/N)n_l$, $m/2\le\int e\le3m$, hence $e/\int e\le6n_l/N$. The mean counts of both replacement types exactly recover their erased densities. The singular cases are covered by keeping the original law at $m=0$, and using the product at $m>N/2$.

**[Proved here]** Relative to the original unmarked–unmarked interaction $U_{gg}$, fresh small–small pairs cost at most $mV/2$, fresh small–kept at most $mV$, and every pair touching a fresh large point together at most $18mV$. In the middle estimate first dominate the kept set by the original large set, then use independence of $K$ from that original set. The last estimate uses at most $N-1$ partners, potential at most $6V/N$ per partner, and at most $3m$ such draws in expectation. Thus $C_0=39/2$ suffices in `eq:t3f-pooling`, including the product fallback. For contacts, the new ordered-pair density is bounded by $C n\otimes n$, using these same count bounds and $H_0\le N$ for the count of fresh large points. Cap the tagged probability by one before layer-cake integration. This costs $C\int n(Mn)^{2/3}\le CI$, with $I=\int n^{5/3}$. The retained moment uses the nearest **eligible** unmarked neighbor, with zero contribution if absent.

**[Proved here]** `th:t3f-repair` (`inhom14.tex`, lines 13–127) assumes integer $N\ge2$, symmetric finite-Fisher $P\mapsto n$, $U(P)\le H$, and $V=\|w*n\|_\infty$. The choice $c_*=1/200$ gives $C_0c_*\le1/8$ and $2c_*\le1/40$. Then $a=c_*/V$, $2a\le R(x)/40$ by $R(x)\ge1/V$. The sin/cos marking gradient costs $Ca^{-2}\mathbb E\#\{a<d_i<2a\}\le CP_4/a$. Each marked tag removes an incident pair worth at least $1/(2a)$, counted at most twice. Pooling consequently gives $U(Q)\le U(P)-m/(8a)$. A surviving tag has $d_i\ge a$. Its eligible inverse-square moment is bounded by $(R_i/40)^{-2}+a^{-1}d_i^{-1}\mathbf1_{d_i\le R_i/40}$. Summing and adding fresh pairs gives $S_1(Q)\le C(I+VP_4)$, with $D(Q)\le D(P)+CVP_4$.

**[Proved here]** At positive coupling the exact spatial minimizer has $U\le H$ by product comparison. For $\lambda\le V$ the product branch costs $C(I+\lambda P_4)$ including its moment; this also covers zero coupling. Thus the stated bound uses $\min(\lambda,V)$. For every $n$, $P_4\le N^{1/2}I^{1/2}$ and $V\le C N^{1/6}I^{1/2}$ by splitting the potential. The resulting $N^{2/3}I$ is a genuine loss **in this majorant**. For $n=Nf$, $VP_4/I=N^{2/3}V[f]P_4[f]/I[f]$. This scaling supplies no lower bound on the actual exchange gap.

## 4. Testing candidate lemmas on a finite grid

**[Numerical only]** Run from the project root. CSV goes to standard output. The second command supplies individual site masses, in left-to-right order.

```sh
.venv/bin/python experiments/phase5/lemma_tester.py --nodes 7 --particles 3 4 --couplings 0 4
.venv/bin/python experiments/phase5/lemma_tester.py --masses 0.3 1.1 0.9 0.7 --couplings 8 --cutoff 0.4
```

**[Numerical only]** The chain has $M$ interior sites on $(-4,4)$, Dirichlet endpoints, $h=8/(M+1)$, one-body kinetic $-\Delta_h/2$, and pair cost $1/\sqrt{1+d^2}$, including same-site occupations. The input $n_j$ is a positive site mass summing to 3 or 4. The symmetric basis contains all $\binom{M+N-1}{N}$ occupation states. `gap_stress.solve_sector` optimizes the finite-grid Legendre dual. A positive component-ratio witness supplies the floating-point lower bound. Density matching gives a primal upper bound. The code checks both bounds and the marginal residual before reporting. The reference denominator is $\sum_j n_j^3/h^2+\sum_{j=0}^{M}(\sqrt{n_{j+1}}-\sqrt{n_j})^2/(2h^2)$, with zero endpoint masses.

**[Proved here]** For strictly positive site masses the target lies in the relative interior of the occupation simplex. The finite-dimensional convex ensemble energy has a finite supporting potential there. The tilted hopping matrix is irreducible with nonpositive off-diagonals, so its ground state is unique and strictly positive on all occupation configurations (Perron–Frobenius [Imported]). Consequently pair and triple co-occupancy both have positive probability at every finite coupling. **Both literal lattice moments $S_1,S_2$ are infinite.** The columns `S1_cut` and `S2_cut` use $\mathbb E\sum_i\max(d_{i,k},\delta)^{-2}$, default $\delta=h$; `P_any_dk_zero` is the probability that at least one tag has zero $k$-th distance. The physical cutoff is user-selectable. 

**[Numerical only]** The pilot at two equiprobable sites gave triple-occupancy probabilities $1/4,5/8$ for three and four independent particles respectively.

**[Numerical only]** The Python function `solve(masses, coupling, cutoff)` returns the report, the sorted site configurations, and their density-matched probabilities. Average any symmetric configuration observable against those probabilities once per row. For a bounded observable with range width $L$, `L * tv_error_est` estimates sensitivity to the remaining energy error using the numerical tilted spectral gap. This diagnostic uses floating-point eigenvalues. Energy brackets pertain only to the discrete Hamiltonian. A violated finite-cutoff inequality is evidence against its specified grid counterpart; transferring it to three-dimensional bare Coulomb requires a separate argument.

**[Numerical only]** Default cosine-notch family, parameter 0.5, seven sites, $h=\delta=1$. Largest numerical energy bracket width across these four runs was $6.0\times10^{-10}$; largest site-mass residual was $5.1\times10^{-15}$.

| $N$ | $\lambda$ | $B^\lambda$ | $S_{1,\delta}$ | $S_{2,\delta}$ | $\int n^3+T_W$ | $P(\text{triple occupancy})$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 0.38687407 | 2.369394 | 1.210525 | 1.793124 | 0.0520833 |
| 3 | 4 | 6.78808953 | 2.070172 | 0.669256 | 1.793124 | 0.0006777 |
| 4 | 0 | 0.51583209 | 3.508137 | 2.461299 | 3.849165 | 0.1663773 |
| 4 | 4 | 13.68783481 | 3.441751 | 1.742417 | 3.849165 | 0.0131593 |

**[Numerical only]** On five sites the $N=3$ kinetic, interaction and occupation matrices agreed with the phase-4 projection to $9\times10^{-16}$. At zero coupling both particle counts reproduced the full independent multinomial law on an asymmetric five-site density to $5\times10^{-16}$ per configuration. At $\lambda=4$ an independent dense two-site occupation Hamiltonian at equal masses gave energies 7.087457183758 and 14.157799304136, within the numerical brackets up to rounding. A nine-site cloud profile also passed at $\lambda=16$ and $\delta=0.4$ for both particle counts.

## Retro

1. **Proof reuse.** Cite the marked Fisher comparator and the $VP_4$ loss whenever invoking the repair. Both affect what a later proof may conclude.
2. **Numerical reuse.** Record grid spacing, physical cutoff, and collision probabilities alongside every moment comparison. Comparing across grids at fixed physical cutoff isolates changes in the discretized law.
