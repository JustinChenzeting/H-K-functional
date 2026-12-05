# IN round 2 | The field of a rare occupied chamber

**Verdict.** All three constructions give the signed $L_{\rm ext}\gtrsim k/R$ in TB's lemma with $\kappa=0$. The first puts too much ordinary density near the chamber. The other two pass both one-body cost tests, but their conditional charge fluctuations exclude an exact bosonic minimum at every $\lambda>0$. The third is the most informative test: even identical spectator laws on the two branches can generate the field through an active–spectator correlation.

## A. Three spectator geometries

Take $k\to\infty$, $R>0$, $p=1/k$, and $N=k+Q$. Each of the $Q$ spectators has charge $+1$ in the repulsive pair energy. Write $g_s(z)$ for the translate to $z$ of a radial probability bump of radius $s$, and $h_s(z)$ for a radial probability shell of inner radius $2s$ and outer radius $3s$. Both are squares of fixed smooth scaled amplitudes. On branch $A$, of probability $p$, all $k$ active coordinates are drawn independently from $g_R(0)$. Branch $B$ has probability $1-p$. Positions are independent given all specified branch choices. Symmetrize at the end.

**[Proved here] Energy ledger.** The table gives orders for these explicit trial laws. $U$ is the bare mean Coulomb energy, so the Hamiltonian charges $\lambda U$. The last column is the kinetic price $H_{\rm ch}=p k^{5/3}/R^2$ **if** the $k$-particle occupation is imposed on fermions. It is the order of the spin-½ Dirichlet filling energy in the ball, weighted by $p$. Establishing that an unconstrained fermionic competitor pays it is a separate requirement.

| Geometry | $L_{\rm ext}$ | $\kappa$ | $U$ | $\int n^{5/3}$ | $T_W[n]$ | $H_{\rm ch}$ |
|---|---:|---:|---:|---:|---:|---:|
| 1. Common shell at the chamber | $\asymp k/R$ | 0 | $\asymp k^2/R$ | $\asymp k^{5/3}/R^2$ | $\asymp k/R^2$ | $k^{2/3}/R^2$ |
| 2. Rare shell at the donor | $\asymp k/R$ | 0 | $\asymp k^2/R$ | $\asymp 1/R^2$ | $\asymp 1/R^2$ | $k^{2/3}/R^2$ |
| 3. Donor opposite a random spectator cloud | $\asymp k/R$ | 0 | $\asymp k^6/R$ | $\asymp k^{1/3}/R^2$ | $\asymp 1/R^2$ | $k^{2/3}/R^2$ |

For a disjoint bump of mass $m$ and scale $s$, the density columns cost constants times $m^{5/3}/s^2$ and $m/s^2$. A group of $q$ independent charges on that bump has self energy of order $q(q-1)/s$. Every occupied pocket identifies the active/spectator label up to permutations of identical factors. The occupied strings have disjoint supports with zero boundary traces, including the two orientations in case 3. Hence the **full** TB cost, including symmetrization, is zero. In fact each trial has kinetic energy $T_W[n]$.

### 1. Common shell at the chamber

**Construction.** Put $D=R/p$, $Q=2k$. In $B$, put the active particles in $g_D(10D e_1)$ and all spectators in $h_R(0)$. In $A$, park the spectators in $g_D(30D e_1)$. Thus the shell is present precisely when the chamber is empty.

**[Proved here] Field and cost.** For $X$ in the chamber, Newton's theorem gives $\mathbb E V_B(X)\ge Q/(3R)$. The other three terms in $L_{\rm ext}$ are $O(Q/D)$. The common shell carries mass $(1-p)Q$. Its density and Fisher costs alone give the leading entries in the table, and its pairs contribute $\asymp(1-p)Q^2/R$ to $U$. At $r=Rk^{-1/3}$, its bulk also contributes order $k$ to TA's $K_n(r)$. This geometry fails before minimality enters.

### 2. Rare shell at the donor

**Construction.** Set $D=R/p$, $H=R/p^3$, $z=10D e_1$, and $Q=\lceil10kD/R\rceil$. In $B$, draw the actives from $g_D(z)$ and the spectators from $g_H(100H e_1)$. In $A$, put all spectators in $h_D(z)$. The rare charge sits around the destination of the proposed tag swap.

**[Proved here] Field and cost.** Per spectator, $V_A(Y)$ averages at least $1/(3D)$, while $V_A(X)$ averages at most $1/(7D-R)$. The $B$-spectator difference is $O(Q/H)$ in total. The rare shell has marginal mass $pQ\asymp k$, the common donor has mass $(1-p)k$, and the parked cloud has mass $(1-p)Q$ at scale $H$. Their density costs follow from the bump rule above. The leading Coulomb term is the rare shell's $pQ^2/D\asymp k^2/R$. The common parking term $Q^2/H$ is only of order $k/R$.

