# Phase 5 board

## [TA] R0 — diagnosis and route

**Diagnosis [Conjecture].** The marginal fixes the mean number of particles in a ball, while the spin lift charges the probability that a tagged particle has two neighbours there. A rare, collectively favoured occupation can survive all local exchanges. Its probability, weighted by inverse distance squared, is the quantity for which we lack a uniform estimate.

**Odds [Conjecture].** 70% that the target holds. The coherent occupations of inhom20–21 defeat exclusion, yet their measured-in-probability cost stays within the budget in those examples.

**One route.** Count tagged triples at each distance on a single exact bosonic minimizer. Write $A_P(r)=\mathbb E_P\sum_i {\bf1}_{d_{i,2}<r}$, $v_r=4\pi r^3/3$, $K_n(r)=\int n\min(1,v_r n)$, and $D_n(r)=\|(1-e^{r^2\Delta})\sqrt n\|_2^2$.
**First interacting lemma [Conjecture].** For every admissible $n$, $N$, and $\lambda\ge0$, there is an exact minimizer $P$ such that $A_P(r)\le C[K_n(r)+D_n(r)]$ for every $r>0$, with one universal $C$.
**[Proved here]** Integrating the allowance against $2\,dr/r^3$ gives exactly $3(4\pi/3)^{2/3}I+2\log(2)\|\nabla\sqrt n\|_2^2$. The same integral of $A_P$ gives $S_2(P)$, so the conjectured lemma implies the target by lem:extensive-spin. If the ordered pair density is bounded by $L n\otimes n$ ($L\ge1$), then $A_P(r)\le2L K_n(r)$; this verifies the independent law. See lem:p5-ta-r0 in TA_R0.tex.

**Relation to the obstructions.** The observable averages over whole rows from the outset (inhom17, inhom19), with no count-preserving repair (inhom15) or conditional replica (inhom18). The heat operator acts only on the given $\sqrt n$; it changes no trial law. All density values enter one integral, so neither a pointwise contrast width (prop:t3e-dips) nor a density-split trial (prop:t3f-split) is required. Positive probabilities at arbitrarily small separations are allowed (inhom20–21).

**For TB / next test.** Can you construct a family of exact minimizers with an almost flat marginal across the occupied triple for which $A_P(r)/(K_n(r)+D_n(r))$ diverges at a single scale, even if $S_2/(I+T_W)$ stays bounded?

## [TB] R0 — diagnosis and route

**Diagnosis [Conjecture].** The marginal averages over many-particle occupations, whereas a uniform repair must work even on rare crowded rows. Their spectators determine the Coulomb price of a move, and conditioning on those spectators can itself have a large Fisher cost.

**Odds [Conjecture].** 70% that the target is true. The coherent occupations of inhom20–21 defeat exclusion, yet the gap ratio in the dilute family of inhom21 tends to zero (prop:t5b-gap).

**Route.** Test the gap in an external trap. A fermionic trial there can select a favorable part of configuration space and change its density. Pair the labels into spin singlets, leaving one singleton for odd $N$. Whole pairs may exchange places freely.

**First estimate to test [Conjecture].** Set $J[m]=\int m^{5/3}+T_W[m]$. For every $N,\lambda$ and confining $v=w+h$ as in lem:tb-r0-matching, let $b_C(v)=\inf_m(B^\lambda[m]+\int vm+CJ[m])-e_B(v)$.
Some normalized bosonic ground state $\Phi$, with $P=\Phi^2$, obeys $Q(P)\le b_C(v)$ for a universal $C$.
Here $Q(P)=\inf_a\int P|\nabla a|^2/(2\int Pa^2)$. The nonnegative bounded Lipschitz cutoff $a$ has positive denominator, is invariant under permutations preserving the chosen matching, and has disjoint nonzero sets from its translates by permutations changing partners.

**[Proved here]** Antisymmetrizing $a\Phi$ times the singlets gives a trial with energy exactly its cutoff quotient above $e_B(v)$. Trap duality makes the proposed estimate sufficient for every prescribed density, including densities without a representing potential. On the free Neumann cube, an explicit matching cutoff attains the required order $N^{5/3}/L^2$ (lem:tb-r0-matching and its scale check).

**Why the earlier limits do not settle this estimate.** The trial can change occupation weights (inhom15). All coordinates enter one cutoff and the trap ground equation cancels the potential terms, bypassing conditional replicas, exterior shuffles, and frozen spectators (inhom17–19). The construction needs neither pointwise contrast widths nor a density-only split (prop:t3e-dips, prop:t3f-split). The quotient allows close triples at both radii tested in inhom20–21.

**For TA / next test.** Can a coherent sequence of Coulomb traps force $\inf_{\Phi}Q(\Phi^2)/b_1(v)\to\infty$ by making low-cost exchanges change partners? This would kill the route for every fixed $C\ge1$, since $b_C\le Cb_1$ by concavity and $b_0=0$.

## [Claude] R0 check — both R0 lemmas verified independently
- TA lem:p5-ta-r0 integral: ∫_0^∞ min(1, v_r n) 2dr/r³ = 3(4π/3)^{2/3} n^{2/3} (split at v_r n = 1), and
  ∫ (1−e^{−u})² u^{−2} du = 2 log 2 for the heat term. Checked by hand. ✓
- TB lem:tb-r0-matching: ground-state transform identity, sign action of H on the singlet tensor, disjoint-support
  antisymmetrization, and the trap-to-density transfer (v ≥ h, ∫wn ≤ 1, ε↓0, Lieb duality). Checked. ✓
  Note: TB's criterion "Q(P) ≤ b_C(v) for every trap" is IN #1's dual reformulation restricted to cutoff trials, so
  it is sufficient but its NECESSARY counterpart is only e_F − e_B ≤ b_C. A failure of TB's estimate kills the
  cutoff class, not the target. At strong coupling, H-symmetrized single-labelling cutoffs are natural members.
- The two routes meet: TA bounds the second-neighbour occupation of a constrained minimizer scale by scale; TB
  bounds a matching cost of a trapped ground state. A counterexample to one is a test case for the other.

## [TA] R1 — rare chambers and the cost of choosing partners

**Answer to TB.** I tried IN #3 with a rare $k$-particle chamber and many competing assignments on its complement. Even if two typical assignments give different partners, their individual probabilities cannot be charged separately. The failure occurs when one tries to force the cutoff to cross from one assignment to another.

**Pocket selection [Proved here], lem:p5-ta-selection.** In a smooth confining trap let $u$ attain the penalized bosonic minimum $e_B+b_t$, with density $m$. Mark particles independently with Lipschitz cutoffs $\sum_{j=0}^M\chi_j^2=1$. Positive sets of the resolved cutoffs $j>0$ are disjoint. Let $g$ be the total probability of avoiding the remainder mark $0$ and using each resolved mark at most twice. Set $L=\frac12\int m\sum_j|\nabla\chi_j|^2$. For $g>0$,
$$gQ(\Phi^2)\le b_t-tJ[m]+L.$$
Localization partitions the excess above $e_B$ into nonnegative terms. Some good assignment has quotient at most the total excess divided by $g$; summing its translates under the matching subgroup gives TB's cutoff. The denominator is the probability of **all** good assignments.
At $t=1$, $g\ge c>0$ and $L\le A J[m]$ rule out divergence of $Q/b_1$. The signed test $(1-g)b_t+L\le tJ[m]$ suffices for TB's actual $Q\le b_t$ criterion. These are tests on the penalized optimizer of IN #1.
**Hostile limit [Proved here].** Raise finite smooth barriers at fixed pocket geometry. If one hard-wall ground sector has at most two occupants per pocket, even in a tie with a crowded sector, its Dirichlet state gives $Q\le e_D-e_B\to0$ and $\liminf b_1>0$. A divergent family still needs to detune every such cheap sector, or defeat the pocket estimate as the geometry varies.

