# Phase 5 | Ten routes to the spin-½ exchange bound

Write $K[n]=I[n]+T_W[n]$, $I[n]=\int n^{5/3}$, and $U=\langle W\rangle$. All comparisons use canonical ensembles, bare Coulomb in three dimensions, the same integer $N$, and kinetic operator $-\tfrac12\Delta$. [Proved here] The lower bound follows by taking the spin-summed spatial diagonal and using Fisher convexity. The open question is the upper bound, uniformly in both $N$ and $\lambda$.

[Conjecture] Each percentage is my estimate of the chance that the route settles the universal target during phase 5. Proposed lemmas, extensions and kill tests carry this grade. Divergence along a family can refute a universal constant.

**Phase-4 controls.** The failed mechanisms are preserving cell counts (inhom15), conditioning an exchange on its first row (inhom17), copying a common exterior (inhom18), contrast widths (`prop:t3e-dips`), density-only good/bad splitting (`prop:t3f-split`), freezing the six-particle spectators (inhom19), and hard exclusion at the half-mass or fixed-mark maximal-function radius (inhom20–21). Inhom17 already uses a trapped ground state, so its conditional obstruction applies there too.

### 1. Put the density penalty inside the dual energy · 12%

[Proved here] Set $G_C(v)=\inf_m\{B^\lambda[m]+\langle v,m\rangle+C K[m]\}$. The target is equivalent to $E_F(v)\le G_C(v)$ for every dual potential. Take infima for the forward implication. For the reverse, $E_F(v)-\langle v,n\rangle\le B^\lambda[n]+CK[n]$ for every $v$, then take the supremum by Lieb duality [1].  
[Conjecture] At a smooth positive minimizer $m$, put $h=C\,\delta K/\delta m$. Its bosonic amplitude $b$ is stationary at $v+h$. Test $E_F(v)$ with a normalized antisymmetric $bA$ of freely varying density $m_A$. The density error is $\langle h,m-m_A\rangle$.  
**First lemma.** In a box, take $A$ from determinants of low one-body modes of $-(2m)^{-1}\nabla\!\cdot m\nabla-h$, including both spins. Seek $\frac12\int b^2|\nabla A|^2+\langle h,m-m_A\rangle\le CK[m]$ with the *same* $C$. The kinetic term follows by the ground-state transform.  
**Kill test.** In a three-well trap, narrow a neck and compute the normalized quotient over determinants in the lowest $2N$ spin orbitals. Divergence of its minimum relative to $K[m]$ kills this choice of modes.

### 2. Telescope the exchange cost under common heat flow · 10%

[Proved here] Let $n_t=g_t*n$ for the heat kernel $g_t$. Translating **all** particles by the same Gaussian displacement leaves both kinetic and Coulomb expectations unchanged. Mixing yields $F[n_t]\le F[n]$ and $B[n_t]\le B[n]$. Lower semicontinuity gives convergence of both energies at $t\downarrow0$. At fixed $N$, the inhom14 bound $C_N I[n_t]$ gives $\Delta[n_t]\to0$ as $t\to\infty$.  
[Conjecture] **First lemma.** Bound the loss in one octave by $\Delta[n_t]-\Delta[n_{2t}]\le C(K[n_t]-K[n_{2t}])$. Summation over $t=2^j$ gives the target. Try differentiating the two constrained energies against the *same* heat velocity, retaining the difference of their one-body potentials before estimating it.  
Common translation preserves every exterior interaction. Only the unequal energy gains upon reoptimization enter the estimate.  
**Kill test.** Use the disconnected hexagon of `th:strict-gap` with variable well separation. When the diffusion length reaches that separation, test whether positive gap loss divided by $K$-loss diverges in one octave.

### 3. Disproof by forcing a rare, highly occupied chamber · 8%