**[Proved here] Why the energy matters.** Resolve $A,B$ and test the charge in a ball of radius $4D$ about $z$. It changes from $Q$ to $k$. The Coulomb variance is at least $c p(1-p)(Q-k)^2/D\asymp k^2/R$. Even with arbitrary internal correlations at the specified branch densities, the Lieb–Oxford allowance is only $O(k^{2/3}/R)$, as calculated below. The independent bosonic product at the same *total* density wins. This compares energies after allowing all spectator occupations.

### 3. A correlation field with identical spectator laws

**Construction.** Set $D=R/p^4$, $Q=\lceil10kD/R\rceil$, and $z_\pm=\pm10D e_1$. On *each* branch choose an independent fair sign $S$ and put all $Q$ spectators in $h_D(z_S)$. In $B$, draw all actives from $g_D(z_{-S})$. In $A$, their central chamber is independent of $S$. The complete spectator law is the same on $A$ and $B$.

**[Proved here] Field and cost.** The two terms evaluated at $X$ cancel in expectation. At $Y$, the independent $A$ row presents the near shell half the time. Its own $B$ row always presents the far shell. Thus $L_{\rm ext}=\tfrac Q2(u_{\rm near}-u_{\rm far})$, where $1/(3D)\le u_{\rm near}\le1/(2D)$ and $u_{\rm far}=1/(20D)$ by spherical averaging. The two shell masses $Q/2$ contribute $\asymp Q^{5/3}/D^2\asymp k^{1/3}/R^2$, and their combined Fisher cost is $\asymp Q/D^2$. Their same-lobe pairs contribute $\asymp Q^2/D$ on every row.

**[Proved here] Why the coarse comparison misses it.** Resolve the sign as well as the branch. Near $z_+$, the tested charge is $Q$ when the spectator sign is $+$, and at most $k$ otherwise. Its variance costs $\gtrsim Q^2/D\asymp k^6/R$, against a conditional Lieb–Oxford allowance $O(k^{8/3}/R)$. For the product packets one can also redraw the spectators' signs independently. This saves order $Q^2/D$ in spectator pairs, adds at most $O(kQ/D)$ in active–spectator pairs and preserves the exact density. A comparison using only the difference of the two mean spectator potentials would miss the entire field.

**[Proved here] Check against TA and the director's price.** In cases 2 and 3, the disjoint bump sums give $\int n^2=O(R^{-3})$ and $\|\Delta\sqrt n\|_2^2=O(R^{-4})$. Consequently at $r=Rk^{-1/3}$, $K_n(r)+D_n(r)=O(k^{-1})=o(pk)$, using $K_n(r)\le |B_r|\int n^2$ and the heat multiplier bound. In all three trials $\kappa+\lambda pL_{\rm ext}\asymp\lambda pk/R$, whose ratio to $H_{\rm ch}$ is $\asymp\lambda R/k^{2/3}$. Field strength for a single swap is a weaker requirement than collective energetic stability.

### The comparison that rules out cases 2 and 3

**[Proved here]** For any finite resolution of a bosonic minimum at $\lambda>0$, with weights $w_a$, summed branch densities $n_a$ and mean $n$, one necessarily has

$$
 \tfrac12\sum_a w_a D(n_a-n,n_a-n)+D(n,n)/(2N)
 \ \le\ C_{\rm LO}\sum_a w_a\int n_a^{4/3}.
$$