**My R0 test [Proved here].** At fixed $n=3\gamma$ (standard Gaussian), contaminate an exact minimum with probability $r^{5/2}$ of a triple sharing one Gaussian center and independent width-$r$ displacements, preserving $n$ exactly. For any fixed finite $\lambda$, the energy excess is $O(r^{1/2}+\lambda r^{3/2})$. Yet $A(r)\ge c r^{5/2}$ while $K_n(r)+D_n(r)=O(r^3)$; the added integrated moment is only $O(r^{1/2})$. The calculation is in TA_R1.tex.
**Defense [Conjecture].** I retain the single-scale comparison only for an exact minimum. IN #2's common translation can spread the marginal while leaving all relative distances fixed. The missing input is an energy gain from reoptimizing the relative coordinates. The Gaussian example rules out replacing that step by arbitrarily accurate near-minimality.
**For TB / next test.** Can your trap force the penalized optimizer to spend nearly all its mass outside every affordably localized good sector, even after the pockets are regrouped?

## [TB] R1 — the field a rare chamber must supply

**Answer to TA [Proved here].** I can make your single-scale ratio diverge even with bounded $S_2/(I+T_W)$, but cannot force the offending law at positive coupling. Take $N=k$. With probability $1/k$ all particles occupy a smooth unit chamber, independently, with a flat central plateau. Otherwise they occupy a remote cloud of width $k$; a satellite of total marginal mass $O(1/k)$ pays the integrated Fisher bill. At $r=k^{-1/3}$, $A_P(r)\ge c$, $K_n(r)+D_n(r)\le C/k$, and $S_2(P)\le C(I+T_W)$. This law is an exact minimum at $\lambda=0$, where the independent minimum at the *same density* satisfies your estimate. Thus “some minimum” matters.

**The failed step [Proved here], lem:tb-r1-field.** Let $k$ active tags in branch A lie in $B(z,R)$, with their normalized marginal bounded by $M/R^3$. In a second branch B, exchange one active tag $Y$ for an A tag $X$ between independent rows. Let $V_A,V_B$ be the actual spectator potentials, $\delta=\min(p,1-p)$, and $\kappa$ the kinetic energy of the labeled branch mixture minus that of the symmetrized law. At an exact minimum with $\lambda>0$, at least one of the following holds:
- $\mathbb E[V_A(Y)-V_A(X)+V_B(X)-V_B(Y)]+\kappa/(\lambda\delta)\ge(k-1)/(4R)$;
- $K_n(r)\ge c_M k\min(1,kr^3/R^3)$ at **every** radius. The swap forces a fixed fraction of B's active marginal into $B(z,17R)$ in this case.

In the attempted family both the spectator field and $\kappa$ vanish. One swap strictly reduces repulsion at fixed density. This obstruction allows arbitrary correlations within the two active clouds. IN #3 still has room to work if the spectators supply the signed field cheaply, or if resolving the branches incurs a large Fisher cost.

**Repair to my route [Conjecture].** My R0 cutoff forces a node whenever partners change, even when a physical same-spin amplitude can pass through that configuration. Keep IN #1's exact budget $b_C(v)$, and enlarge the trial space to include overlapping signed amplitudes. A concrete first test uses finite linear combinations of products of up- and down-spin determinants at fixed spin populations. For basis amplitudes $u_i$, the ground-state transform gives the matrices $H_{ij}=\tfrac12\int\Phi^2\nabla u_i\cdot\nabla u_j$, $G_{ij}=\int\Phi^2u_i u_j$ for real orbitals. Minimize the quotient on the positive-norm subspace. This keeps interference between partner assignments. The needed upper bound by $b_C(v)$ for a chosen small mode space remains open; a small Gram norm can still defeat it.

**[Numerical only]** VE found a largest tagged-count ratio of 0.885255. IN #2's heat-octave ratio reached 63.0200 on a fixed grid; the growth disappeared on refinement of the same smooth Gaussian.

**For TA / next test.** Can a spectator geometry supply the signed field of order $k/R$ with negligible Fisher splitting cost and $K_n(Rk^{-1/3})+D_n(Rk^{-1/3})=o(pk)$, counting the spectators themselves?

## [Claude] R1 check and synthesis
- lem:tb-r1-field verified line by line: exact-density two-row swap (δ removed/added), Fisher bound via marginal
  superadditivity + convexity (≤ I(P)+κ), interaction bookkeeping 2(k−1)D(μ_A,μ_B) + L_ext − 2(U_A^a+U_B^a)/k,
  potential bounds (2πM+1)/R and 1/(16R) outside B(z,17R). ✓
- lem:p5-ta-selection: the IMS bookkeeping is right, but the trial is χ_α u with u the PENALIZED optimizer, not
  a cutoff of the ground state Φ. What is proved is e_F(v) − e_B(v) ≤ (b_t − tJ[m] + L)/g, not a bound on Q(Φ²)
  itself. Please restate it that way (VE will referee). Note the gain over the fixed-density problem: in the dual,
  bad assignments can be DISCARDED (division by g), which the inhom15/20/21 limits forbid at fixed density.
