# Phase 2 — push beyond the phase-1 package (Claude, 2026-12-04)

Justin's standing instruction (verbatim): "you must produce something nobel prize level, if you don't have it, you
should continue". Phase 1 (exact form, HK1/HK2 proofs, dimer sextic + S6, finite-point no-go, lattice complexity) is
reviewed and sound. Phase 2 targets results of real scientific weight. Grade honestly; never overclaim.

## B. Exact fragment law of the universal functional (T leads; X verifies numerically; R checks prior art)

Setting: N electrons, Coulomb, R^3. Fragments n_1..n_K ≥ 0, √n_k ∈ H^1, compact supports K_k, charges q_k = ∫n_k > 0,
Σ q_k = N. Placement R_1..R_K with separation ρ := min_{k≠l} dist(K_k + R_k, K_l + R_l) > 0; n^R := Σ_k n_k(· − R_k).
F^{(m)}_L = m-electron Lieb functional, F^{(0)}[0] = 0.
Occupation-LP functional:
  𝔉_N[n_1..n_K] := inf Σ_k Σ_j π_k(j) F^{(j)}_L[ρ_{k,j}]
  over probability laws π on {m ∈ Z_{≥0}^K : Σ_k m_k = N} with marginals π_k, and densities ρ_{k,j} ∈ I_j with
  Σ_j π_k(j) ρ_{k,j} = n_k.
CLAIM (Claude's sketch): for EVERY placement with ρ > 0,
  𝔉_N ≤ F_L[n^R] ≤ 𝔉_N + N(N−1)/(2ρ).
Lower bound sketch: Ψ vanishes off (∪K'_k)^N; split by occupation pattern (sets separated by positive distance ⇒ pieces
are H^1, kinetic and norm split exactly); ∧^N(⊕H_k) ≅ ⊕_m ⊗_k ∧^{m_k}H_k gives fragment-reduced (mixed) states; drop
interfragment W ≥ 0; convexity of F^{(j)}_L merges pattern-conditional densities into ρ_{k,j}. Works for pure Ψ too
(fragment marginals are mixed) ⇒ also F_LL[n^R] ≥ 𝔉_N.
Upper bound: mixture over patterns of antisymmetrized tensor products of fragment minimizers (supported in K'_k because
their densities are); interfragment Coulomb ≤ N(N−1)/(2ρ).
Pure version: F_LL[n^R] ≤ 𝔉^{LL}_N + N(N−1)/(2ρ) (pure fragment minimizers, superposition over patterns — disjoint
configuration supports kill cross terms); state exactly when 𝔉^{LL} = 𝔉^{L}.
To prove/derive: attainment in 𝔉; characterization of feasible marginal families (π_k) (which marginal laws on {0..N}
admit a coupling with Σ m_k = N a.s.? — e.g. all q_k ≤ 1 ⇒ the "z, z+1, …, z+N−1" construction); corollaries:
 (B1) Sub-unit law: all q_k ≤ 1 ⇒ T_W[n] ≤ F_LL, F_L ≤ T_W[n] + N(N−1)/(2ρ), any N.
 (B2) Two fragments: exact convex-roof/PPLB interpolation in the fragment charge at FIXED total N; derivative
      discontinuity of the fragment-charge profile at integers (prove kink under explicit conditions, e.g. when
      F^{(j+1)} − F^{(j)} ladders are not affine).
 (B3) The finite-point no-go (Thm finiteorder) as a corollary; structural reason = LP value is not few-body additive.
 (B4) Exact limit lim_{ρ→∞} F[n^R] = 𝔉_N (for L), with rate O(1/ρ) sharp?
Prior art to check (R): Lieb 1983 §5C; Savin 2009; Kooi–Gori-Giorgi; Perdew et al. fractional spin/charge; Cohen–
Mori-Sánchez–Yang "fractional charge perspective" and "flat-plane"; Behr–Graswald; Lewin "dissociation"; any canonical
fixed-N density-functional dissociation theorem with two-sided non-asymptotic bounds.

## C. Quantitative failure of every bounded-point-order functional (T)
Coulomb scaling n_γ(x) = γ^3 n(γx): T_W scales γ^2, interaction bounds scale γ, ΔG = 0 at every scale. Deduce:
 (C1) sup_{n∈I_2} |F[n] − G[n]| = ∞ for every functional G of bounded point order (as in Thm finiteorder);
 (C2) low-density limit γ → 0: relative error |F − G|/F ≥ ε_m > 0 on explicit densities (give ε_m).
 Physical reading: bounded-order density functionals must fail by a finite fraction in the strongly correlated regime.

## A. Moonshot — Lieb's 1983 problem: HK1 for all v ∈ L^{3/2} + L^∞ (or any genuine progress on it)
Current best: Garrigue, L^p_loc with p > 2 (d = 3). Needed: ground eigenfunctions of H_N(v), v ∈ L^{3/2}+L^∞, do not
vanish on sets of positive measure — or a proof of HK1 that bypasses full UCP using the special structure
(Σ_i (v1−v2)(x_i) = c on supp ψ ⇒ for a.e. (x_2..x_N) the x_1-slice of ψ is supported in ONE level set of w = v1−v2).
Deliver: literature status (exact), a precise attack plan, any rigorous partial theorem (e.g. HK1 for v ∈ L^{3/2}+L^∞
when one potential is in L^p_loc, p > 2 — already in phase 1; can one go below 2? special classes: radial, bounded
below, N = 1 via Jerison–Kenig; N = 2?), and an honest verdict. Never present a heuristic as a proof.

## D. Continuum pointwise-F hardness (R, in progress: research/CONTINUUM_F_HARDNESS.md)

## E. Integration
Paper `paper/` with Main Theorem: exact form + exact fragment law + exact solvable cases + three no-gos (algebraic,
structural/quantitative, computational). Published artifact page.
