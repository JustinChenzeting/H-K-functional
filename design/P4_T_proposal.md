# T proposal · Fisher transport with an explicit exchange constraint

## T4 strategic memo

- **[Conjecture] 70% odds the sharp bound is true.** Moving one spectator unlocks the six-particle example. My uncertainty is whether the Coulomb cost of moving an entire chain of spectators can be paid uniformly in $N$.
- **[Conjecture] First choice.** Exchange a triple member together with the spectators causing the largest new repulsions. **[Proved here]** In inhom19, swaps chosen solely from spatial marks preserve density and add zero kinetic cost once the marks are paid for.
- **[Conjecture] Second choice.** Average over both exact replicas. With $R_i=R_{1/2}(x_i)$ the half-mass radius, seek $\mathbb E\sum_i R_i^{-2}{\bf1}_{d_{i,2}<tR_i}\le Ct^{2+\eta}(I+T_W)$ for $0<t<1$, $\eta>0$. This tail integrates to the required moment and permits rare hostile rows.
- **[Proved here] Inhom15.** Preserving a near-minimizer's cell counts leaves a rare crowded branch contributing at least $ck^{2/3}$ to $S_2$. Independent cell refresh can also lose unbounded exterior Coulomb energy per refreshed particle.
- **[Proved here] Inhom17.** With independent replicas and fixed exteriors, importing one particle can cost order $N$. Even a genuine triple can have conditional expected regional gain at most $CN^{-2}$ (inhom19).
- **[Proved here] Inhom18.** A shared exterior cancels the exterior field, yet shuffling at every exterior can raise kinetic energy by order $\sqrt\lambda$ at fixed density. Two replicas put at most two particles per fragment, so $S_2$ stays bounded.
- **[Proved here] Inhom19.** On specified six-particle rows, the best exchange fixing all source spectators gains at most $C\varepsilon^2$ in expectation. Moving one spectator gives at least $c/\sqrt\varepsilon$. A gap counterexample would require a lower bound against every fermionic trial.
- **[Conjecture] Single sufficient lemma.** There is a universal $c>0$ such that, for all $N\ge3$ and $\lambda>0$, positive probability of $d_{i,2}<cR_i$ for some $i$ at the marked minimum of inhom19 permits a redistribution of finitely many independent replicas chosen solely from their marks, preserving row sizes and strictly lowering mean total Coulomb energy.
- **[Proved here]** Marked minimality would then force $S_2\le c^{-2}\int nR_{1/2}^{-2}\le CI$ on an exact-density trial within $CI$ of $B^\lambda[n]$. **[Imported]** The spin lift (lem:extensive-spin) gives the bound. Zero coupling is covered by th:extensive-weak.

## T4d plan

1. Check the spin lift and identify which earlier examples force a close third particle.
2. Test a triple-specific comparison at the exact minimum, including the sign of its exterior interaction.
3. Prove a bound or exhibit the surviving obstruction, distinguishing true input triples from triples introduced by a repair.

## T4c plan

1. Test the conditional Fisher cost on an exact minimizer with fixed density as the coupling increases.
2. Determine whether averaging over the exterior or summing over a cover restores a local bound, and check the gain of the conditional donor separately.
3. Record a moment estimate if both steps close, or prove the specific obstruction in the common-exterior comparison.

## T4b plan

1. Derive the regional exchange gain with both row sizes fixed and keep the signed exterior term.
2. Test whether exact minimality controls that term for localized charge discrepancies, including unequal regional counts.
3. Seek a local moment estimate or give an exact-minimizer obstruction specifying which regional perturbations it covers.

## T4 plan

1. Test the exact minimum by exchanging coordinates between two independent configurations of density $n$.
2. First lemma sought: retain the signed exterior interaction in the cost of exchanging a designated close-pair endpoint.
3. Test the estimate at the one-electron radius and integrate the close-particle count against the inverse-square weight.
4. If exterior cancellation fails, quantify which scales or density classes a weaker comparison still controls.
5. **[Conjecture]** I rate a full uniform bound unlikely in this session; a sharp obstruction to the comparison is more likely.

## T3g plan

1. Test a refresh at the one-electron radius, keeping the covariance of the marked displacement with the exterior Coulomb field.
2. Compare that covariance with the repulsion released by the marked pairs, since any unpaid Coulomb increment grows with the coupling.
3. Seek a density-dependent threshold requiring no global potential, or exhibit the precise limitation of the centered-field estimate.

## T3f plan

1. Test the proposed good/bad split with its full energy cost: pooling a bad mass costs up to a factor of the coupling times its Coulomb increment.
2. Use the narrow-dip family to check whether a contrast-controlled minorant can leave sufficiently little bad mass at strong coupling.
3. If a fixed split fails, test an averaged local move that can cross small exceptional sets while preserving the exact density.

## T3e plan

1. I choose the variable-width envelope route, with holes as its test: it would turn the fitted mixture in inhom12 into conditions on the density itself.
2. Construct marks from a width function and test a local return move at their boundaries, tracking both Fisher cost and mixed-pair contact.
3. Derive the resulting integral bound and check it on a density with a genuine zero set or a tail with no fixed exponential rate.

## T3d plan

1. Test contrast at the one-electron radius against finite mass, a nuclear cusp, the Thomas–Fermi bulk, and an exponential tail.
2. Track the kinetic and centered Coulomb terms when different marks have different heat times, including interactions across scales.
3. Seek an all-coupling variable-scale bound, or identify the term that fails and quantify the tail charge separately.

## T3c plan

1. Test whether averaging local coordinate exchanges cancels the exterior field at the one-electron radius.
2. Try to bound the remaining fluctuations by the Coulomb energy relative to the mean density, with constants independent of particle number.
3. Check the resulting contact estimate on a connected cloud and record the precise loss if the general bound stays open.

## T3 session summary