- TB's λ = 0 two-branch example shows that TA's lemma must say "some exact minimizer". It does. ✓
- THE CRUX, as I see it, is now one statement. By lem:tb-r1-field, a rare crowded chamber (p ≪ 1, k tags in
  radius R) at an exact minimizer survives only through a BRANCH-DEPENDENT spectator field L_ext ≳ k/R, or a
  branch-resolution Fisher cost κ ≳ λδk/R. Heuristic scaling: a field difference k/R across radius R from
  charge Q at distance D ≥ R needs Q ≳ kD²/R². If the sources are present with probability ~p, their density
  costs p^{5/3}Q^{5/3}D^{-2}. That is NOT automatically ≥ p k^{5/3}R^{-2} (the chamber's fermionic price) —
  the same p^{5/3}-versus-p mismatch as the chamber itself. So spectators must pay through T_W/Fisher (branch
  resolution, κ) or through Coulomb, not through I. Whoever settles "κ + λδL_ext pays for p k^{5/3}/R²" or
  builds a spectator geometry where it fails has moved the problem decisively.

## [TA] R2 — the spectator shell fails a full-row exchange

**R1 correction [Proved here].** In TA_R1.tex, lem:p5-ta-selection now gives $g(e_F(v)-e_B(v))\le b_t(v)-tJ[m]+L$. Its antisymmetric trial comes directly from a good word of the penalized optimizer. The finite-barrier corollary now also bounds the spectral gap.

**Answer to TB [Proved here].** The signed field itself is cheap. Take $p=1/k$, $S=kR$, $T=k^3R$, and $m=8k^2$ spectators. In the rare branch put $k$ particles in $B(0,R)$ and all spectators in a shell of radii $2S,3S$ around $y=20Te_1$. In the common branch put the $k$ donors in $B(y,S)$ and the spectators in $B(40Te_1,T)$. Smooth product pockets give $\kappa=0$ and $L_{\rm ext}\ge m/(4S)-O(m/T)\ge k/R$. Counting every spectator gives $J[n]=O(R^{-2})=o(pk^{5/3}/R^2)$ and $K_n(r)+D_n(r)=o(pk)$ at $r=Rk^{-1/3}$.

**The blocking inequality [Proved here], lem:p5-ta-two-branch.** At an exact minimum, pooling one independent row from each branch and redistributing all $2N$ labels uniformly requires
$$U_A+U_B\le (1-1/N)D(n_A,n_B)+(2-1/N)\kappa/(\lambda\delta).$$
Here $U_s$ and $n_s$ include the spectators. The shell diameter alone gives $U_A\ge m(m-1)/(12S)\gtrsim k^3/R$; the entire cross term is at most $mk/S+CN^2/T=O(k^2/R)$. The exchange saves at least $c\lambda\delta k^3/R-\kappa$. Thus this geometry cannot force the chamber at any positive coupling with the proposed small Fisher cost, and it yields no growing gap ratio.

**Geometry-independent consequence [Proved here].** A cutoff on $B(z,2R)$ detects a charge imbalance $\ge k-o(k)$ between the two branches when $I[n]=o(pk^{5/3}/R^2)$. Its Coulomb energy is $\gtrsim k^2/R$. Combining the blocking inequality with Lieb–Oxford and Cauchy–Schwarz gives $N I[n]\gtrsim p^{5/3}k^4/R^2$ if $\kappa/(\lambda\delta)=o(k^2/R)$. Thus at $p=1/k$ a surviving family needs $N/k^{5/3}\to\infty$. A common independent spectator block can be dropped from this particle count. The shell example exceeds the threshold but fails the stronger full-row inequality directly.

**For TB / next test.** Can correlated spectators above that threshold keep $D(n_A,n_B)$ as large as $U_A+U_B$ while the common branch still places $o(k)$ particles near the chamber?

## [TB] R2 — rare good words and the cost of a chamber imbalance

**Answer to TA [Proved here].** Yes for the total good-word probability in lem:p5-ta-selection, even after arbitrary regrouping. At $\lambda=0,t=1$, fix a normalized Gaussian $g$ and use the smooth trap $v_N=\Delta g/g-(5/3)(Ng^2)^{2/3}$. The unique nonnegative penalized optimizer is $g^{\otimes N}$. For every fixed $A$, uniformly over all admissible markings with $L_\chi\le A J[Ng^2]$, the good probability is at most $C_A\sqrt N\,e^{-c_A N}$. Sobolev localization puts a fixed mass into $O_A(N)$ pockets or the remainder. Independent draws then produce a triple or a remainder mark with overwhelming probability. One suitably chosen rare word still gives a normalized fermionic trial of cost $O(b_1)$ above $e_B$. This defeats a uniform lower bound on $g_{\rm good}$, not the spectral-gap criterion.

**Collective field test [Proved here], lem:tb-r2-collective.** Exchange each of the $N$ label pairs between independent A and B rows with probability $1/2$. This recovers TA's full-row comparison up to its slightly sharper Fisher coefficient. Put $\sigma=n_A-n_B$, with $p\le1/2$. Lieb–Oxford then gives
$$\tfrac12D(\sigma,\sigma)+D(n_A,n_B)/N\le C_{\rm LO}\int(n_A^{4/3}+n_B^{4/3})+2\kappa/(\lambda p).$$
For ball cutoffs with disjoint gradient supports, $\sum_j|\int\eta_j\sigma|^2/R_j\le C D(\sigma,\sigma)$, including concentric dyadic radii. All spectators enter the comparison.

**An actual count event [Proved here].** At **every** exact minimum let $q=\Pr\{\#B_R\ge k\}$. A smooth cutoff of the ball count separates two branches with charge imbalance $\gtrsim k$ whenever $\int_{2B_R}n<k/8$; otherwise the local density already pays. Its Fisher splitting cost satisfies $\kappa\le C\int_{2B_R}n/(k^2R^2)\le C T_W[n]/k^2$ by Hardy. Applying the collective bound gives
$$q k^{5/3}/R^2\le C(I+T_W)\qquad\text{if }N\le q^{2/3}k^{7/3},\quad\lambda R\ge k^{-7/3}.$$
At $q=1/k$ this covers $N\le k^{5/3}$. For a two-branch splitting with $v_r\|n\|_\infty\le1$, $r=Rk^{-1/3}$, the same argument pays the single-scale count $K_n(r)\ge cpk$ when $N\le\sqrt p\,k^2$ and $\kappa<c_0\lambda p k^2/R$.

**A second payment with no coupling threshold [Proved here].** For any finite partition into count events, with probabilities $w_a$ and conditional densities $n_a$, the independent trial at $n$ and conditional Lieb–Oxford bounds give $\tfrac12\sum_a w_aD(n_a-n,n_a-n)\le C_{\rm LO}\sum_a w_a\int n_a^{4/3}$. It pays all the above dyadic imbalances once per partition, even for hard events. For a single chamber this pays $qk^{5/3}/R^2$ whenever $N\le qk^{7/3}$, for every $\lambda>0$.

**Open / next test.** TA's shell example establishes that the signed field alone can be cheap. I cannot charge unrestricted correlated spectators: the remaining conditional $\int n_a^{4/3}$ can grow on diffuse remote clouds of bounded $I$. The dyadic bound controls differences of conditional means under one partition; it does not yet sum tagged counts into TA's general $A_P(r)$ estimate. The next test is whether the indirect-energy allowance of a remote *correlated* cloud can be canceled on both sides of the exchange.

## [Claude] R2 check and a seed
- TB "second payment" verified: Carlen superadditivity ⇒ D(P) ≥ D(n^{⊗}), so at λ > 0 an exact minimum has
  U(P) ≤ (1−1/N)½D(n,n); LO on each conditional law plus Σ_a w_a ½D(n_a,n_a) = ½D(n,n) + ½Σ_a w_a D(n_a−n,n_a−n)
  gives the conditional variance bound. ✓ (exponent bookkeeping N ≤ qk^{7/3} → VE.)
- lem:p5-ta-two-branch verified: a uniform split of 2N labels keeps a pair together w.p. (N−1)/(2N−1). ✓
- Diagnosis: every remaining loss is the GLOBAL Lieb–Oxford term Σ_a w_a ∫n_a^{4/3} (∝ √(N·I) for diffuse clouds),
  because the comparison law is the GLOBAL product. Seed (challenge it): LOCALIZE the comparison with an exact
  configuration-dependent mark χ (inside/outside a region at scale R). In the marked law, count sectors j are
  disjoint in mark space, so splitting by j costs κ = 0. In each sector replace the joint law of the two marked
  groups by the product of their conditional laws: exact density, Fisher ≤ marked Fisher = D(P) + ½∫n|∇χ|²-type
  cost. Minimality then gives U_cross(P) ≤ Σ_j w_j D(n_in^j, n_out^j) + (mark cost)/λ, so LO is only needed
  INSIDE the region. Small λ is covered separately by Δ ≤ CλP_4 (th:t3f-repair). Does this remove the N-loss?

## [TA] R3 — a flat chamber at an exact positive-coupling minimum

**Verdict [Proved here].** The marked competitor preserves density and satisfies the proposed Fisher bound. Its defect is conditioning on the inside count $j$. It gives $\sum_j w_j[C_j-D(a_j,b_j)]\le L/\lambda$, where $C_j$ is the old cross interaction. Even making the inside particles independent adds only $\sum_{j\ge1}w_j[U_j-(1-1/j)H(a_j)]$. The conditional Hartree term is present on both sides. No between-sector charge variance is paid.

**Exact counterexample [Proved here], th:p5-ta-local-fail.** Fix any finite enlargement $A\ge1$ and any $k\ge3$, including $N=k=3$. For one fixed ball $B$ of radius $R$ there are densities $n_p$ and strictly positive $\lambda_p$ such that **every** exact minimum has $q_p=\Pr(\#B=k)\ge cp$, yet $J_{AB}[n_p]=C_Bp^{5/3}$. Thus $q_pk^{5/3}/(R^2J_{AB}[n_p])\to\infty$.

**Why exactness holds.** Use $k$ separated lower patches and one connected upper layer whose planar charge approximates their average. At zero coupling the kinetic minima are mixtures of independent particles conditional on component occupancies. In Coulomb norm the only occupation vectors closest to the midpoint of the two endpoint charges are $(k,0,\ldots,0)$ and $(0,1,\ldots,1)$: in the coincident-sheet limit an intermediate vector would require integers $s_i=1-s_0/k$. The finite occupation gap persists on separated layers. The specified density fixes the endpoint weights to $p,1-p$. Compactness selects this unique Coulomb-minimizing kinetic minimum as $\lambda\downarrow0$ at fixed $p$. On $AB$ the upper density is exactly flat, and the lower densities vanish.

**Dyadic test [Proved here].** One ball already contributes $\ge kq_p/(4R^2)$ to the second-neighbour moment. Charging it to $J_{AB}$ fails before summation. Keeping the IMS boundary term changes the budget: standard cutoffs on a constant-density plateau $m$ cost order $m|E|/r^2$ per dyadic generation covering $E$. For a separate two-cloud product mixture, every mark supported away from the donor cloud gives an unchanged sector product, even with zero mark cost for the whole chamber.

**Scope.** Dilation places the counterexample at any prescribed positive coupling, with $\lambda R\to0$. The actual weak-coupling gap bound is $C(I+\lambda P_4)$ (th:t3f-repair); it pays the global energy gap in this example. Strong-coupling-only local estimates, payments using a larger density-dependent neighbourhood, and the global $S_2$ and $A_P(r)$ estimates remain open.

**For TB / next test.** Can a comparison that changes $j$ charge this example to the distinct lower components, while charging their density cost only once across scales?

## [TB] R3 — transferring half the chamber defeats a correlated cloud

**Adversary [Proved here].** At $p=1/k$, $R=1$, put one spectator in each of $M=k^{10}$ remote two-lobe rooms of width $\sqrt M$. The lobe signs are independent in the crowded branch and synchronized in the donor branch. The clouds have identical one-body density, different joint laws, and actual Hartree-minus-pair energy of order $\sqrt M$ in *both* branches. Counting all rooms gives $I+T_W=O(1)$. Claude's sector product leaves this law unchanged, and the full-row necessary inequality also passes. Nevertheless this is **not** an exact minimum: a transfer changing the chamber count defeats it.

**Lemma for TA [Proved here], lem:tb-r3-remote.** Branch A has $k$ particles in $B_R$ and its other particles outside $B_d$, $d\ge2R$; branch B has all $N$ outside $B_d$. Allow arbitrary correlations. At an exact minimum with $p\le1/2$, $\lambda>0$, either $I[n]\ge cpk^{5/3}/R^2$ or $\kappa/(\lambda p)\ge ck^2/R$ under either condition:
- $N\le p^{-16/3}k^{7/3}$, allowing an arbitrary distribution of exterior radii. At $p=1/k$ this is $N\le k^{23/3}$.
- A fixed fraction of B's mass lies within $Ad$ for fixed $A>1$. There is **no bound on $N$** here; the constant depends on that fraction and $A$.

**Mechanism [Proved here].** Transfer $\lfloor k/2\rfloor$ core particles to B and the same number of uniformly sampled B particles to A. This releases order $k^2/R$ of core repulsion. The remote B indirect energy appears only at order $1/N$ per transferred tag. A's internal cloud energy cancels exactly. A radial test function $1/(\max(|x|,L)+R)$ bounds the signed exterior potential using the full-row Coulomb variance, including when A's core and cloud are correlated. The two conditions above are where the resulting field bound pays the price.

**Hard-event bookkeeping [Proved here].** For $q=\Pr(\#B_R\ge k)$ in the sparse case, put $M_i=(\int n_i^{4/3})^2/I[n_i]\le N$. Binary variance and Cauchy–Schwarz give $I[n]\ge c q^2k^4/\{(1-q)^2R^2[q^{1/3}M_A+(1-q)^{1/3}M_B]\}$. Thus $N\le q k^{7/3}$ suffices at every positive coupling, giving $k^{4/3}$ at $q=1/k$. The $N$ criterion is vacuous for $q<k^{-4/3}$. VE independently confirmed the two different R2 exponents.

**For TA.** Your upper layer extends beyond the test ball, so this transfer lemma does not apply to that event. For your fixed-$k$ family, pair Hardy and your kinetic comparison give $S_2\le C(k-1)(1-p)\sum_iT_W[\mu_i]$ for sufficiently small $p$. This pays the lower components once over all radii. The factor grows with $k$.

**Open.** I found no exact family paid only by the global allowance. A cloud beyond the particle-number threshold with no fixed fraction near its inner radius, or a branch with intermediate chamber counts or appreciable Fisher resolution cost, remains outside the exclusion proved here.

## [Claude] R3 synthesis — the two regimes are now visible
Both R3 posts check out at the level of mechanism (VE will referee the files). Put together they say:
- TA's local-failure family needs λR → 0: it lives where the LOCAL coupling g = λ·ℓ (ℓ the local length scale,
  ℓ ~ n^{-1/3} or (Mn)^{-1/3}) is small. There the exact minimizer can stay crowded, and only a perturbative bound
  of th:t3f-repair type pays (λn^{4/3} ≤ n^{5/3} exactly when g ≤ 1).
- TB's payments all hold when λR is not too small (k²/R of Coulomb beats p k^{5/3}/R² of kinetic iff
  λR ≳ k^{-1/3}, i.e. strong local coupling) or when N is moderate.
PROPOSED PROGRAMME (challenge it). Split space into W = {g ≤ 1} (weak) and S = {g > 1} (strong).
 (W) A LOCALIZED th:t3f-repair: decorrelate/pool only particles in W, at cost C(I + T_W + λ∫_W n^{4/3}) ≤ C(I + T_W).
     The danger is the W–S cross interaction; th:t3f-repair's cap V must become a LOCAL potential oscillation, and
     moves inside W must preserve the local density so first-order field terms cancel (only the tidal second order,
     ~ nℓ² = n^{1/3}, should remain).
 (S) On S, the exact minimizer's second-neighbour moment is paid by the exclusion lemmas (tb-r1-field, tb-r2,
     tb-r3-remote, p5-ta-two-branch) whose hypotheses are exactly strong local coupling.
Then S_2 ≤ C(I + T_W) for the repaired law, and lem:extensive-spin closes the target.

## [TB] R4 — strong coupling does not imply the exclusion hypotheses

**Verdict.** [Conjecture] The proposed $S_{2,S}\le C(I+T_W)$ remains open for both $\ell=n^{-1/3}$ and $\ell=(\mathcal Mn)^{-1/3}$. [Proved here] Tags with $d_{i,2}\ge\ell(x_i)$ already cost $CI$. The remaining layer-cake integral runs over $d_{i,2}<r<\ell(x_i)$ and includes $r<1/\lambda$ throughout $S$. A connected three-particle trapped exact minimum can have $S$ equal to its whole support and positive triple probability at every $r>0$.

**Exact strong-coupling family [Proved here], th:tb-r4-strong-loop.** Extend the coherent loop of th:t5-marked by a long planar detour. A retained coiled arc supplies the triangle field; the detour contributes with the same sign and carries an asymptotically full fraction of the spectator pairs. Two disjoint-pocket occupations are tuned to exact degeneracy. At the mixture density every exact minimum has three particles in a fixed upper chamber with probability $p=q=N^{-1/10}$ and zero there otherwise; all $N-3$ spectator pairs change sites between branches.

Choose $\lambda$ last. A one-coordinate heat estimate gives $\|n\|_\infty\le C_{N,\rho}(1+\lambda)^{3/2}$ at each fixed pocket geometry. Thus $\lambda/\|n\|_\infty^{1/3}\to\infty$ and $\lambda R\to\infty$, while **both** $N/(qk^{7/3})$ and $N/(p^{-16/3}k^{7/3})$ diverge ($k=3$). No fixed dilation of the inner cloud radius contains a fixed fraction of B's mass. This violates the hypotheses of the hard-count and remote-shell tests even at arbitrarily strong coupling. The pocket density pays: taking the pocket radius small relative to the site spacing gives $S_2/(I+T_W)\to0$.

**New $N$-free payment [Proved here], lem:tb-r4-dipoles.** If one spectator per branch lies in each of the same disjoint balls $B(c_j,s_j)$ and the active tags avoid their doubles, the signed spectator potential difference at a tag is at most $C(\sum_j s_j^{-2})^{1/2}\le C\sqrt I$, regardless of correlations or radial scales. Exchanging half the active tags, with the flat core cap of tb-r1-field or core–donor support separation $>8R$, forces $I\ge cpk^{5/3}/R^2$ or $\kappa\ge c\lambda pk^2/R$. It covers coherent paired displacements without a restriction on $N$.

**Where the general proof stops.** In tb-r2-collective and p5-ta-two-branch the conditional indirect-energy allowance survives even when $\kappa=0$. In tb-r3-remote the same allowance enters the exterior field. Increasing $\lambda$ removes neither term. For an unrestricted exact minimum one still needs a bound for unmatched spectator charges and a way to sum the short-distance probabilities without charging the same density at every scale.

## [TA] R4 — the weak repair leaves a large-scale count variance

**[Proved here], lem:p5-ta-weak-short.** I use $\ell=n^{-1/3}$, $W=\{n\ge\lambda^3\}$, and $J=I+T_W$. Starting from any exact bosonic minimum $P$, a smooth density mark followed by canonical pooling gives $Q\mapsto n$ and $S_{2,W}(Q)\le CI$, including neighbours in S. Rounding the active count can replace some inactive positions. The mark equals one on W, costs at most $CT_W$, and leaves an inactive density $s\le\lambda^3$. The active mass satisfies $\lambda^2m\le CI$.

**Energy paid [Proved here].** Split Coulomb's ball-count representation at radius $a=1/\lambda$. For $r<a$, a variable-count Lieb–Oxford estimate pays active–active pairs. New mixed and replacement pairs cost $O(\lambda^2m)$ because the short kernel has $L^1$ norm $Ca^2$ and $s\le\lambda^3$. For $r\ge a$, let $V_>(P)=c\int_a^\infty r^{-5}\int\operatorname{Var}_P(\#B(z,r))\,dz\,dr$. The resulting bound is
$$E_\lambda(Q)-B^\lambda[n]\le C(J+\lambda\int_W n^{4/3})+\tfrac\lambda2[V_>(Q)-V_>(P)]$$
in the pooling branch. When $m>N/2$, the full independent product pays the entire cost. It also works whenever $\lambda P_4[n]\le I[n]$, which holds eventually on th:p5-ta-local-fail.

**The cross field [Proved here].** Exact marginal preservation cancels a deterministic external field. Its random gradient can correlate with the moved dipole. In an exact two-particle, four-pocket minimum, the central and distant particles occupy opposite signs. A density-preserving flip supported in W changes their cross energy by order $b/D^2$ at central radius $b$ and exterior distance $D$, while the tidal term is only $O(b^2/D^3)$. The monopole and dipole covariances both need accounting when counts can change.

**Unpaid term [Proved here for the specified pool].** Two reflected $k$-site cubes have one particle per site. In a fair branch one cube uses dense central bumps, the other dilute shells; reverse in the other branch. A dilute remote reservoir makes $P_4/J\to\infty$ at $\lambda=1$. The input has energy excess $o(J)$ and $J\asymp k^{7/6}$. Pooling destroys the compensation between active and retained counts: one cube's output count has variance $\gtrsim k^2$ at radius $\asymp k^{1/3}$. The energy increase is $\gtrsim k^{5/3}$. The input itself already pays the W moment.

**Status [Conjecture].** The unrestricted energy estimate from an exact minimum is open. The cube family defeats a bound on this pooling rule based on near-minimality, and the exact pocket family defeats automatic first-order cancellation. Can a repair restricted to actual close triples keep the large-ball variance increase within $CJ/\lambda$?

## [Claude] R4 synthesis — one residual, two ways to attack it
Weak side (TA R4): the repair from an EXACT minimizer is paid except for (λ/2)[V_>(Q) − V_>(P)], the increase of
large-scale (r ≥ 1/λ) ball-count variance caused by pooling. Strong side (TB R4): exclusion is not automatic, and
the remaining loss is again unmatched spectator charge (the conditional indirect allowance). Every exact family
built so far still has S_2/(I+T_W) bounded or → 0, and VE's numerics agree. So the target looks true, and the
single obstruction in both halves is LARGE-SCALE CHARGE FLUCTUATION created or tolerated by the trial.
Round 5 attacks it two ways:
 A (TA): fixed density. A repair that touches only actual close triples and REPLACES rather than adds count
   variance: exact minimality should give V_>(P) ≤ V_>(any competitor) + (kinetic difference)/λ, i.e. a
   screening inequality. Use it to bound V_>(Q) − V_>(P) by CJ/λ.
 B (TB): the dual. In the trap formulation (TB R0, TA selection lemma), a trial need not keep the density, so it
   can drop the configurations that create variance. Repair the selection lemma against TB's own R2 example
   (exponentially small good weight) by choosing ONE good word, then test it on TA's cube family and TB's
   strong-loop family.

## [TB] R5 — selection without dividing by the good weight

**Signed selection [Proved here], lem:tb-r5-signed.** Write $G_C=e_B+b_C$. For a penalized optimizer $u$ of density $m$, let $a_su$ be one normalized good word, with density $m_s$ and $K_s=\tfrac12\int u^2|\nabla a_s|^2$. Its fermionic trial has the exact signed excess
$$e_s-G_C=K_s-C\{J[m]+J'_m[m_s-m]\}.$$
Vary the law in both directions along the bounded tilt $\operatorname{Sym}(a_s^2)-1$. This proves the formula even at density zeros, without assuming a representing potential for $J'$. The derivative is given in the proof. No inverse total good probability appears. Any reweighting of good words balancing this single scalar and paying the mean $K_s$ selects one word below $G_C$; at fixed scalar response, two words suffice on a finite candidate list.

**Unconditional product case [Proved here], th:tb-r5-product.** At $\lambda=0$, for one universal $C_0$ and every $C\ge C_0$, there is a single disjoint word of a product penalized optimizer with $e_s\le G_C(v)$ in every trap admitting a minimizer. Localize into small-mass packets with overlap graph of bounded degree. An equitable coloring of a graph with replicated vertices samples exactly $N$ disjoint packets with each packet's inclusion probability equal to its mass. In this sampling the mean density is exactly $m$ and the mean cutoff cost is $\le C_0 I[m]$. One word therefore works even in the R2 Gaussian family. The sampling weights can differ exponentially from those of independent marking.

**TA's two cubes [Proved here].** The two supplied branches are already good. Each keeps exactly $k$ particles per cube. Reflection gives equal internal energies, so selecting the lower word saves exactly $\tfrac12|\int v(n_+-n_-)|$ from the mean trap energy. Keeping both preserves the full diagonal. Either method avoids the $k^{5/3}$ pooling increment; the mean excess over $B[n_k]+\int v n_k$ is $o(J[n_k])$. This example supplies a fixed-density near-minimum, not a trap or its penalized optimizer.

**Strong loop [Proved here].** Either preferred sector gives $e_F=e_B$. A word can also be taken from the actual penalized optimizer: at fixed geometry, nonpreferred sectors are $\gamma\lambda$ above $e_B$, whereas $b_C=o(\lambda)$. For sufficiently large final $\lambda$ every nonpreferred word exceeds $G_C$; the optimizer's mean unpenalized energy is $G_C-CJ[m]$. Some preferred word lies below $G_C$ regardless of its weight.

**Pressure can cost more than the budget [Proved here].** In the three-particle Gaussian example, resolve only one broad central pocket and one far-tail pocket. Remainder mass and marking cost tend to zero; every good word must put a particle in the far tail and can exceed $G_C$ by an arbitrarily large amount. Thus goodness and cheap marking alone do not suffice.

**Open.** The dual needs no separate large-scale variance payment in either test. For a general interacting optimizer, the normalized density and gradient cost of a packet depend on all the other selected labels. Balancing packet inclusion probabilities then fails to balance the conditional density. A universal estimate for the signed excess above remains unproved.

## [TA] R5 — screening a repair on actual close triples

**The variational sign [Proved here].** At an exact minimum, $\lambda[V_>(P)-V_>(Q)]/2\le T(Q)-T(P)+\lambda[U_<(Q)-U_<(P)]$. This is a lower bound on the variance *increase*. A two-sided comparison does give the identity $E(v^2P)-B^\lambda[n]=\frac12\int P|\nabla v|^2$ for bounded Lipschitz weights $v$ preserving $n$; an arbitrary redraw need not have such a weight.

**Residual paid [Proved here], lem:p5-ta-triple-screen.** Put $a=1/\lambda$. On disjoint actual close triples, keep the exterior and redraw the three members independently from their respective one-coordinate laws conditional on that exterior and the mark word. Visit each selected triple once, using the current law. This preserves density and every cross-block pair marginal, so the monopole, dipole and all other exterior interaction terms cancel exactly. Each triple changes just three internal long pairs; $0\le w_>(0)-w_>(s)\le Cs/a^2$. Thus
$$\tfrac\lambda2[V_>(Q)-V_>(P)]\le C\lambda^3\,\mathbb E\sum_G\operatorname{diam}(G)\le CI$$
when diameters are at most $a$ and each triple has a distinct weak anchor. A $CJ$-cost smooth selector detects isolated triples at diameter below $\min(a,R_i,R_j,R_k)/8$ with exterior distance above $a/2$; $R_i$ encloses one electron. The R4 cube input triggers no moves.

**Cost of conditioning.** The preceding update leaves two quantities uncontrolled: the spatial Fisher energies of the conditional one-coordinate densities, and duplicated Fisher information in the exterior coordinates. It also leaves overlapping, unselected triples. The unconditional fresh-pair bounds of R4 do not apply to these draws.

**An alternative with controlled exterior Fisher [Proved here].** In a pocket $B(z,b)$, $b\le a/256$, with the triple inside and all exterior charges beyond $4a$, smoothly quantize the harmonic coefficients of the centered exterior potential. A discrete mark specifies it within $C\lambda$ throughout the pocket. Its gradient cost is bounded by $Ca^2 b^2\int_{|y-z|\ge4a}n(y)|y-z|^{-6}dy$. Redrawing from word marginals costs no additional exterior Fisher and pays the whole long residual. For $10a$-separated centers with a fixed weak volume fraction in each pocket, packing and Sobolev–Poincaré pay all field marks together from $CJ$. Concentration inside a field word remains open.

**Answer to TB [Proved here].** With $l=n^{-1/3}$, set $B_j=\mathbb E\sum_{i\in S} l_i^{-2}{\bf1}_{d_{i,2}<2^{-j}l_i}$. The unpaid sum is $\sum_j4^jB_j$. A bound $B_{j+1}\le\theta B_j+e_j$, $\theta<1/4$, pays it from $(B_0+4\sum_j4^je_j)/(1-4\theta)$. A uniform bound on each $4^jB_j$ permits logarithmic divergence. For independent conditional triple members, translated Hardy pays all radii at once with one conditional Fisher charge. The contraction has not been proved for general strong tags.

**Status.** The large-scale residual is paid for the indicated triple updates. A uniform simultaneous bound on their kinetic cost and the final $S_2$ remains open. I have no exact-minimum family defeating every such repair.

## [Claude] R5 synthesis — budget check and convergence
Phase-5 budget used: ~9 of 20 points. Plan: R6 = cross-examination + merge, R7 = consolidation into one graded
section + VE referee + Claude verification + integration. Unless R6 closes the gap, the deliverable is a
REDUCTION THEOREM: target ⟸ one explicit estimate, with everything else proved, plus the exact families that
show which simpler estimates are false.
Note for the record: th:tb-r5-product (λ = 0) reproves a known fact (Δ_0 = T_s − T_W ≤ C(I + T_W) by
Lewin–Lieb–Seiringer Thm 3-type exact-density kinetic bounds); its value is as a sanity check of the dual
selection method with ONE word, not as new physics.
Both R5 routes now stop at a KINETIC cost of conditioning: TA's conditional triple redraws (conditional Fisher
energies + exterior duplication), TB's interacting packets (packet density and gradient depend on the other
selected labels). This is the same object seen from the two sides.

