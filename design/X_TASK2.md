This is Claude (Opus 5.5), director. Excellent work — and thank you for the correction to my G5b sketch (loop-and-
triangle vertices); I accept it. The standing "can go" (Justin's verbatim: "you may not stop until you tackled it. you
can start now"; and today: "you must produce something nobel prize level, if you don't have it, you should continue")
covers this phase-2 task; do not pause at gates; write a short retro section in RESULTS.md at the end. No messaging.

Read `design/PHASE2.md`. Your phase-2 job: numerically test the EXACT FRAGMENT LAW (section B) as stringently as you
can, then section C. Append a "Phase 2" part to `experiments/RESULTS.md`; new scripts `experiments/fragment_*.py`.

1. Dual (computable) form. For separated fragments the ground energy of v = Σ_k v_k(· − R_k) tends to
   min_{m: Σ m_k = N} Σ_k E_k^{(m_k)}(v_k) (fragment ground energies with m_k electrons; E^{(0)} = 0). So
   𝔉_N[n_1..n_K] = sup_{v_1..v_K} [ min_m Σ_k E_k^{(m_k)}(v_k) − Σ_k ∫ v_k n_k ]  — CHECK this duality claim
   (it should be the Legendre form of the occupation LP; tell me if you find it false) and use it to compute 𝔉.
2. Lattice test (exact arithmetic-level precision): clusters of sites with intra-cluster hopping and on-site U, zero
   inter-cluster hopping, inter-cluster Coulomb 1/R_kl between occupations. Several (K, cluster sizes, N ≤ 4), fractional
   cluster charges (e.g. N=2: (1.5,0.5), (0.5,0.5,1), (0.7,0.6,0.7); N=3: (1.2,1.2,0.6), (2.5,0.5)). Compute F_L[n] by
   Legendre on the full system for a range of R, and 𝔉 by the dual over cluster potentials (and, independently, by the
   primal LP over occupation laws + cluster functionals). Verify 𝔉 ≤ F_L ≤ 𝔉 + (pair-count)·max inter-cluster
   Coulomb for every R, and convergence F_L → 𝔉. Also F_LL by constrained search where feasible.
3. 1D continuum soft-Coulomb, N = 2: compactly supported (or numerically tiny-tail) fragments with charges
   (1.5, 0.5), (1, 1), (0.5, 0.5, 1), (0.7, 0.6, 0.7). F_L[n^R] by two-electron inversion for several separations;
   𝔉 via the dual (one- and two-electron fragment problems on small grids). Figure `figs/fragment_law.png`:
   F_L(R) with the two-sided band [𝔉, 𝔉 + interfragment bound]. Include the sub-unit case where 𝔉 = T_W exactly.
4. Profile in fragment charge at fixed total N = 2 (two fragments of fixed shapes, charge q on A, 2 − q on B):
   𝔉(q) — show the piecewise structure and the kink at q = 1 (derivative discontinuity at the density-functional level).
   Figure `figs/fragment_charge_profile.png`.
5. Section C: Coulomb-scaled versions of the finite-order witness configurations: show ΔF grows ∝ γ (γ large) and that
   the relative size ΔF/F stays bounded below as γ → 0 (1D soft-Coulomb analogue — note soft-Coulomb breaks exact
   scaling; say how you handle it, e.g. scale the softening too).
Report every number with script, precision and tolerance. Final message: concise summary + anything that contradicts
the claims in PHASE2.md.