[Proved here] For any potential $v$ and bosonic trial $b\mapsto n$, $\Delta[n]\ge E_F(v)-\langle b,H_B(v)b\rangle$. Thus a fermionic **spectral lower bound** and one explicit bosonic upper bound suffice. By inhom16 a counterfamily must have $N\to\infty$.  
[Conjecture] Force $k\to\infty$ particles into one smooth chamber of radius $R$ with probability $p\sim1/k$. For a fixed rescaled density shape its contribution to $K$ is $O(((pk)^{5/3}+pk)/R^2)$, while $k$ confined fermions cost order $k^{5/3}/R^2$ on the occupied branch. A Coulomb lock must force occupation against *every* cheap fermionic alternative.  
**First lemma.** Find pocket costs and one-body multipliers $v$ certifying this occupation penalty. Both the bosonic trial's excess over the common baseline and its **entire** $K$, spectators included, must be $o(pk^{5/3}/R^2)$. Inhom21 keeps the trimer size fixed.  
**Kill test.** Before wavefunctions, solve the pocket occupation linear program at $p=1/k$, allowing all counts and orientations. A cheap intermediate occupation that evades the proposed penalty, or a spectator density bill already of order $pk^{5/3}/R^2$, kills that geometry.

### 4. Use genuine bosonic ground states at their own density · 7%

[Proved here] Cross-testing the two ground densities gives $\Delta[\rho_F]\le E_F(v)-E_B(v)\le\Delta[\rho_B]$. The spectral gap supplies a **lower** bound on $\Delta[\rho_B]$. For a positive bosonic ground state $b$, the extra trial energy is $\tfrac12\int b^2|\nabla A|^2$ if $bA$ is fermionic and $\mathbb E_{b^2}(|A|^2\mid x_1)=1$ (spin norm, symmetric diagonal).  
[Proved here] Both inequalities can be strict already for convex functions. Take $B(x)=x^2$, $F(x)=B(x)+(1-x)^2$, and $v=0$. The minima occur at $x_B=0$, $x_F=1/2$, and the sandwich reads $1/4<1/2<1$.  
[Conjecture] **First lemma.** Weight a determinant $D(X,\sigma)$ by $A=D\prod_i a(x_i)$. Solve the one-body marginal scaling for positive $a$ and bound the **combined** weighted derivative by $CK[\rho_B]$. This globally reweights the diagonal at fixed marginal.  
**Extension to test.** For each target $n$, choose smooth confining $q\uparrow\infty$ with $\int qn<\infty$. Minimize $B[m]+\int qm+j\|g*(m-n)\|_2^2$ for a fixed Gaussian $g$. Linearization gives an ordinary trap. Test whether tightness and energy convergence force strong $H^1$ convergence of amplitudes and marginal square roots. Then $K[m_j]\to K[n]$, and lower semicontinuity of $F$ extends the bound. Brøndsted–Rockafellar approximation [7] controls the ambient density norm. The upper control of $T_W$ needs a separate argument.  
**Kill test.** In the tilted trap of inhom17, let a determinant have very small weight on a required pocket. Solve the finite marginal-scaling equations first. A missing required occupation, or divergent weighted return cost divided by $K$ for the whole trial family, kills that family.

### 5. Insert a soft second-neighbour repulsion and integrate its response · 6%

[Proved here] Write $V_2(X)=\sum_i d_{i,2}^{-2}$ for $N\ge3$, and let $b(s)$ be the bosonic constrained infimum with $sV_2$ added. By `lem:extensive-spin`, $F^\lambda[n]\le b(c)$ for the lift constant $c$, whereas $b(0)=B^\lambda[n]$. Slopes of this concave function at differentiability points are minimizing expectations of $V_2$. Finite Fisher and fixed-$N$ pair Hardy control give continuity at zero.  
[Conjecture] **First lemma.** On $0<s\le c$, prove $\langle V_2\rangle_s\le C(1+s^{-1/2})K[n]$. Integration pays for the lift while allowing singular response at $s=0$. Try the local two-body Neumann energy comparison of [3] with a third occupant and subtract the unperturbed minimum *before* localization. The direction needed here is an upper bound on the response.  
The minimizing law can change every occupation with $s$. Rare close triples contribute their integrated cost.  
**Kill test.** Vary $s$ in the coherent-loop traps of inhom20–21 and use the concave secant $(b(2s)-b(s))/s\le\langle V_2\rangle_s$. Divergence of this secant times $\sqrt s/K[n]$, for $2s\le c$, refutes the proposed exponent.

### 6. Compare minimum kinetic energies at fixed Coulomb budget · 5%