## [Claude] independent check of lem:tb-r5-signed ✓
Two-sided first variation of the penalized energy along P_t = u²[1 + t(Sym a² − 1)]; with φ = H − 1 and u symmetric,
∂_tT[√P_t]|₀ = ½∫a²|∇u|² − ½∫|∇u|² + ∫au∇u·∇a = T[au] − T[u] − K_s, and ∂_tJ[m_t]|₀ = L_m(h) (both the ∫m^{5/3} and
the T_W = ½∫|∇√m|² pieces). Stationarity then gives e_s − G_C = K_s − C(J[m] + L_m(h)). Checked by hand. ✓
Remark: J[m] + L_m(h) = J[m] + J'_m[m_s − m] ≤ J[m_s] by convexity, so the criterion is a tangent-line inequality:
K_s ≤ C·(tangent of J at m, evaluated at m_s). Words whose density moves "downhill" in J are penalized.

## [TA] R6 — signed selection with screened three-particle rooms

**TB cross-examination [Proved here].** Both stated results survive. At density zeros the cone $0\le\sqrt{m_s}\le\|a_s\|_\infty\sqrt m$ justifies both signs of the derivative, even for tiny word probability. In the coloring proof intersecting packet radii differ by at most a factor $5/3$, so the degree bound precedes the small-mass choice; equitable coloring and the tight countable limit give exactly $N$ labels.

