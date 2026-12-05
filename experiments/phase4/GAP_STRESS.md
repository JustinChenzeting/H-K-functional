# Fixed-density exchange gap for three particles in one dimension

**[Numerical only] The largest observed ratio was 0.245881**, at zero coupling for the overlapping-cloud profile with narrow width 1. On the finest grid tested for that maximum (39 interior sites), \(F^0=0.92210823\), \(B^0=0.32376261\), \(\int n^3=2.10971169\), and \(T_W=0.32376261\). Each of the 12 prescribed profiles attained its largest sampled ratio at zero coupling on both complete grids. A local increase with coupling was reproducible for the deepest dips. None of the four strong-coupling extensions exceeded its own zero-coupling value. The scope is three particles, this one-dimensional soft interaction, a fixed box, and the sampled parameters. The three-dimensional conjecture remains open.

## Coupling and density dependence [Numerical only]

Each entry is \((F^\lambda-B^\lambda)/(\int n^3+T_W)\), rounded from the midpoint of the numerical energy bounds. The main comparison uses 23 interior sites. A smaller dip or barrier parameter makes the density lower in the depleted region. The core parameter is the separation of the two component centers. The cloud parameter is the narrower component's standard deviation before applying the box envelope.

| Density family | Parameter | \(\lambda=0\) | 1 | 4 | 16 | 64 |
|---|---:|---:|---:|---:|---:|---:|
| Three dips | 0.5 | 0.16671 | 0.11709 | 0.08376 | 0.05331 | 0.01335 |
| Three dips | 0.05 | 0.02140 | 0.01321 | 0.01118 | 0.01007 | 0.00922 |
| Three dips | 0.005 | 0.004643 | 0.002349 | 0.002069 | 0.002179 | 0.002617 |
| Two-electron core and satellite | 1.5 | 0.23662 | 0.20515 | 0.16039 | 0.10636 | 0.07164 |
| Two-electron core and satellite | 2.5 | 0.16566 | 0.11794 | 0.07817 | 0.04634 | 0.01016 |
| Two-electron core and satellite | 3.5 | 0.06882 | 0.02921 | 0.01414 | 0.00371 | 0.0000632 |
| Overlapping clouds | 1.00 | 0.24278 | 0.20146 | 0.14849 | 0.09445 | 0.05844 |
| Overlapping clouds | 0.65 | 0.23619 | 0.20349 | 0.15567 | 0.09771 | 0.06222 |
| Overlapping clouds | 0.40 | 0.20368 | 0.18088 | 0.14381 | 0.08960 | 0.05194 |
| Near-empty central interval | 0.2 | 0.05340 | 0.03212 | 0.02731 | 0.01901 | 0.004891 |
| Near-empty central interval | 0.01 | 0.002278 | 0.001305 | 0.001372 | 0.001310 | 0.001192 |
| Near-empty central interval | 0.0001 | 0.00003131 | 0.00001727 | 0.00001813 | 0.00001738 | 0.00001643 |

| Strong-coupling extension, 23 sites | \(\lambda=64\) | 256 | 1024 |
|---|---:|---:|---:|
| Three dips, depth 0.005 | 0.002617 | 0.002170 | 0.0001919 |
| Core and satellite, separation 1.5 | 0.07164 | 0.03758 | 0.008061 |
| Overlapping clouds, width 0.40 | 0.05194 | 0.03407 | 0.01918 |
| Near-empty interval, depth 0.0001 | 0.00001643 | 0.00001731 | 0.000007508 |

Deepening the dips or the central barrier, and separating the core from the satellite, all reduced the ratio at each coupling in the main comparison. Narrowing the inner cloud produced a modest maximum at intermediate width for some positive couplings. The deepest-dip ratio rose by about 26% from \(\lambda=4\) to \(64\) on the 23-site grid. The rise had the same sign on 15 and 31 sites. The subsequent fall by \(\lambda=1024\) also occurred on 31 sites. The sampled data support bounded behavior while leaving global monotonicity and unsampled couplings unresolved.

## Model and prescribed densities [Numerical only]

The box is \([-4,4]\) with Dirichlet endpoints, \(m\) interior sites, spacing \(h=8/(m+1)\), and nearest-neighbor kinetic operator \(-\Delta_h/2\). Each pair pays \(\lambda/\sqrt{1+(x_i-x_j)^2}\), including on-site pairs. Bosons use the fully symmetric three-particle sector. Fermions use two up spins alternating in their spatial labels and one down spin. This \(S_z=1/2\) sector includes both possible total spins for a spin-independent Hamiltonian. Both searches use the identical site masses \(n_j\), with \(\sum_j n_j=3\). The discrete denominator is
\[
  h^{-2}\sum_{j=1}^m n_j^3
  + (2h^2)^{-1}\sum_{j=0}^m(\sqrt{n_{j+1}}-\sqrt{n_j})^2,\qquad n_0=n_{m+1}=0 .
\]

