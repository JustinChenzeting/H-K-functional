# VE R2 — falsification of two proposed inequalities

**[Numerical only] TA R0 survived this search.** The largest second-neighbor count divided by its allowance was **0.885255**. **IN #2 fails the numerical divergence test on a fixed spin-½ grid.** Its heat-octave ratio reached **63.0200** and doubled on successive fourfold decreases in time. Refining the same smooth physical density removed the growth. The continuum route remains open.

## (a) Tagged second neighbors

[Numerical only] Each entry is the supremum over all radii at or above one mesh spacing and the maximum over the tested parameters, grids, and couplings 0, 1, 16, 256. Every family maximum below occurred at 256. Across both particle counts, the respective maxima at those four couplings were 0.822825, 0.811350, 0.870061, and 0.885255.

| Density family | Largest ratio, N=3 | Largest ratio, N=4 |
|---|---:|---:|
| Dips | 0.681427 | 0.732084 |
| Core + satellite | 0.682924 | 0.783083 |
| Clouds | 0.703541 | 0.821757 |
| Near-empty interval | 0.650964 | 0.676407 |
| Two narrow wells | 0.617832 | 0.626259 |
| Geometric tails, central mass two | 0.741548 | 0.859370 |
| Gaussian, central mass two | 0.798000 | **0.885255** |

[Numerical only] At the Gaussian maximum, $N=4$, $\lambda=256$, $h=1$, there were nine sites and $r\downarrow1$ from above. The expected tagged count was 3.827055, the density allowance 3.856511 and the heat allowance 0.466600. At $h=0.5$ the maximum for the same Gaussian fell to 0.789752. Among the phase-4 profiles the largest value was 0.821757 for the $N=4$ cloud of width 1.0, at $r\downarrow1.6$ on nine sites. Its 13-site repeat gave 0.748073. The $N=3$ cloud of width 0.4 went from 0.703541 on 11 sites to 0.683652 on 19. No increasing refinement trend appeared in these checks.

[Numerical only] For site masses $p_j$, the calculation used $K=\sum_j p_j\min(1,2rp_j/h)$. With $f_j=\sqrt{p_j}$ extended by zero, $D=N-2\langle f,H_{r^2}f\rangle+\langle f,H_{2r^2}f\rangle$. Here $H_s=\exp(s\Delta_h)$ is the infinite-chain heat semigroup, with kernel $e^{-2s/h^2}I_{|j-k|}(2s/h^2)$. This includes the full heat tail in the norm. Raw distances retain multiplicity. Three particles on one site each contribute a tag at every positive radius. Two particles alone on a site still require another neighbor within the test radius. The CSV includes the strict value at $r=h$ and every right limit $r\downarrow jh$ through the grid diameter. The count is constant between jumps, while both allowances increase or stay constant, so these evaluations cover the full supremum. The numerical sensitivity estimate at the winning radius was $2.8\times10^{-5}$.

## (b) One heat octave

[Numerical only] The largest ratio was **63.020029**, with a floating-point energy bracket of **[63.019940, 63.020117]**, for four particles at zero coupling, $t=2^{-21}$, $h=1$, on 13 sites. Initial masses on the infinite lattice were $p_j=2(1/3)^{|j|}$. The gaps at $t$ and $2t$ were 2.3071461704 and 2.3062123742. The corresponding values of $K$ were 9.1538842237 and 9.1538694062. An independent one-body diagonalization reproduced the two free fermionic dual values within $1.6\times10^{-11}$. Enlarging the box to 15 sites gave 63.015312 at the same time.

[Numerical only] These are signed ratios $(\Delta_t-\Delta_{2t})/(K_t-K_{2t})$. The last two columns follow the **same continuum Gaussian** of standard deviation 0.7413011093, with exact Gaussian heat evolution and exact cell integration. The center of a unit-width cell initially contains two particles. The narrower cells resolve that density below the occupancy ceiling.

| $t$ | Geometric, $h=1$, 13 sites | Gaussian, $h=1$, 9 sites | Gaussian, $h=0.5$, 13 sites |
|---:|---:|---:|---:|
| $2^{-9}$ | 0.96815 | 0.95492 | 0.21570 |
| $2^{-13}$ | 3.91746 | 3.75084 | 0.21530 |
| $2^{-17}$ | 15.73688 | 14.95778 | 0.21527 |
| $2^{-19}$ | 31.49781 | 29.90213 | 0.21527 |
| $2^{-21}$ | **63.02003** | **59.79122** | **0.21527** |