Here $D(f,g)=\iint f(x)g(y)/|x-y|$. The independent product at density $n$ has the least possible kinetic energy $T_W[n]$ and Coulomb energy $(1-1/N)D(n,n)/2$. Apply Lieb–Oxford to each resolved branch and expand the quadratic Hartree terms. Testing a charge difference $q$ with a smooth bump of scale $s$ costs at least $c q^2/s$ by field-energy duality. This derivation, including the finite-$N$ term, is recorded in `lem:p5-in-r2-variance`. [E. H. Lieb and S. Oxford, *Improved lower bound on the indirect Coulomb energy* (1981), DOI 10.1002/qua.560190306](https://doi.org/10.1002/qua.560190306)

For case 2 the right side is $O(pk^{4/3}/R+k^{4/3}/D+pQ^{4/3}/D+Q^{4/3}/H)$. For case 3 it is $O(pk^{4/3}/R+(k^{4/3}+Q^{4/3})/D)$. These are **branch** density integrals. Replacing them by the smaller integral of the mean density would invalidate the argument.

**Recommendation.** All three fail as disproof candidates. I would give the theorists case 3 as a control for any proposed field bound. TB's field detects the anticorrelation with the donor. Resolving the spectator orientation exposes the Coulomb cost. The remaining question is whether a more local, distributed correlation can generate the field without an expensive resolved charge fluctuation.

## B. What Fisher mixing results control

**[Imported] The exact deficit is known.** For a two-component mixture, the skew Jensen–Fisher divergence is the weighted sum of relative Fisher informations to the mixture. The second reference treats unequal weights and relates the deficit to the heat derivative of the skew Jensen–Shannon divergence. [P. Sánchez-Moreno, A. Zarzo and J. S. Dehesa, *Jensen divergence based on Fisher's information* (2012), arXiv:1012.5041](https://arxiv.org/abs/1012.5041) · [T. Yamano, *Skewed Jensen–Fisher Divergence and Its Bounds* (2021), DOI 10.3390/foundations1020018](https://doi.org/10.3390/foundations1020018)

**[Proved here] TB's normalization and label permutations matter.** Include branch and permutation in the component index $a$, write $P=\sum_a w_aP_a$, and set $\pi_a=w_aP_a/P$ on $P>0$. With $\mathcal I(P)=\tfrac12\int|\nabla\sqrt P|^2$, expansion of the squares and $\sum_a\nabla\pi_a=0$ give

$$
 \kappa=\tfrac18\sum_a w_a\!\int P_a|\nabla\log(P_a/P)|^2
       =\tfrac12\int P\sum_a|\nabla\sqrt{\pi_a}|^2 .
$$

Thus disjoint branches can have zero resolution cost even for a perfectly identifiable rare event. For a binary smooth mark $\pi_A=\sin^2\theta$, the branch contribution is exactly $\tfrac12\int P|\nabla\theta|^2$. In particular, $\theta=\Theta(k^{-1}\sum_i\chi(x_i))$ gives an upper bound $\|\Theta'\|_\infty^2(2k^2)^{-1}\int n|\nabla\chi|^2$. This supplies a cheap symmetric **count mark**. Assigning the $k$ active labels in TB's swap requires its own estimate if their supports overlap.

**[Proved here] Entropy controls an average over smoothing times.** Smooth *every labeled component* by $e^{t\Delta}$ in $3N$ dimensions. Integration by parts gives $\frac{d}{dt}\sum_a w_a{\rm KL}(P_{a,t}\Vert P_t)=-8\kappa_t$. Hence $\int_0^T\kappa_t\,dt\le H(w)/8$ for smooth finite-entropy data. For binary symmetric components $H(w)$ is the binary entropy. Resolving permutations can raise it. This compares smoothed laws and leaves the unsmoothed cost at the prescribed density uncontrolled. [Yamano (2021), Proposition 1](https://doi.org/10.3390/foundations1020018)

**[Proved here] Arbitrary branch resolutions have no density-only upper bound.** Fix the bosonic product $P=g_R(0)^{\otimes k}$, an exact minimum at $\lambda=0$, and $0<p\le1/2$. With fixed $0<\epsilon<1/2$, choose $\pi_A=p[1+\epsilon\sin(m\sum_i x_{i,1}/R)]$. Reflection gives $\mathbb E_P\pi_A=p$; both normalized components are symmetric and their mixture is exactly $P$. The binary formula yields $\kappa=\tfrac18\int P|\nabla\pi_A|^2/[\pi_A(1-\pi_A)]\asymp p k m^2/R^2$ as $m\to\infty$, since the averaged cosine squared tends to $1/2$. The density, its Fisher energy, its Coulomb energy and the branch entropy stay fixed. A physical occupation constraint could select a much cheaper decomposition.

**[Imported] Direction of the available inequalities.** Carlen's superadditivity compares the Fisher information of a joint law to those of its coordinate marginals. It supports TB's marginal contraction after the swap. For a mixture satisfying a log-Sobolev inequality, applying it to the square roots of the component-to-mixture ratios bounds the mixing entropy *above* by a constant times $\kappa$, hence yields a **lower** Fisher bound. Schlichting controls mixture Poincaré and log-Sobolev constants under component and overlap hypotheses. I found no pointwise upper bound for TB's $\kappa$ at fixed density and positive coupling for physically prescribed, overlapping occupation branches. [E. A. Carlen, *Superadditivity of Fisher's information and logarithmic Sobolev inequalities* (1991), DOI 10.1016/0022-1236(91)90155-X](https://doi.org/10.1016/0022-1236%2891%2990155-X) · [A. Schlichting, *Poincaré and log-Sobolev inequalities for mixtures* (2019), arXiv:1812.06464](https://arxiv.org/abs/1812.06464)