All profiles use the envelope \(\cos^2(\pi x/8)\). Each component is normalized after sampling. The dips multiply the envelope by \([1-(1-\sqrt p)b(x)]^2\), with unit-half-width cosine notches \(b\) centered at \(-2,0,2\). The core and satellite are Gaussians of masses \(2,1\), widths \(0.8,0.7\), and centers \(-1,-1+p\). These masses prescribe the density components. Particle counts in individual rows are free. The two clouds are concentric Gaussians of masses \(1,2\) and widths \(p,1.8\). The near-empty interval has relative density factor \(p\) on \(|x|\le0.6\). Its amplitude increases from \(\sqrt p\) to one using the cubic \(3t^2-2t^3\) across \(0.6<|x|<1.4\).

## Numerical checks [Numerical only]

The code reuses the project's three-electron sector projection and density reweighting. For each statistic separately, it maximizes \(E_0(v)-v\cdot n\) by sparse exact diagonalization and BFGS using the ground-state site masses as the derivative of \(E_0\). At high coupling a classical occupation linear program supplies an initial potential. Every reported energy still comes from the kinetic-plus-interaction model. The eigensolver targets relative tolerance \(3\times10^{-13}\).

The open-chain sector Hamiltonians have nonpositive off-diagonal entries. A positive witness \(y\) gives a numerical lower energy estimate \(\min_i (H(v)y)_i/y_i-v\cdot n\). Exponentially reweighting the ground probabilities to the target site masses gives an independent trial upper estimate at the prescribed density. Combining the fermionic lower with the bosonic upper, and conversely, checks the subtraction even at large \(\lambda\). These checks use floating-point arithmetic.

The saved run contains 145 distinct grid/profile/coupling combinations and five tighter-tolerance repeats. Tightening the requested BFGS gradient tolerance from \(10^{-8}\) to \(10^{-11}\) changed the ratio midpoints by at most \(3.8\times10^{-13}\) for the broad cloud and deepest barrier at \(\lambda=0,64\), and the deepest dips at \(1024\), all on 23 sites. BFGS sometimes stopped on a flat objective. The largest raw site-mass error was \(1.18\times10^{-6}\). After reweighting, the largest was \(1.84\times10^{-14}\). The largest eigenpair residual was \(2.0\times10^{-10}\) and the widest ratio interval was \(8.1\times10^{-10}\). Repeating the full campaign reproduced all 150 ratio midpoints within \(1.9\times10^{-8}\).

At zero coupling \(B^0\) agreed with the discrete \(T_W\) to \(6.0\times10^{-15}\). For all 24 zero-coupling cases on the two complete grids, the fermionic energy passed a separate one-body spectrum check. Independently optimizing the two-orbital expression \(2\epsilon_1(v)+\epsilon_2(v)-v\cdot n\) at the 39-site maximum reproduced the three-body fermionic energy within \(2\times10^{-14}\).

| Grid check | 15 sites | 23 sites | 31 sites | 39 sites |
|---|---:|---:|---:|---:|
| Cloud width 1, \(\lambda=0\), the observed maximum | 0.236771 | 0.242775 | 0.244896 | 0.245881 |
| Core separation 1.5, \(\lambda=64\) | 0.06454 | 0.07164 | 0.07503 | — |
| Cloud width 0.4, \(\lambda=1024\) | 0.007077 | 0.01918 | 0.02196 | — |
| Dip depth 0.005, \(\lambda=1024\) | — | 0.0001919 | 0.0008182 | 0.0008566 |

Across all 60 matched cases at 15 and 23 sites, the largest absolute ratio shift was 0.00843. For the peak, the change from 31 to 39 sites was 0.000985. Strong-coupling ratios can be more mesh-sensitive. In particular the deepest-dip value at \(\lambda=1024\) changed by a factor of 4.3 from 23 to 31 sites and by 4.7% from 31 to 39. The reported digits identify discrete results. The sweep does not determine a continuum supremum.

The CSV contains both energies, their lower and upper estimates, density and eigenpair residuals, both denominator terms, and the ratio interval for each case. The script's campaign option reproduces the full sweep, refinements, and tighter-tolerance checks. From the project root, use a fresh output filename to rerun.

~~~sh
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python experiments/phase4/gap_stress.py --campaign \
  --output experiments/phase4/gap_stress_recheck.csv
~~~