[Proved here] Put $L_\sigma(u)=\inf\{T:\rho=n,\ U\le u\}$. A vertical bound $L_F(u)\le L_B(u)+CK[n]$ on finite budgets suffices by minimizing $L_F(u)+\lambda u$. Only one interaction expectation is fixed. At equal density, the ball identity [4] expresses the change in $U$ through differences of ball-count **variances** with positive weight proportional to $r^{-5}\,dr\,dx$.  
[Conjecture] **First lemma.** Start from exact-density fermionic orbitals/occupations with controlled kinetic energy [2]. Optimize a **canonical joint occupation law** and the orbitals to meet the single integrated variance budget at kinetic cost $L_B(u)+CK[n]$. The joint law controls the extra pair correlations needed by this direct fermionic trial.  
**Kill test.** In two singly occupied, disjoint wells with coupled quadratic fluctuations, compute the best separable oscillator energy and the coupled normal-mode energy. A positive coefficient of $\sqrt\lambda$ in their difference kills a mixture of independent orbital packets there. Any surviving construction needs correlated excitations across wells.

### 7. Bound the positive variation along the adiabatic connection · 4%

[Proved here] At fixed $n$, write $J_\sigma(t)=\inf(T+tU)$, $U_\sigma=J'_{\sigma,+}$, $T_\sigma=J_\sigma-tU_\sigma$. Concavity gives $dT_\sigma=-t\,dU_\sigma\ge0$. Both slopes tend to the same classical Coulomb minimum by [5] and the bosonic variational sandwich. The initial gap is at most $CK[n]$ by [2] and canonical one-body representability.  
[Conjecture] **First lemma.** Bound the total positive mass of the signed measure $dT_F-dT_B$ on $(0,\infty)$ by $CK[n]$. Indeed its weight in $\Delta_L-\Delta_0=\int_0^L(U_F-U_B)\,dt$ is $\min(1,L/t)$, by integration of the slopes (first truncate at finite coupling). The two sectors are optimized independently.  
**Kill test.** A gap maximal at zero coupling already fails on the two-component hexagon of `th:strict-gap`. For the proposed variation bound, tune two competing occupation branches through a crossing. Kinetic jumps at slightly *different* couplings are separately charged by positive variation. A jump growing faster than $K$ in only one measure kills this lemma.

### 8. Remove internal spin states in dyadic steps · 3%

[Proved here] Let $F_q$ allow $q$ spin states. For $q\ge N$, multiply a symmetric spatial minimizer by a fully alternating spin tensor to get $F_q=B$. Thus $F_2-B$ telescopes exactly over $q=2,4,8,\ldots$ up to $q\ge N$.  
[Conjecture] **First lemma.** Seek $F_q-F_{2q}\le Cq^{-2/3}K[n]$ by compressing pairs of spin channels using spatially varying one-body frames. Randomize frames and compare the *normalized* densities and energies of surviving sectors. The geometric sum converges. This varies internal multiplicity without imposing a spatial occupation cutoff.  
**Kill test.** A constant rank-$q$ projection annihilates a $(q+1)$-fold antisymmetric spin tensor. Put that sector in a narrow connected chamber and minimize the spatial frame's Dirichlet cost with exact marginal. Growth faster than $q^{-2/3}K$ kills the frame estimate.

### 9. Match quantum fluctuations about a classical Coulomb optimum · 2%

[Imported] For fixed admissible $n,N$, Lewin gives exact-density mixed fermionic recovery at the leading Coulomb scale [5]. Colombo, Di Marino and Stra obtain the matching zero-point upper expansion in the two-electron, one-dimensional case under further hypotheses [6]. The target requires control of the remainder *after* the zero-point term.  
[Conjecture] **First lemma.** For a nondegenerate optimal-transport well and its permutation images, build correlated normal-mode packets with both statistics and exact marginals. With $\eta=1/\lambda$ in the scaled energy $\eta T+U$, bound the fermionic upper minus the bosonic lower by $C\eta K[n]$, through soft modes and permutation tunnelling. This starts afresh from the classical cost and uses no bosonic minimizing law.  
**Kill test.** Flatten one normal Hessian eigenvalue to zero in a three-particle pocket model and compute the antisymmetric and symmetric quartic-oscillator corrections with the actual spin sectors. A statistics-dependent term larger than $\eta K$ kills the uniform packet estimate. A successful well calculation still needs singular optimal plans and the intermediate-coupling regime.

### 10. Price exchange by the weighted capacity of permutation paths · 2%