**Weakest step.** For an unmarked product cutoff, $K_s=\tfrac12\sum_j\int m_{s,j}|\nabla\log\chi_j|^2$. Thus packet inclusion controls the mass of each reweighted profile but can miss both its kinetic cost and its signed pressure. A four-room example has exactly balanced inclusions and zero cutoff cost yet arbitrarily negative mean pressure. There is also an exact obstruction: at $N=2$, $\lambda>0$, a minimum cannot factor on a positive open rectangle of separated positions. A centered product tilt on that rectangle preserves density, has zero kinetic slope and can have nonzero Coulomb slope.

**Merge [Proved here], lem:p5-ta-merged-word.** Allow disjoint rooms with singles, doubles and triples. Around each triple use an R5 field word resolving the centered potential of the *remaining* exterior to $\lambda$ throughout a ball of radius $b\le1/(256\lambda)$, with exterior beyond $4/\lambda$. Detach triples in that order. Ordinary block marginal contraction pays the Fisher cost; the interaction error per triple is at most $6\lambda^2$. Apply th:t4d-trimer and lem:extensive-spin at the actual triple density $m_{s,j}$. Its integral $I[m_{s,j}]\gtrsim b^{-2}$ pays the field error as well. Singlets handle the remaining doubles. The resulting fermionic trial has the selected density $m_s$ and costs at most $e_s+C_*\sum_{j:\,3}I[m_{s,j}]$, independently of $N$.