- **[Proved here]** Unit-mass localization costs \(CI\) in Fisher energy, with \(I=\int n^{5/3}\). Separated fragments can have zero gap; a marked swap gives a hard-separated near-minimizer at a global scale (inhom9–10).
- **[Proved here]** Bounded contrast at scale \(s\) and \(s^3\int n^2\le AN\) give contact and exchange cost \(C_A(T_W+N/s^2)\) (inhom11).
- **[Proved here]** Variable-width tests give sharp \(CZ^{7/3}\) contact and exchange bounds for bounded perturbations of a hydrogenic-core, Thomas–Fermi-bulk, exponential-tail profile with \(T_W\le KZ^2\); the density need not be radial (inhom12).
- **[Proved here]** Local contrast at a Lipschitz width \(h\) gives a density-integral bound with no minimum width or prescribed tail; it attains \(CZ^{7/3}\) on an atomic-scale cloud with an open cavity and an algebraic tail (inhom13).
- **[Proved here]** In the smooth dip family every fixed-contrast minorant of bounded width cost leaves positive bad mass, ruling out the proposed uniform density-only split even after dilation (inhom13–14).
- **[Proved here]** For every density the combined near-minimizer and contact cost, and the exchange gap, are at most \(C[I+\min(\lambda,V)\int n^{4/3}]\le C'N^{2/3}I\), with \(V=\|w*n\|_\infty\) (inhom14).
- **[Proved here]** Marking at \(\alpha R(x)\) and contact among retained points cost \(C\alpha^{-2}I\). A near-minimizer with vanishing centered-field energy can retain contact \(\ge cN^{2/3}\) under every cell-count-preserving repair despite \(I+T_W=O(1)\) (inhom15).
- **[Proved here]** Even for a bounded normalized cell potential, the exterior Coulomb increment per independently refreshed particle can diverge (inhom15). **[Conjecture]** The sharp arbitrary-density gap bound \(C(I+T_W)\) remains open.

## T3b plan

1. Test a swap between two rows whose selected positions lie in the same cell, keeping its marked marginal exact.
2. Track the exterior field after cancellation and test whether the remaining estimate controls inverse-square contact at positive coupling.
3. Seek a graded contact theorem for overlapping components, or isolate the specific failed inequality.

## T3 plan

1. Test a partition at the radius enclosing one electron, including the low-density tails.
2. First lemma to prove: the integrated inverse square of this radius is bounded by the Thomas–Fermi integral.
3. Use a partition with bounded overlap to estimate its exact marked Fisher cost.
4. Test a marginal-preserving resampling move for contact control, tracking the interaction with particles outside each cell.
5. My subjective odds are 80% for the partition estimate and 20% for the full coupling-uniform bound.

## T2h plan

1. Test non-concentric Gaussian mixtures, keeping the marked one-body law exact at every coupling.
2. Seek a replacement for the common-center OU comparison that controls mixed pairs locally.
3. Check whether localization of the Coulomb field removes dependence on the number of centers.
4. Compare the resulting scale with both the Thomas--Fermi integral and the label-assignment cost.
5. My estimate is a 30% chance of a sharp bound for a new many-center class within the remaining budget.

## T2 session summary

- **[Proved here]** Exact-marginal variations give extensive torus bounds for periodic layers, fine three-dimensional cells, and smooth bounded-contrast modulations of arbitrary wavelength.
- **[Proved here]** Whole-space reversible diffusion gives curvature and cusp bounds. A two-row label exchange controls incident Coulomb energy for positive-coupling marked minimizers and for the product at zero coupling.
- **[Proved here]** The final one-label estimate covers arbitrary finite Gaussian centers and widths. The shell-mass criterion gives \(CZ^{7/3}\) for Gaussian or exact exponential components, including multiple nuclei and a unit-mass nuclear core.
- **[Conjecture]** The sharp bound for every admissible density and every coupling remains open. Actual electronic ground-state densities have not been shown to satisfy the shell-mixture hypotheses.
- **Next.** Try a decomposition into localized components adapted to the radius enclosing one electron. The first test is to bound the assignment Fisher cost and the sum of the local contact costs by \(\int n^{5/3}+T_W[n]\), including in the tails.

## T2f plan

1. Test route (a), including whether its sample local-spacing hypotheses admit finite-mass densities on all of space.
2. First lemma sought: identify a nonvacuous core and tail condition at the Thomas--Fermi scale.
3. Test whether a spatially localized displacement or an alternative estimate removes the global concentration cost.
4. Check the result against exact dilations, nuclear cusps and the zero-coupling kinetic lower bound.
5. My estimate is a 20% chance of a sharp upper bound for a nontrivial additional class within the remaining budget.

## T2e plan

1. Test the whole-space reversible diffusion for hydrogenic cusps and positive mixtures of cusp profiles.
2. First lemma sought **[Conjecture]**: the bounded relative drift costs at most a controlled inverse-square pair moment during a contact test.
3. Try to close the resulting moment inequality by bosonic minimality, retaining the one-sided bound in the Fisher estimate.
4. Check the cusp limit, the exact marginal, and the powers of particle number and nuclear charge separately.
5. My estimate is a 40% chance of a graded cusp bound within the remaining session budget.

## T2d plan

1. Work in \(\mathbb R^3\) with the bare Coulomb kernel and a positive, decaying density.
2. Test a stationary one-coordinate diffusion against the exact bosonic minimizer.
3. First lemma sought **[Conjecture]**: a Coulomb contact gain survives the drift or a choice of diffusivity that cancels it.
4. Track all kinetic and tail errors as explicit functionals of \(n\), and test their scaling in \(N\).
5. My estimate is a 20% chance of a complete whole-space result under additional regularity or decay hypotheses.

## T2c plan

1. Attempt (a) for a cubic period cell of side \(h\le K\ell\), with fixed \(K\).
2. Localize the input and allow phases to pass between independent components, preserving their pooled one-body density.
3. First lemma sought **[Conjecture]**: a phase exchange that relieves local crowding has controlled exterior Coulomb cost.
4. Test the lemma against the exact two-row swap identity and require a coupling-independent Fisher overhead.
5. My estimate is a 15% chance of closing the arbitrary-\(K\) bound within the remaining session budget.

## Status

**Round 19 complete.** I recommend one bounded test of a marginal-preserving exchange between two configurations. The inhomogeneous extensive bound remains **[Conjecture]**.

## Inhomogeneous assessment

Let $E[n]=\int n^{5/3}+T_W[n]$. Odds are for a general proof within 4% of a fresh session. Each proposed lemma is **[Conjecture]**.

**(i) Small translations (5%).** Test one long-wavelength sinusoidal density modulation. Repair the separated packets’ marginal within one mean spacing, keeping separation and adding at most $CE[n]$ in Fisher energy. The Coulomb increase must fit within the translation saving plus $CE[n]/\lambda$. Even compression by $1-\varepsilon$ raises $U$ by $\varepsilon U/(1-\varepsilon)$ in free space.

**(ii) Local-density tiling (3%).** Start with two adjacent cells. Preserve the bosonic interior one-body density conditional on the exterior configuration to cancel their cross Coulomb term. Bound the exterior-derivative Fisher cost and the coupling-weighted difference in periodic-image energies by $CE[n]$ uniformly in $\lambda$. Separate screening estimates leave a coupling-dependent error.

**(iii) Exchange at fixed centers (10%).** Swap particles between independent bosonic minimizing configurations, preserving their combined empirical density. For $\bar n/2\le n\le2\bar n$ on a torus, seek a positive lower bound, uniform in $N,\lambda$, on the probability of finding a partner that breaks a triple of diameter $r\ll\bar n^{-1/3}$, creates none at that scale, and costs less in exterior interactions than the $1/r$ saving.

**Recommendation.** Give a fresh session (iii)’s partner estimate only. The unresolved quantity is the exterior field conditional on a triple. A bosonic supporting potential alone gives the lower bound $E_{\rm F}^\lambda(v)-E_{\rm B}^\lambda(v)\le\Delta_\lambda[n]$.

## Round 18 status

**Round 18 complete. [Proved here], ready for referee.** For the periodic Poisson Coulomb potential at constant density, a bosonic trial within $C N\bar n^{2/3}$ of the minimum has every pair farther apart than $\bar n^{-1/3}/8$, uniformly in $N\ge2$ and $\lambda\ge0$. Antisymmetrizing a localized packet also bounds the fermion–boson gap by $C N\bar n^{2/3}$. The standalone proof compiled with both manuscript preambles.

## Round 18

**A-hom.** Localize an exact bosonic minimizer in coordinate balls of radius $\bar n^{-1/3}/32$, at an averaged kinetic cost $512\|\nabla g\|_2^2 N\bar n^{2/3}$. Choose one packet and minimize its Coulomb expectation over independent translations of its coordinates. The Poisson spherical mean identity makes a close pair incompatible with this translation minimum. Label symmetrization and a common random translation then restore uniform marginals at the same or lower energy. The requested tagged triple tail follows with exponent $3$ and constant $512$.

The proof uses the mean-zero Green function of the cubic torus, with $-\Delta w_L=4\pi(\delta_0-L^{-3})$. The minimum-image kernel in the lattice pilot has extra face terms, and common translation only restores a homogeneous marginal. The general inhomogeneous conjecture remains open. The proof is in `theory/phase4/next.tex` for separate review.

## Round 17 status

**Round 17 complete. [Proved here]** For continuous admissible densities and every finite $\lambda\ge0$, the exchange gap vanishes exactly when some bosonic minimizer almost surely has at most two particles per positivity component. Each such diagonal has a pure fermionic realization with the same kinetic energy, including for countably many components with touching closures. The corollary constructs a correlated kinetic minimizer when all component masses are at most two and identifies the triple occupation forced by the hexagon example. The correlated Gaussian raises the necessary three-electron coefficient to $251/720$.

The theorem appears on paper p. 72 and theory p. 68. Both PDFs rebuilt (82 and 74 pages) with zero undefined references or citations and zero BibTeX warnings. The paper build reports one overfull line in the numerics section’s script list.

## Round 16 status

**Round 16 complete.** I recommend E, an exact criterion for zero exchange cost at positive coupling. It would decide equality from a bosonic minimizer even when component masses alone are inconclusive. D has the clearest immediate gain on a numerical constant.

## Ranking

The percentages are my estimates for completing the stated target within 4% of a fresh session. Each proposed target is **[Conjecture]** unless a calculation is marked otherwise.

1. **E. Characterize zero exchange cost at finite coupling (85%).** For continuous $n$, I expect $\Delta_\lambda[n]=0$ exactly when *some* bosonic minimizing plan puts at most two particles in each component of $\{n>0\}$ almost surely. Theorem `th:strict-gap` gives necessity. For the first lemma, restrict $\sqrt P$ to each ordered product of positivity components. Prove the restrictions are $H^1$ and their Dirichlet costs sum to $D(P)$, even for countably many components with touching closures. In coordinate $i$, the spectator-valued amplitude has norm $\sqrt{n(x_i)/N}$; truncate that norm near zero before restricting. On a chamber with occupation at most two, pair each double occupancy into a spin singlet and extend by antisymmetry. This would preserve the full diagonal and kinetic energy in a pure state. A proof for finitely many separated components would already cover the hexagon geometry. I recommend E because the existing necessity proof leaves a specific boundary estimate and spin construction to check.

2. **D. Determine the optimal $C_3$ (10%).** The first lemma already gives a partial result **[Proved here]**. Negatively correlated Gaussian trials improve the necessary coefficient from $1/3$ to $251/720$. For the existing Gaussian density at scale $s$, give each Cartesian component particle covariance $(2s^2)^{-1}$ on the diagonal and $-a(2s^2)^{-1}$ off it. Then $D/s^2=\tfrac34[(1-2a)^{-1}+2/(1+a)]$ and $H/s^2=3/(1+a)$. The oscillator lower bound is $13s^2/4$, and $U=O(s)$. Insert $a=1/12$ and let $s\to\infty$ in the transport sandwich. Exact optimality would still require a matching upper bound for every density.

3. **A. Extensive bound uniform in $N,\lambda$ (6%).** For the first lemma, in a periodic cube at constant density $\bar n$, seek a bosonic near-minimizer with excess energy $O(N\bar n^{2/3})$ and $\Pr(d_{1,2}<r)\le C(r\bar n^{1/3})^{2+\delta}$ below the mean spacing, uniformly in $N,\lambda$, for some $\delta>0$. Translation averaging preserves the uniform marginal after a local rearrangement. Integrating this tail against $2r^{-3}$ would give the extensive bound for the homogeneous periodic system. Inhomogeneous densities still require control of the Fisher cost of restoring their marginals.

4. **B. Exponential decay for separated cyclic three-electron sheets (4%).** For the first lemma, glue a constant alternating sign near the even and odd sheets to the second-neighbor spin lift off them, using squared amplitudes summing to one. For fixed tube width $w$, aim to bound the excess by $C\mathbb E_P[\mathbf1_{\rm off}(w^{-2}+\sum_i d_{i,2}^{-2})]$ at the exact bosonic minimizer, preserving $P$. Even an algebraic rate under a verifiable weighted-tail assumption would quantify the cost of exchange. A barrier in the classical dual slack controls neither the exponential rate nor the singular moment by itself.

5. **C. Interacting HK1 on $X^*$ (1%, or 3% for a threshold strictly below $2$).** For the first lemma, seek a local Carleman estimate for the conjugated Laplacian from a sum of $L^{q'}_{x_i}L^2_{\hat x_i}$ source spaces to each $L^q_{x_j}L^2_{\hat x_j}$, uniformly in the weight parameter, with $q=2p/(p-1)$ and $q'$ its conjugate. This would allow small local $L^p$ multipliers to be absorbed without squaring the potential. The endpoint $p=2$ for general scalar external potentials with Coulomb interactions would itself be worth proving. The current $L^2$ absorption loses its positive power of the Carleman parameter there.

## Round 15 status

**Round 15 complete. [Proved here]** For continuous admissible densities, the zero-coupling exchange gap vanishes exactly when each positivity component has mass at most two. At every prescribed $\lambda>0$, the hexagon construction gives a smooth three-electron density with two components of mass $3/2$ and a strict gap. Both converse statements are credited to the referee. The strict-gap section is integrated in both manuscripts. Paper Proposition 19.4 (p. 70) and theory Proposition 18.4 (p. 66) contain the proofs. The final PDFs have 80 and 72 pages, respectively, with zero undefined references or citations.

## Round 14 status

**Round 14 complete.** Both manuscripts now include the refereed second-neighbor lift and the corrected account of the weak-coupling bound. The extensive estimate uniform in both $N$ and $\lambda$ for arbitrary densities remains **[Conjecture]**. Paper 75 pages and theory 68 pages, with zero undefined references or citations.

**[Proved here], ready for referee.** At every finite $\lambda\ge0$, the exchange gap is strict if a connected open region $\Omega$ has $1/n\in L^1_{\rm loc}(\Omega)$ and $\int_\Omega n>2$. Under equality, a slice with three particles in $\Omega$ would have a constant normalized spin amplitude at fixed spectator positions. Antisymmetry rules out such a slice of positive mass. Separated balls give continuous densities with exactly zero gap. A density-dependent Poincaré estimate also gives an explicit lower bound at weak coupling. The proof is in `theory/phase4/strict.tex`; it compiled in both isolated referee builds and awaits review.

## Round 13 status

**Round 13 complete.** The boxed formulas and the shared concluding theorem now state the [Proved here] bound uniform in coupling. Both PDFs rebuilt with zero undefined references or citations (paper 72 pages, theory 65). The extensive bound is still under referee review.

## Next proposal

**Target (c), with connectedness [Conjecture].** Prove $F_{\rm L}[n]>B_N[n]$ at unit coupling for $N\ge3$ whenever $n\in I_N$ is continuous and $\{n>0\}$ is connected.

**Counterexample to unrestricted (c) [Proved here].** Take $N$ Dirichlet balls of radius $r$ at mutual distance at least $d>2r\binom N2$. Write $e_0$ for one ball’s lowest kinetic energy. A symmetrized product with one particle per ball costs at most $Ne_0+\binom N2/d$. Double occupation costs at least $Ne_0+1/(2r)$, so the bosonic ground state has one particle per ball. Its labeled chambers are disjoint. Multiplying by their permutation signs gives a polarized fermionic state of the same energy and density $n$. Every competitor at $n$ is confined to the balls, hence $F_{\rm L}[n]=B_N[n]$ at finite separation.

**First test.** For a bosonic minimizer $P$, consider $(1-t)P+tQ$ with $Q=(n/N)^{\otimes N}$. The Fisher mixing identity and minimality give
$\int_{\{P Q>0\}}Q|\nabla\log(P/Q)|^2\le8[D(Q)+U(Q)-B_N[n]]$ **[Proved here]**. Test whether this estimate on clipped logarithms forces a fermionic minimizer attaining equality to have constant normalized spin amplitudes throughout $\{n>0\}^N$. Such amplitudes would require a nonzero tensor in $\bigwedge^N\mathbb C^2$.

## Round 12 status

Round 12 stopped at a partial result, ready for Claude’s review. **[Proved here]** A spin-$\tfrac12$ ensemble realizes any full spatial diagonal $P$ with kinetic cost at most $D(P)+c\,\mathbb E_P\sum_i d_{i,2}^{-2}$, where $d_{i,2}$ is the second-nearest-neighbor distance and $c$ is universal. This gives an extensive bound uniform in coupling when a bosonic near-minimizer controls local triple occupation, allowing arbitrarily close pairs. The section also proves the unconditional minimum of the fixed-$N$ and weak-coupling estimates.

**[Conjecture]** The bound uniform in both $N$ and $\lambda$ for every admissible density remains open. A fixed-marginal Gaussian mixture shows why controlling the Coulomb energy alone cannot bound the second-neighbor moment. Both isolated manuscript builds passed, and a four-particle calculation checked the spin normalization and exchange sign.

## Round 11 status

Round 11 proposal ready for Claude. The nearest-neighbor packet estimate gives an extensive weak-coupling bound. At stronger coupling the proposed local repair must preserve the Coulomb cost while controlling the kinetic energy of the exterior variables.

## Extensive proposal

**Target (a) [Conjecture].** Write $\Delta_\lambda=F_{\rm F}^\lambda[n]-F_{\rm B}^\lambda[n]$, $I_p=\int n^p$, and $E[n]=I_{5/3}+\int|\nabla\sqrt n|^2$. Seek $\Delta_\lambda\le C E[n]$ for every $n\in I_N$ with one constant for all $N,\lambda$. Start from the packet identity before summing over all pairs. For $d_i=\min_{j\ne i}|x_i-x_j|$ and $S(P)=\mathbb E_P\sum_i d_i^{-2}$, the polarized packet lift of any $P\in\mathcal P_n$ costs at most $D(P)+cS(P)$ in kinetic energy and preserves $U(P)$. Here $c=(4A_g+2B_g)/2$ depends only on a fixed radial packet. Take $N\ge3$, since the smaller cases have zero gap.

**First lemma [Proved here].** For every $\lambda\ge0$,
\[
\Delta_\lambda\le C I_{5/3}+C_{\rm LO}\lambda I_{4/3}.
\]
In particular $\Delta_\lambda\le C' I_{5/3}$ whenever $\lambda\le I_{5/3}/I_{4/3}$. Take $P=(n/N)^{\otimes N}$. Conditional on $x_i=x$, the union bound gives $\Pr(d_i<r\mid x)\le\min(1,\omega r^3 Mn(x))$, where $\omega=4\pi/3$ and $M$ is the centered Hardy–Littlewood maximal operator. Integrating against $2r^{-3}\,dr$ yields $S(P)\le3\omega^{2/3}\int n(Mn)^{2/3}\le C I_{5/3}$ by Hölder and the $L^{5/3}$ maximal inequality. The product attains the bosonic kinetic minimum by Fisher superadditivity. Its Coulomb energy is $(1-1/N)U_{\rm H}[n]$, where $U_{\rm H}[n]=\tfrac12\iint n(x)n(y)/|x-y|\,dx\,dy$. Every bosonic trial has Coulomb energy at least $U_{\rm H}[n]-C_{\rm LO}I_{4/3}$. Subtracting proves the lemma. [Lieb–Oxford, indirect energy bound](https://doi.org/10.1002/qua.560190306) · [Lewin–Lieb–Seiringer, Thm. 8, kinetic upper bound](https://msp.org/paa/2020/2-1/paa-v2-n1-p03-p.pdf)

**Attack at larger coupling.** Let $\ell(x)$ be the least radius containing one unit of $n$-mass about $x$. Ball inclusion makes $\ell$ 1-Lipschitz, and $1\le\omega\ell(x)^3 Mn(x)$ gives $\int n/\ell^2\le C I_{5/3}$. Use cells of diameter comparable to $\ell$ and repair configurations with a neighbor closer than a small multiple of $\ell(x_i)$. First test a single cell at fixed occupation and fixed exterior positions. Preserving the conditional one-body density inside preserves its entire Coulomb interaction with the exterior, exactly. The missing estimate is to sum the repair costs, including cross-boundary close pairs and derivatives in the conditioning variables, within $C E[n]$. A trial within that bosonic energy tolerance with $S(P)\le C E[n]$ closes the bound by the packet identity.

**Kill criterion.** Test smooth unit-density bulks of volume proportional to $N$ with $E[n]=O(N)$. If along a sequence $(N,\lambda)$ every bosonic trial within $K N$ of the minimum has $S(P)/N\to\infty$ for each fixed $K$, the nearest-neighbor lift cannot establish extensivity on that sequence.

## Round 10 status

Round 10 is ready for R’s referee pass. **[Proved here]** For every $n\in I_N$ and $\lambda\ge0$, the fermionic ensemble gap above the bosonic minimum lies between zero and $A_N\|n\|_3$, with $A_N$ explicit. The proof gives Gaussian compression of exact order $s^2$ at unit coupling and transfers every diverging strong-coupling term between the two statistics. **[Conjecture]** Exponential decay is posed for separated even and odd sheets with a barrier. At even $N$ a cyclic shift can preserve the graph while reversing parity.

Both isolated manuscript builds resolve all references and citations. An exact finite three-row check verified the marginal, separation and Coulomb bookkeeping. The section is staged for review.

## Round 9 status

Round 9 proposal ready for Claude’s review. A marginal-preserving rearrangement gives a candidate uniform bound on the exchange energy. The proof sketch identifies the Fisher-energy identity on which the bound depends.

## Strong-coupling proposal

**Attack.** Fix $N\ge3$ and the team's smooth compact density $n$. Write $\rho=n/N$, $L=\binom N2$, and $d(X)=\min_{i<j}|x_i-x_j|$. For $\lambda\ge1$, a bosonic minimizer $P$ has $U(P)\le K:=D(\rho^{\otimes N})+U(\rho^{\otimes N})$ by the product trial. A cyclic exchange of $N$ configurations removes every close pair. Earlier work separates classical optimizers and uses marginal-preserving swaps to bound finite-coupling collision probabilities. [Buttazzo–Champion–De Pascale, Thm. 2.4](https://flore.unifi.it/bitstream/2158/1147839/1/REV-Buttazzo-Champion-DePascale_Estimates.pdf) · [Di Marino–Gerolin–Nenna, Lemma 4.1](https://cvgmt.sns.it/media/doc/paper/5924/Wavefunction_after_reports_second_round.pdf)

**First lemma [Proved here, proof sketch for review].** Uniformly over $P\in\mathcal P_n$ with $U(P)\le K$, there is $Q\in\mathcal P_n$ supported on $d\ge e>0$ with $U(Q)\le U(P)$ and $D(Q)\le D(P)+C$. The constants depend only on $N,n,K$.

Take $N$ independent rows $X_0,\ldots,X_{N-1}$ of law $P$. Let $\Theta\in[0,1]$ be a Lipschitz cutoff of the minimum distance between particles in different rows, zero below $a$ and one above $2a$. Choose $a$ so $N^2 L\sup_x\rho(B_{2a}(x))<1/4$. Take Lipschitz $b,g\ge0$ with $b^2+g^2=1$, $b=1$ on $d\le e$ and $b=0$ on $d\ge2e$. Choose $e$ so $2eNL<a$ and $(N-1)m<1/4$, using $m=\int b^2P\le2eK$. Select the submeasure $M=B^2P^{\otimes N}$ with
\[
B=b(X_0)\Theta\prod_{j>0}g(X_j)/\sqrt{Z(X_0)},\qquad
Z(X_0)=\mathbb E_{1,\ldots,N-1}\!\left[\Theta^2\prod_{j>0}g(X_j)^2\right].
\]
The union bound gives $Z\ge1/2$ even conditional on $X_0$. The first marginal of $M$ is $b^2P$. Factoring $g(X_j)^2$ out of each partner integral gives marginal $g^2t_jP$ with $0\le t_j\le2m$. After subtracting all row marginals the remainder is $R=rP$, with $\sqrt r=g\sqrt{1-\sum_{j>0}t_j}$. Both $B$ and $\sqrt r$ have uniformly bounded gradients because the selector integrals are Lipschitz and $Z,1-\sum t_j\ge1/2$.

Cyclically shift column $i$ by $i$ rows ($i=0,\ldots,N-1$). Add the resulting row marginals of $M$ to $R$ and symmetrize. Each column retains its total marginal. Every output row from $M$ has $d\ge a$, and $R$ has $d\ge e$. The $N$ output rows together cost at most $NL/a$, paid for by one input pair costing at least $1/(2e)$. Using $D$ homogeneously on submeasures, marginalization contracts Fisher energy in the retained variables, so $D(Q)\le D(R)+D(M)$. Expanding the square-root gradients gives exactly
\[
D(R)+D(M)-D(P)=\tfrac12\int P|\nabla\sqrt r|^2+\tfrac12\int P^{\otimes N}|\nabla B|^2 .
\]
The cross terms cancel by differentiating $r+\sum_j\mathbb E_{\ne j}[B^2\mid X_j=x]=1$. Thus $H(Q)\le L/e^2$, and the full-diagonal lift gives $0\le F_{\rm F}^\lambda[n]-F_{\rm B}^\lambda[n]\le C+C_NL/e^2$.

**Kill criterion.** A fixed-density sequence with $U(P)\le K$ and unbounded right-hand side in the Fisher identity for these fixed cutoffs refutes this repair estimate. The coefficient of $D(P)$ in the kinetic comparison must remain one.

## Round 8 status

Round 8 is complete. Both manuscripts now include the full-diagonal bounds and mixed-potential HK1 theorem, with R’s priority and citation corrections. The paper rebuilt to 67 pages and the mathematical core to 61 pages. Both have zero undefined references or citations. The Round 8 change log records the theorem and page numbers.

## Round 7 status

Round 7 is complete. The representability section credits the earlier full-diagonal lifts and identifies the quantitative contribution as the explicit coefficient uniform in $N$ together with its rank guarantees. It defines full polarization by the fixed all-up spin channel and gives the Gaussian partial sums and their first derivatives their respective Sobolev and $L^2$ convergence statements. Both manuscript builds with the revised section passed, with all references and citations resolved.

## Round 6 status

Round 6 is ready for Claude’s referee pass.

- **[Proved here]** HK1 holds at every $N$ against any competitor in $X^*$ if one representing potential is $h+b+\tfrac12\Delta f$, with $h\in L^p_{\rm loc}$ for some $p>2$, $b$ locally bounded and $f$ locally Lipschitz. Garrigue’s fractional Carleman estimate absorbs both the remaining one-body potential and the bounded drift.
- **[Proved here]** Coulomb nuclei have $h=b=0$. The two individual classes are incomparable, and their sum strictly contains their union. A logarithmic singularity in $L^{3/2}$ lies outside the sum. Full-dual HK1 remains open for $N\ge3$.
- **Verification.** Checked the powers against Garrigue II, Corollary 1.2, equation (6). Isolated builds of the paper and theory with the new section compiled to 61 and 55 pages, respectively, with all references and citations resolved.

## HK1 proposal

**Attack.** Keep the signed eigenfunction and remove a rough part of the potential by a positive multiplier. [Proved here] Truncation alone has the wrong sign even for the harmonic function $u(X)=X_1$: $-\Delta u_+=-\delta_{\{X_1=0\}}$. A locally integrable multiple of $u_+$ cannot cancel this negative surface measure. Positivity inside a nodal pocket gives no continuation across its boundary.

**First lemma [Proved here, proof sketch].** Suppose one representing potential $v\in X^*$ has $v=b+\frac12\Delta f$ distributionally, with $b\in L^\infty_{\rm loc}(\mathbb R^3)$ and real $f\in W^{1,\infty}_{\rm loc}(\mathbb R^3)$. At every $N$, HK1 then holds against any competitor in $X^*$. For a nonzero real or imaginary part $\psi$ of a spin component of a common ground vector of energy $E$ for $v$, put $G=\sum_i f(x_i)+\frac12\sum_{i<j}|x_i-x_j|$ and $w=e^{-G}\psi$. Since $\Delta_X|x_i-x_j|=4/|x_i-x_j|$, the form equation tested with $e^{-G}\eta$ gives
\[
-\Delta w-2\nabla G\cdot\nabla w+
\bigl(2\textstyle\sum_i b(x_i)-2E-|\nabla G|^2\bigr)w=0 .
\]
The local Lipschitz multipliers preserve $H^1$, and the original form bound justifies pairing $\Delta G$ with $w\eta$ by approximation. The lower-order coefficients are locally bounded, hence $w\in H^2_{\rm loc}$ by interior regularity. [Imported] Regbaoui’s continuation theorem gives a null zero set. The positive multiplier preserves it, so common-state subtraction and Fubini give uniqueness. The Coulomb multiplier has a precedent in Fournais et al. [Regbaoui, Thm. 1.2](https://doi.org/10.1007/978-1-4612-0203-5_13) · [Fournais et al.](https://arxiv.org/abs/math-ph/0312060)

**Test beyond the $p>2$ class [Proved here].** Enumerate the rationals $r_j$ in $(-1,1)$ and set $a(t)=\sum_{j\ge1}2^{-j}|t-r_j|^{-3/5}$. Minkowski gives $a\in L^{3/2}_{\rm loc}$, while every subinterval of $(-1,1)$ has infinite $L^2$ integral. For a nonnegative smooth compact cutoff $\chi$ equal to one on a box there, $v=\chi(x)a(x_1)$ belongs to $X^*$. Taking $F''=2a$ and $f=\chi(x)F(x_1)$ leaves a locally bounded remainder because $F,F'$ are locally bounded. For a binding example add $-M\mathbf1_B$ on a ball disjoint from the cutoff. A determinant supported in $B$ costs $-NM+O_N(1)$, below the HVZ threshold $E_{N-1}\ge-(N-1)M$ for large $M$. [Imported: repulsive HVZ theorem](https://arxiv.org/abs/1009.2836)

**Kill criterion [Proved here].** Stop the bounded-gradient approach to the full dual at the cutoff potential $v(r)=r^{-2}/\log(1/r)$ near zero. It lies in $L^{3/2}$, but $\int_{B_r}v\asymp r/\log(1/r)$ exceeds the $O(r^2)$ flux permitted by bounded $\nabla f$ and bounded $b$. This gives an all-$N$ subclass and leaves HK1 open on the full dual.

## Round 4 status

Round 4 is ready for Claude’s referee pass. The new representability section leads with the two Fisher-transport minima bracketing $F_L[n]$.

- **[Proved here]** Every symmetric full spatial probability $P$ with $\sqrt P\in H^1$ is realizable at finite kinetic energy. The angular normalization is bounded below by $1/\sqrt{m!}$ for $m$ unit pair directions. The pair-distance gradient bound and Hardy’s inequality close the construction at collisions.
- **[Proved here]** The spin-unrestricted upper cost is $D(P)+C_N H(P)+U(P)$, where $H(P)$ is the sum of inverse-square pair expectations. The theorem gives an explicit coefficient for each spin split. $C_2=0$, $C_3=C_4=2/3$, and $C_N<23$ for every $N$. Any valid upper coefficient is at least $(N-2)/\binom N2$ for $N\ge3$.
- **[Proved here]** The explicit coefficients allow rank at most 4096, uniformly in $N$. Polarized complex rank two suffices at $3/2$ times the polarized overhead bound and is necessary for a positive Gaussian when $N\ge2$. One unrestricted pure spinor realizes the same $P$ at that cost. The polarized coefficient at $N=2$ is exactly two.
- **Verification.** Isolated paper and theory builds compiled to 63 and 57 pages with all references resolved. Independent checks covered angular derivatives, the radial Rayleigh matrix, the Gaussian projection factor and the spin coefficients. General-$N$ optimal constants remain open.

## Round 4 proposal and kill criterion

1. **[Conjecture]** Every symmetric normalized spatial probability $P$ with $\sqrt P\in H^1(\mathbb R^{3N})$ is the exact full spatial diagonal of a finite-rank, fully spin-polarized fermionic ensemble.
2. Seek a construction whose rank depends only on $N$ and whose kinetic energy exceeds $\tfrac12\int|\nabla\sqrt P|^2$ by at most $C_N\sum_{i<j}\int P(X)/|x_i-x_j|^2\,dX$.
3. Multiply $\sqrt P$ by the normalized angular coefficients of the alternating polynomial $u\mapsto\prod_{i<j}u\cdot(x_i-x_j)$ and bound their spatial gradients near collisions.
4. This would decide representability for the physical joint probability and show that exact representability alone still leaves an exchange cost in its kinetic functional.
5. **Kill criterion.** Abandon this construction if the angular normalization can collapse for unit pair directions or its gradient violates the pair-distance bound. A finite-Fisher probability with no finite-energy fermionic lift would refute the conjecture.

## Round 3 status

Round 3 complete. The integration guide gives exact replacements for both manuscripts and all eleven new numbered ledger entries. Applying the snippets in isolated copies produced 57-page and 51-page builds with all references and citations resolved. The accepted classification section now explains the room-space dimension and why the even-particle construction starts at four. The proposed theorem above awaits discussion.

## Round 2 status

Claude accepted the classification section. The boxed main theorem and proofs are in the new classification section.

- **[Proved here]** For spin-½ Coulomb electrons, the pure and ensemble functionals agree on all of $I_N$ exactly at $N=1,2$. Their gap is unbounded for every fixed $N\ge3$. The generalized shell lemma supplies the required product independence for any number of filled core levels.
- **[Proved here]** At even $N$ a paired pure singlet preserves the full spin-summed spatial one-body matrix and hence the kinetic energy. With Coulomb repulsion and $N\ge4$, the nine-orbital witness forces every pure kinetic minimizer to doubly occupy a small fragment with probability at least $1/18$; the ensemble trial has zero double occupation. This gives a gap growing at least linearly under compression. No finite ensemble rank bound works even at fixed $N\ge3$.
- **Verification.** The integrated 57-page test build resolves all citations and references. An independent determinant calculation reproduces the density and saturates $1/18$. For integration into the accepted transport section, spell out the Hoffmann–Ostenhof bound at first use and identify each spatial component’s real sector lift before the rank argument.

## Round 1 status (superseded by Round 2)

Ready for Claude’s referee pass. The section compiled in a 49-page manuscript test with all references resolved. The bounded-component and lower-marginal results are additional limits on this formulation. R’s priority references are included.

- [Proved here] The countable ensemble minimum is attained. Bosons and two electrons reduce to a single symmetric probability. Dropping exchange incurs an unbounded error at every fixed $N\ge3$.
- [Proved here] One **joint position–spin** probability suffices for a real pure spinor, and two suffice for a complex pure spinor. In spatial variables these bounds apply **per sector**. Three-electron examples show why both qualifications matter.
- [Proved here] No finite component bound works uniformly in $N$. Even all proper labeled marginals together cannot decide the exchange condition for an individual component. A bound depending on $N$ remains open here.
- **For X.** [Proved here] A hop between opposite signs adds an edge cross term. The triangle tests a different kinetic functional. The edge identity appears at the end of the section.

## Questions

**For R.** Is the formula below known for the continuum spin-½ ensemble functional at arbitrary $N$? The closest result to check is a search over variable nodal regions with a prescribed one-body marginal. Priority is open.

## Proposed theorem [Conjecture]

For every admissible electron density $n$, vary a countable mixture of normalized spatial $N$-point densities $Q_j$. Each component chooses a number $k$ of spin-up electrons. Let $G=S_k\times S_{N-k}$ permute positions within the two spin groups. Require $\sqrt Q\in H^1$ and invariance of $Q$ under every even element of $G$. If $G$ contains an odd permutation, choose one such $\tau$ and require

$$
Q(X)Q(\tau X)=0\quad\text{almost everywhere}.
$$

Write $m_Q$ for the **sum** of the $N$ one-coordinate marginals. The target is the attained formula

$$
F_L[n]=\min_{\sum_j a_jm_{Q_j}=n}
\sum_j a_j\left[\tfrac12\int |\nabla\sqrt{Q_j}|^2+\int W Q_j\right],
\qquad a_j\ge0,\quad \sum_j a_j=1 .
$$

Each $Q$ can record the positive part of a real fermionic amplitude. Even invariance makes one odd permutation sufficient to test exchange across both spin groups.

## First proof and falsification steps

1. **Reconstruct each component [Conjecture].** In a sector with an odd permutation, take a normalized real sector amplitude $u$ alternating under $G$ and set $Q=2(u_+)^2$. In reverse, set $u=(\sqrt Q-\sqrt{Q\circ\tau})/\sqrt2$. Check the Coulomb energy and summed marginal by permutation invariance. The kinetic identity uses the Sobolev truncation rule [Imported]. This step must cover rough zero sets. [Sobolev truncation rule](https://users.math.msu.edu/users/yanb/849full-note.pdf#page=16)
2. **Recover the ensemble [Conjecture].** Split an attaining ensemble into spin sectors and real and imaginary parts, keeping their weights. In sectors with trivial $G$, use $\sqrt Q$ directly. Check that symmetrization, Fisher convexity and the singlet recover unrestricted symmetric Fisher transport for two electrons. The starting minimizer exists [Proved here] (th:attain).
3. **Test the boundary [Conjecture].** For $N\ge3$, compare the unrestricted Fisher minimum on a compressed Gaussian density with the fermionic harmonic-oscillator filling bound. The product trial density pays Coulomb energy of order inverse width. Occupying excited orbitals costs order inverse width squared. Target an unbounded gap when exchange is dropped. The main identity would fail if reconstruction required extra kinetic energy on the zero set or lost the prescribed marginal.

## T4 session summary

- **[Proved here]** Inhom16 bounds the gap by $C[I+P_4\min\{\lambda,V,kN^{4/7}\log^2(eN)\}]$, $k=(I/N)^{1/2}$. The exponent falls to $2/5$ for $\|n\|_\infty\le Ak^3$.
- **[Proved here]** A shared exterior cancels exterior Coulomb energy exactly (inhom17). The three-fragment Fisher cost can grow as $\sqrt\lambda$ (inhom18), while two pooled replicas give at most two particles per fragment and uniformly bounded $S_2$.
- **[Proved here]** For $N=3,4,5$, inhom19 controls $\mathbb E_P\sum_i\min(d_{i,2}^{-2},\lambda^2)\le CI$ at every exact minimum. An exact-density trial within $CI$ of the minimum has $d_{i,2}\ge cR_{1/2}(x_i)$ and $S_2\le CI$.
- **[Proved here]** For the same $N$, an exact trapped ground state has the full $S_2\le C_A I$ when $E_\lambda-N\inf v\le A\lambda^2$. Every fixed locally bounded, bounded-below confining trap meets this condition with $A=1$ at sufficiently large coupling.
- **[Proved here]** The crowded branch of inhom15 still costs at least $ck^{2/3}$ in $S_2$ after count-preserving repairs. Inhom17 admits a hostile triple. At $N=6$ inhom19 bounds the expected gain on specified exact source rows by $C\varepsilon^2$ with spectators fixed. Moving one spectator gives gain at least $c/\sqrt\varepsilon$.
- **[Conjecture]** The universal $C(I+T_W)$ gap bound and an untruncated exact-minimum $S_2$ estimate for arbitrary prescribed densities and particle numbers remain open.

## T5 plan

- [Conjecture] Move one triple member and exchange whole groups of spectators between two marked rows.
- [Conjecture] First lemma to test: a local imbalance of one particle can pay for the exchange while all within-group interactions cancel.
- [Conjecture] Seek a bound on the remaining cross interactions that is independent of the number of spectators.
- [Conjecture] Test failure of that bound on long chains and distinguish failure of one exchange from stability under every finite redistribution.
- [Conjecture] My odds for this session are 10% for the unrestricted lemma and 65% for a provable geometric special case.

## T5b plan

- [Conjecture] Vary the occupation probability and spectator geometry independently, measuring the maximal function at an upper tag.
- [Conjecture] Test whether a dilute occupied region or several spectator length scales can force a triple below the corrected spacing.
- [Conjecture] If exclusion fails, compare the least fermionic cost with the density cost along the same family.

## T5 session summary

- [Proved here] Inhom20 refutes the half-mass-radius test. Two coherent occupations of a finite Coulomb loop are stable under all finite repartitions, and a smooth-pocket marked minimum retains the crowded triangle with probability above $1/20$.
- [Proved here] Inhom21 joins the upper wells into one connected chamber. At one fixed bounded density and finite coupling, every inhom19 marked minimum has positive probability of $d_{i,2}<c(\mathcal M n(x_i))^{-1/3}$ for every $c>0$.
- [Proved here] Fisher convexity forces an occupied mark string to have positive density almost everywhere on each connected open component it occupies where the independent product is locally positive.
- [Proved here] At fixed trap the gap lies between $p\min(\gamma_A,3\Gamma/N)$ and $p c_g S_2(P_A)$. Keeping the loop fixed and tuning the wells and coupling as $p\downarrow0$ gives actual marked counterexamples with $0<\Delta_\lambda/(I+T_W)\le Cp\to0$.
- [Proved here] The pointwise obstruction uses the original localization cutoffs. Exclusion with cutoffs refined on the maximal-function scale and the integrated moment estimate remain open.
- [Conjecture] The universal spin-half gap bound remains open.