[Conjecture] On the full configuration space of a bosonic minimum $P$, seek exchange charts with spin singlets on unresolved pairs. Glue locally constant chart spinors in orthogonal ensemble channels with a partition $\sum_a\chi_a^2=1$. Permutation equivariance gives fermionic statistics, and the partition preserves the full diagonal. Low-density cuts would make the weighted gradient cost small.  
**First lemma.** On a configuration tube with several routes connecting an ordering to its odd permutations, construct the charts with total weighted Dirichlet cost $\le CK[n]$, uniformly in the number of exchange paths. Try capacitary potentials between orderings. Close encounters inside a single ordering need no cut. This uses exchange paths in $3N$ dimensions and imposes no one-body contrast or exclusion radius.  
**Kill test.** Replace the tube by a periodic graph of ordering chambers with edge conductances set by neck mass and length. Compute the least spin-compatible equivariant Dirichlet energy by a graph eigenproblem. Divergence relative to $K[n]$ kills the tube lemma if Coulomb minima realize those conductances.

## Primary sources used

1. [Imported] Elliott H. Lieb, *Density functionals for Coulomb systems* (1983). The ensemble functional is recovered by duality with one-body potentials. [DOI 10.1002/qua.560240302](https://doi.org/10.1002/qua.560240302)
2. [Imported] Mathieu Lewin, Elliott H. Lieb and Robert Seiringer, *The Local Density Approximation in Density Functional Theory* (2020), Theorem 3. The exact-density one-body kinetic upper bound includes a gradient correction. For our kinetic convention take half the displayed energy. [arXiv:1903.04046](https://arxiv.org/pdf/1903.04046#page=10)
3. [Imported] Douglas Lundholm, Fabian Portmann and Jan Philip Solovej, *Lieb-Thirring Bounds for Interacting Bose Gases* (2015). Local exclusion for repulsive interactions gives a lower bound on kinetic plus interaction energy. [arXiv:1402.4463](https://arxiv.org/abs/1402.4463)
4. [Imported] Charles Fefferman and Rafael de la Llave, *Relativistic Stability of Matter – I* (1986). The Coulomb kernel is a positive superposition of products of ball indicators. [DOI 10.4171/RMI/30](https://doi.org/10.4171/rmi/30)
5. [Imported] Mathieu Lewin, *Semi-classical limit of the Levy-Lieb functional in Density Functional Theory* (2018), Theorem 2. The recovery error for $U+\eta T$ is $O_{n,N}(\sqrt\eta+\eta)$. [arXiv:1706.02199](https://arxiv.org/pdf/1706.02199#page=7)
6. [Imported] Maria Colombo, Simone Di Marino and Federico Stra, *First order expansion in the semiclassical limit of the Levy-Lieb functional* (2025). The published theorem distinguishes the general lower estimate from the hypotheses for matching recovery. [DOI 10.1007/s00205-025-02143-7](https://doi.org/10.1007/s00205-025-02143-7)
7. [Imported] Arne Brøndsted and R. Tyrrell Rockafellar, *On the subdifferentiability of convex functions* (1965). Approximate subgradients of a proper lower semicontinuous convex functional on a Banach space can be approximated by exact subgradients at nearby points. [DOI 10.1090/S0002-9939-1965-0178103-8](https://doi.org/10.1090/S0002-9939-1965-0178103-8)

## Top three and theorist pairings

1. **Penalized dual (#1).** The direction is exact for every density. The first calculation can expose whether letting the fermionic density move actually pays its potential cost.
2. **Common heat flow (#2).** This offers an independent proof path with an exact, coupling-free comparison trial at every step. One failed scale would retire the strongest version quickly.
3. **Rare high occupation (#3).** This gives the other two routes an adversary that could refute the theorem itself. The decisive observable is a spectral lower bound after paying for spectators.

**First parallel pair.** TA takes **#1** and writes the signed density-error estimate for a pocket trap. TB takes **#3** and supplies a pocket cost table, bosonic trial and spectator bill. Use the same geometry and potential. A low-energy fermionic trial from TA can refute TB's occupation certificate. A surviving certificate tells TA exactly which modes or density shift the proposed upper bound must pay for.

**Second parallel pair.** If intermediate occupations kill that trap, TA takes **#2** on its smoothed densities while TB takes **#4** on genuine ground densities of the pinning potentials. Exchange the densities, the values of $K$, and the one-body potentials. A large heat-octave loss challenges TA's increment estimate. A large marginal-return cost with small heat loss challenges TB's determinant scaling. Neither observation alone certifies a large exchange gap.