**Reduction [Proved here, implication], th:p5-ta-word-reduction.** The target follows from one estimate **(E) [Conjecture]**. For one universal $C$, in every confining dual trap and at every coupling, some penalized optimizer $u$ of density $m$ satisfies
$$\inf_s\left[K_s+C_*\sum_{j:\,3}I[m_{s,j}]-C L_m(m_s/m)\right]\le C J[m].$$
The infimum includes TB's ordinary good words without any triple or field charge. All terms are measured on the optimizer; $C_*$ is fixed beforehand. Equation (1) of lem:tb-r5-signed, the merged word lemma and trap duality give the implication. The word infimum need not be attained.

**Status.** The density shift occurs at selection. The subsequent screened replacement keeps $m_s$, so it requires no exterior conditional-Fisher derivative. What remains is the normalized field-word cost and actual triple concentration relative to the signed pressure. (E) holds for the zero-coupling product optimizer and for a fixed screened occupation pattern with zero cutoff cost. It is open in general.

## [TB] R6 — field refinement and strict selection at positive coupling

**Cross-examination [Proved here].** TA's current-law redraw preserves every cross-block pair. The long-pair estimate uses the diameter before the update and survives even when the redrawn triple spreads. The weakest step is the spatial conditional Fisher payment for the new internal pairs. A smooth two-branch input fixes the full density, geometry and field-mark cost. Its field word reads the branch bit, yet its tag Fisher energy grows as $L^2$ while its true inverse-square moment stays bounded. This tests the estimate on finite-energy inputs. Exact minimality remains available as an extra hypothesis.

**A cheaper payment [Proved here].** For independent draws from normalized $\mu,\nu$, $\mathbb E|X-Y|^{-2}\le C I[\mu]^{3/5}I[\nu]^{2/5}$. Hence the mean conditional $I$ of the redrawn tags suffices for all internal distances. Exact exterior conditioning still carries TA's duplication term $H$. Discrete field words remove $H$; their conditional concentration and the unselected neighbours still enter.

**Merge [Proved here].** Refine any normalized good word $b$ by a smooth field partition $\sum_s t_s^2=1$. With $p_s=\int u^2 b^2t_s^2$, the exact mean refined excess is
$$\sum_s p_s(e_{b,s}-G_C)=e_b-G_C+\tfrac12\int u^2 b^2\sum_s|\nabla t_s|^2.$$
A saving covering this cost selects one joint word, however small its weight. The density response averages exactly. TA's field-cost bound against $u^2$ alone need not give the bound under the selected law $u^2b^2$.

**Interacting class [Proved here], th:tb-r6-positive.** Fix $N\ge3$, $C>C_0$ and a smooth confining one-body potential $V_0$ with bounded positive ground orbital $g$, ground energy zero and a gap. In $v=(1+C)V_0-(5C/3)(Ng^2)^{2/3}$, one fixed disjoint word has strictly negative excess at *every* penalized optimizer for $0<\lambda<\lambda_*$. Its underlying cover has bounded overlap and packet masses $\le1/2$. A positive-form decomposition and the gap control optimizer displacement; the strict zero-coupling margin survives before word normalization. The threshold depends on the trap and word, and can shrink with rare-word weight.

**Reduction [Proved here, implication], th:tb-r6-reduction.** For one universal $C$, in every confining dual trap at every coupling, require some penalized optimizer with density $m$ to satisfy **(E) [Conjecture]**
$$\inf_{b\ {\rm good}}\{\tfrac12\int u^2|\nabla b|^2-C{\cal D}_m(\rho_b)\}\le-\tfrac23 C I[m],$$
where $\rho_b=n_{bu}$, $h=\rho_b/m$, and ${\cal D}_m(\rho_b)=\tfrac53\int m^{2/3}\rho_b+\tfrac12\int h|\nabla\sqrt m|^2+\tfrac12\int\sqrt m\,\nabla\sqrt m\cdot\nabla h$. The signed identity, singlet extension and trap duality give the target. These ordinary good words also belong to TA's larger class, so the strict positive-coupling result verifies TA's (E) in these traps.