[Numerical only] The coarse-grid growth follows $t^{-1/2}$ in the last octaves. At the largest ratio, both energy differences are resolved. For the coarse Gaussian the total tail assigned to the two endpoints was only $1.28\times10^{-9}$ of the mass at $2t$. The growth also appeared for interacting systems. The largest sampled ratios at couplings 1, 16, and 256 were 44.0959, 53.3944, and 39.8961 respectively, with different coverage across couplings. A spin-½ lattice site can accommodate only two fermions, and heat immediately releases the initially saturated site. The smooth-Gaussian refinement identifies this occupancy constraint as the limiting feature of the test. The trend rejects an all-time fixed-grid octave estimate; it supplies no continuum counterexample.

[Numerical only] On the original phase-4 families the largest octave ratio found was **0.247148**, on the width-1 cloud, $N=3$, $\lambda=0$, $t=1$, 11 original sites and four padding sites per side. With seven padding sites per side it was 0.237409; the fraction of the $2t$ heat mass outside the box fell from 0.005745 to 0.000329. This finite-box effect exceeds the energy-bracket uncertainty for that row. The standard seven-site sweep alone peaked at 0.196176 for $N=3$ and 0.207617 for $N=4$.

## Reproduction and CSV conventions

- [Numerical only] The Hamiltonian uses open Dirichlet hopping $-\Delta_h/2$ and pair potential $(1+d^2)^{-1/2}$. The bosonic configurations and Hamiltonian come from the phase-5 lemma tester. Each sector uses the phase-4 Legendre solver, a positive-witness lower bound, and a density-matched trial upper bound. The spin sectors have populations $(2,1)$ and $(2,2)$ on the open chain, with one ordered subset for each spin. These balanced sectors contain a component of every allowed total-spin multiplet. At zero coupling the independent check used the two lowest one-body levels with the appropriate occupancies.
- [Numerical only] The phase-4 densities use every published parameter for all four families for $N=3$ in both tests, and for $N=4$ in (a), multiplying the site masses by $N/3$. The contact sweep used $h=8/(M+1)$ with $M=11,9$ respectively. The standard heat sweep used $M=7$, two padding sites per side and $t=1/32,1/16,1/8,1/4$, with all four couplings for $N=3$. Four-particle heat sweeps cover selected parameters in every family. Targets exceeding two particles at a fermionic site were excluded. Additional large-time and finer-grid checks are individually identified in the CSV.
- [Numerical only] The added wells are centered at $\pm1.5$, each with Gaussian width 0.43, a $10^{-4}$ pedestal and the phase-4 cosine-squared envelope. Each well is normalized separately; the parameter is the left weight. For these and the standard families, (b) applies the infinite-grid heat kernel to the zero-extended site masses, restricts to the padded grid and normalizes back to $N$. For the geometric case, the input is proportional to $q^{h|j|}$ with $q=(N-2)/(N+2)$, normalized on the infinite grid. For the Gaussian, cell masses are normal-CDF differences at variance $\sigma^2+2t$, with $\sigma$ chosen so the central unit cell starts at mass two. Both ceiling tests assign the omitted half-tail to the endpoint on the same side, preserving the interior masses.
- [Numerical only] The CSV contains 1,568 contact rows and 629 heat octaves. For (a), `scale` is $r$, `side=right` denotes its right limit, and `uncertainty` is the estimated ratio sensitivity from the tilted spectral gap. For (b), `scale` is $t$, `K` is $K[n_t]$, and `K_2t` is $K[n_{2t}]$. Each uses $\sum p_j^3/h^2+\sum(\sqrt{p_{j+1}}-\sqrt{p_j})^2/(2h^2)$ with zero endpoint extensions. `ratio_lo,ratio_hi` propagate both sector brackets at both times. `tail_t,tail_2t` are mass fractions outside the finite box before normalization or endpoint assignment. `nodes` excludes padding. Across all rows the maximum recorded energy-bracket width was $8.8\times10^{-10}$ and the largest matched site-mass residual was $2.1\times10^{-14}$.

**Retro [Numerical only].** The grid-refined Gaussian is the decisive control for the heat result. The exact lattice jump radii and the explicit count of co-occupied tags are the corresponding controls for the contact result.