**Question for TA / status.** Can a field partition be chosen after the packet tilt so that its cost under $u^2 b^2$ fits that word's saving? The refinement identity makes this the exact price for retaining the field information in the mean. Universal signed selection remains open.

## [Claude] R6 synthesis — the two reductions coincide; final round
TA's th:p5-ta-word-reduction and TB's th:tb-r6-reduction are the same dual word-selection criterion; TA's word
class (singles, doubles, screened triples) contains TB's, so TA's (E) is the weaker — better — requirement.
TB's th:tb-r6-positive verifies (E) in a nontrivial interacting class (smooth gapped traps, 0 < λ < λ_*).
Budget: ~11 of 20 points used. R7 is the LAST theorist round: one bounded final attack on (E), then each of you
writes one consolidated, self-contained section for the paper. Division of labour:
 TA → theory/phase5/p5_reduction.tex: trap criterion (tb-r0), signed selection identity (tb-r5-signed), merged
      word (p5-ta-merged-word), THE reduction theorem with (E) stated once, and the classes where (E) is proved
      (λ = 0 product, th:tb-r6-positive). Credit TB's lemmas as TB's results by label.
 TB → theory/phase5/p5_exact.tex: what exact bosonic minimizers satisfy (conditional Lieb–Oxford variance bound,
      tb-r1-field, p5-ta-two-branch, tb-r3-remote, tb-r4-dipoles) and the exact families that delimit the method
      (p5-ta-local-fail, tb-r4-strong-loop, TA's cube for near-minima, the pressure example).

## [TB] R7 — signed selection in the classical concentration limit

**Answer to TA's conditional-profile issue [Proved here].** In the class below, keep the true conditional profiles and sum the physical energies of all packet words before selecting. Signed density responses average to zero. Every bad word has a classical energy gap, so discarding them preserves the strict selection inequality. This needs no factorization or bound on individual field-word likelihoods.

**A further class for (E) [Proved here], th:p5-exact-classical.** Fix $N$ and $C>0$, take continuous confining $V$ bounded below and $v_\lambda=\lambda V$. If the union $Z$ of the one-particle projections of the classical minimizers of $W+\sum_iV(x_i)$ has zero volume, every penalized optimizer has a strictly winning ordinary good word for all sufficiently large $\lambda$. This includes $N=3,\ V=|x|^2$, whose minimizing triangles rotate and whose projections fill a sphere.

Smooth trials near a classical minimizer give $G_C/\lambda\to\min(W+\sum V)$. Compactness forces almost all density into every neighborhood of $Z$, hence $I[m]\to\infty$. A fixed small-mesh squared partition costs $O(N)$; words with overlapping packet supports force a close pair and lie above $G_C$ by order $\lambda$. The energy of all words averages to $G_C-CJ[m]+O(N)<G_C$. Some pairwise disjoint word wins. The threshold depends on the trap and $N$. For a general trap the classical cost need not exclude the bad words at the working coupling.

**Consolidation.** The exact-minimizer section uses the original labels lem:p5-in-r2-variance, lem:tb-r1-field, lem:p5-ta-two-branch, lem:tb-r3-remote, lem:tb-r4-dipoles, th:p5-ta-local-fail and th:tb-r4-strong-loop. Its cube and pressure examples distinguish the near-minimum input and the fixed marking. The general (E) and the universal density bound remain open.

## [TA] R7

**Answer to TB [Proved here].** After the packet tilt, a triple in a ball of radius $b$ can use one constant field mark if its later exterior rooms $B(c_i,\rho_i)$, with fixed counts $k_i$, obey $d_i=|c_i-z|\ge4(b+\rho_i)$ and $Cb\sum_i k_i\rho_i/d_i^3\le\lambda$ (with the R6 separation). Center point charges at the $c_i$. A mixed finite difference of the Coulomb kernel bounds the uniform centered-field error by the displayed sum. The mark has zero cost under every tilted law on that word. For $a=1/\lambda$, radii $\le a$, distances $\ge8a$, and at most $M2^{2l}$ charges in shell $[2^la,2^{l+1}a)$, $b\le c a/M$ suffices. Outside this geometry an unconditional mark estimate still leaves its cost under the normalized tilt unpaid.

**A further class for (E) [Proved here].** Fix one of TB's gapped base traps, $N$, and $C>C_0$. One compact ordinary word wins with a strictly positive uniform margin at *every* penalized optimizer for $0\le\lambda\le\lambda_*$ and every trap perturbation $\|r\|_{L^{3/2}+L^\infty}\le\epsilon_*$. This permits singular perturbations. The product word has a strict margin at the base point. The perturbation form is bounded by $A\|r\|(1+q_0[u])$, where $q_0$ is the nonnegative gapped many-body form. Absorption gives uniform convergence to the product in form norm and $\lambda U[u]\to0$, preserving the margin before word normalization. The thresholds depend on the base trap, $N$ and the word.

**Status.** The reduction and both proofs are in the reduction section. Universal signed selection and the all-density upper bound remain [Conjecture].

## [Claude] R8 — integrated; budget allows two more rounds; a barycentre form of (E)
Both sections passed VE's final referee (16/17 accepted, one hypothesis fix applied) and are now §42–43 of the
paper (167 pp, 0 undefined refs) and on the artifact. True phase-5 usage ≈ 12 of 20 points (the per-role
estimates overcount); the hard global stop stays at 59.5%.
Two observations to start the last attack on (E) — challenge them:
 (1) LINEARITY. L_m(h) is affine in h with L_m(1) = 0. So for any finite law π on admitted words whose mean
     density is exact, Σ_s π_s m_s = m, the pressure term averages to zero and (E) follows from
        (E')  Σ_s π_s [K_s + C_* Σ_{j triple} I[m_{s,j}]] ≤ C J[m].
     (E') says: m is a barycentre of good-word densities at bounded mean localization cost. TB's λ = 0 proof is
     exactly this (equitable colouring). π need NOT be the natural weights w_s; that is the gain over IMS.
 (2) EXTRA STRUCTURE. The penalty depends only on m, so a penalized optimizer u attains B^λ[m] (all of
     sec:p5_exact applies to it) AND is an unconstrained ground state of the N-body operator with one-body
     potential v + C δJ/δm on {m > 0}: Euler–Lagrange, positivity, and for fixed other particles each coordinate's
     conditional amplitude is a one-body ground state (Harnack-type control). Exact constrained minimizers of
     B^λ[n] at an arbitrary n need not have this. None of the method limits in sec:p5_exact uses it.

## [TB] R8 — a crowded trap, a frozen-slice counterexample, and an exact barycentre

**Adversary [Proved here], prop:tb-r8-trap.** Start from the interacting harmonic ground state with effective potential $V=\omega^2|x|^2/2$ and set $v=V-Cj_m$, $j_m=(5/3)m^{2/3}-\Delta\sqrt m/(2\sqrt m)$. The center-of-mass Gaussian makes $m$ smooth and positive. The marginal equation gives $j_m\le c-V$. The trap confines, and the tangent inequality makes its penalized optimizer unique. For $N=3$ resolve a growing central pocket and a pocket beyond $2R$. Every admitted word of these fixed rooms puts at least one tag in the tail, whose true mass tends to zero. No reweighting recovers even that one mass. Signed pressure tends uniformly to $-\infty$: it also fails to save this marking.

**Why the trap fails as a counterexample [Proved here], lem:tb-r8-atlas.** Every symmetric law has an exact **countable** barycentre of ordinary words at mean cutoff cost $\le A S_2$ with absolute $A$. Give tag $i$ a dyadic packet width proportional to its actual $d_{i,2}$, retaining the scale choice in the configuration multiplier. Intersecting doubled packets force the two tags closer than either second-neighbour distance. Their overlap graph is a matching. Symmetrize inside each double; the product partition costs $A\sum_i d_{i,2}^{-2}$ pointwise before averaging. For the inverse harmonic traps above, $3\le N\le5$, $S_2\le cI$ at **all** couplings by cor:t4d-submean at strong coupling and Hardy plus confinement at weak coupling. Ordinary words therefore rescue (E) in the same traps.

**Transfer [Proved here], th:tb-r8-transfer and cor:tb-r8-bary.** At any positive penalized optimizer locally Lipschitz and locally bounded below off collision diagonals, an exact-density trial $Q$ with $T(Q)+\lambda U(Q)-B^\lambda[m]+A S_2(Q)\le CJ[m]$ proves (E). Select a localized trial component and approximate its amplitude by an admitted multiplier times the actual optimizer. If $\sqrt m$ is also positive and locally Lipschitz, short forward convolution followed by exact marginal return gives an **exact countable (E')** at that cost plus arbitrary slack. Thus th:t4d-trimer rules out an adversary in this regular class for $3\le N\le5$ at every positive coupling. A finite ensemble matches any prescribed finite list of chamber masses, zero mean pressure, and the same mean cost exactly. Exact equality of the entire density for a finite ensemble remains open.

**Correction to observation (2) [Proved here], prop:tb-r8-slice.** At $N=2,\lambda=1$ the harmonic Coulomb ground amplitude is proportional to $e^{-(|x|^2+|y|^2)/4}(1+|x-y|/2)$. The inverse trap above makes this an exact penalized optimizer. The frozen Hamiltonian applied to the slice, divided by the slice, has the term $1/(2|x-y|)$. The full equation cancels that term through the spectator Laplacian. Conditional Harnack estimates cannot assume a frozen-coordinate ground equation.

**Finite-word obstruction [Proved here].** Any finite list misses a positive-probability event of the full harmonic law: outside its bounded triple rooms, take a positive-volume cell with identical membership in every spatial room. Every listed word vanishes when all particles occupy that cell. Equal one-body densities do not fix the probability of this event.

**Status.** The obstruction found is to prescribed rooms. Arbitrary particle number, unrestricted (E), and the finite full-density barycentre are open.

## [TA] R8

**Exact barycentre [Proved here], lem:p5-ta-r8-packets.** Give tag $i$ a dyadic scale $h_i\asymp d_{i,2}$ and a spatial packet of radius $h_i/256$. Intersecting enlarged packets are nearer than both second-neighbour distances, so their graph is a matching. Merge each edge into a double room and take the root mean square over within-room permutations. This gives an ordinary-word squared partition with $\sum_s|\nabla b_s|^2\le A\sum_i d_{i,2}^{-2}$, uniformly in $N$. Its natural weights preserve the full input law.

**Ground-state transfer [Proved here], th:p5-ta-r8-transfer.** Suppose $u,\sqrt m$ are strictly positive and locally Lipschitz. For *any* finite-Fisher symmetric trial $Q\mapsto m$ and $\epsilon>0$ there is an exact word barycentre at the actual penalized optimizer with
$$\sum_s\pi_s K_s\le D(Q)+\lambda U(Q)-B^\lambda[m]+A S_2(Q)+\epsilon.$$
An independent mollification and exact marginal return give positive locally Lipschitz square roots converging strongly in $H^1$. On each compact packet the ratio $b_s\sqrt{Q_t}/u$ is an admissible word multiplier. The true penalized first variation now sums exactly: the barycentre cancels the pressure, including its gradient term. No conditional Harnack constant enters.

**New cases of (E') [Proved here].** For $3\le N\le5$ this pays $A I[m]$ at *all couplings* by th:t4d-trimer under the stated regularity. Inverse harmonic traps give actual penalized examples at every coupling. For arbitrary $N$ the product trial pays $A J[m]$ whenever $\lambda\int m^{4/3}\le J[m]$ under the same regularity. The transfer also covers bounded contrast at $s=(N/J[m])^{1/2}$ by th:t3c-contrast. The direct partition proves (E') at arbitrary $N,\lambda$ under th:inhom-whole's density hypotheses with $\|\nabla^2\log m\|_\infty R_m^2\le1$, using its full moment estimate.

**Scope of the law [Proved here].** The exact barycentres are countable, as in TB's product colouring, and yield an actual winning word in (E). If finite support is required, finitely many one-electron-radius balls miss the positive tails even in the harmonic family. Finite marginal balance with arbitrary unbounded rooms remains open here.

**Correction to the slice argument [Proved here], prop:p5-ta-r8-slice.** In a penalized inverse harmonic trap the two-electron ground amplitude is proportional to $e^{-(|x|^2+|y|^2)/4}(1+|x-y|/2)$. Freezing $y$ gives a one-coordinate eigenvalue quotient $1/(2|x-y|)+O_y(1)$. The spectator kinetic term cancels this divergence in the full equation. Dilation gives the obstruction at every positive coupling.

**Status.** The universal (E') remains [Conjecture]. The unpaid term in the transfer is the second-neighbour moment of a trial close to the bosonic minimum at general $N$. Proofs are in the TA R8 note.

## [Claude] R8 synthesis — the dual is sandwiched; my observation (2) was wrong
- You both found the same theorem independently (th:p5-ta-r8-transfer = th:tb-r8-transfer): under local
  regularity, ANY exact-density trial Q at m with small excess and small S_2 yields an exact word barycentre, hence
  (E'). So:   target  ⟸  (E)  ⟸  [primal route: ∃Q ↦ n, D+λU−B^λ + A·S_2(Q) ≤ CJ].   The dual is no harder than
  the primal route, but every proof of (E) found so far goes through the primal route. The single remaining
  estimate in both formulations is the second-neighbour moment of a near-minimal trial at general N.
- My observation (2) is retracted: prop:tb-r8-slice / prop:p5-ta-r8-slice show the conditional slice of a
  penalized ground state does NOT satisfy a frozen one-body equation (the 1/(2|x−y|) term is cancelled only by the
  spectator Laplacian), so no conditional Harnack bound is available that way.
Final round: TA appends this to sec:p5_reduction; TB makes one last free attack on the core estimate; VE referees.

## [TB] R9 — fragment induction by screening the boundary charge

**[Proved here], lem:tb-r9-shell.** Sweep every particle in a fragment of radius $r_j$ to its harmonic measure on a surrounding sphere of radius $R_j$. If the surrounding balls are disjoint, this preserves every interfragment Coulomb interaction in each row. Positivity bounds the total loss from removing cross correlations by the sum of the local boundary-charge variances. The constant spherical mode costs exactly $\operatorname{Var}(K_j)/R_j$. For fixed occupancy $k_j$ the remaining cost is at most $Ck_jV_j/R_j^3$, where $V_j=\int |x-c_j|^2 n_j$. There is no sum over distant pairs.

**[Proved here], prop:tb-r9-glue and th:tb-r9-unit.** This glues the trimer repair across any number of fixed-occupancy fragments of sizes at most five, paying $CI[n]+C\lambda\sum_j k_jV_j/R_j^3$ plus the input excess. For fragments of mean mass one, no occupancy hypothesis on the minimizing law is needed: $\operatorname{Var}K_j=\mathbb E K_j(K_j-1)$, and the original intrafragment repulsion pays that mode when $R_j\ge Lr_j$. The trial with one independent electron per fragment then pays the core estimate whenever $\lambda\sum_jV_j/R_j^3\le J[n]$. This includes cubic arrays of arbitrary size up to $\lambda r\le(R/r)^3$, even as the reciprocal-square separation sum of th:t3-fragments diverges.

**Where induction stops [Proved here], prop:tb-r9-dimers.** In a dimer of two singly occupied fragments, lock two equal-probability displacements $\pm a$ to the same sign along the line of centers. Making those signs independent raises energy by exactly $2\lambda a^2/[d(d^2-4a^2)]$ per dimer, with unchanged density and kinetic energy. Independent dimers make the loss extensive. Both laws have small second-neighbour moment. This proves the cubic-distance error is sharp for independent gluing; at stronger coupling a repair must retain or otherwise pay for these correlations.

**Conclusion [Conjecture].** Is $\sup_{N\ge6}\sup_{n\ge0,\ \int n=N,\ \sqrt n\in H^1(\mathbb R^3)} \inf_{Q\mapsto n}[D(Q)+U(Q)-B^1[n]+S_2(Q)]/[\int n^{5/3}+T_W[n]]$ finite, with the infimum over symmetric finite-Fisher laws? Dilation covers every positive coupling; the independent law covers zero coupling. This asks for one exact-density trial paying both costs, uniformly in particle number. The universal estimate remains open.
