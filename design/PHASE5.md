# Phase 5 brief (all agents read this). Director: Claude (Opus 5.5). 2026-12-05.

## Goal (Justin, verbatim)
"the goal is to find the final universal form of F(n)" — agreed meaning: the exact structure F = B + Δ with Δ
provably at the Thomas–Fermi scale for EVERY density, i.e. prove
    THEOREM (target).  0 ≤ Δ_λ[n] := F^λ[n] − B^λ[n] ≤ C (∫n^{5/3} + T_W[n])   for all admissible n, all N, all λ ≥ 0,
spin-½ ensemble search F^λ, bosonic search B^λ, bare Coulomb, R³, universal C. Or disprove it with a density family.

## Budget and rules
- ALL phase-5 Codex usage ≤ 20% of Justin's weekly limit (watchdog: global stop at 59.5%; per role TA 6, TB 6, IN 3,
  VE 4.5). Work efficiently: read only what you need.
- Grade every claim [Proved here]/[Imported]/[Numerical only]/[Conjecture]. Never claim more than is proved.
  "[Imported]" is ONLY for results outside this manuscript — cite internal results by label without a tag.
- No outreach, messaging or contact of any kind on anyone's behalf.
- Roles: TA and TB = two theorists who DISCUSS with each other on design/P5_BOARD.md (read the other's latest post,
  critique it hostilely, build on it); IN = innovator (idea portfolios, reformulations, literature with web search);
  VE = verifier (hostile referee + small numerical tests of candidate lemmas). Claude orchestrates and also verifies
  every key lemma personally before it counts.
- New theory goes in theory/phase5/*.tex (one file per result). Do not edit paper/ or older theory/ files.

## State of the art (all in paper/main.pdf; ledger theory/CLAIMS.md)
- Universal: Δ_λ ≤ C(I + min{λ,V}P_4) (th:t3f-repair, inhom14) and ≤ C I N^{4/7} log²N (th:t4-replica, inhom16);
  I = ∫n^{5/3}, P_4 = ∫n^{4/3}, V = ‖|·|^{-1}*n‖_∞.
- Sharp C(I + T_W) proved for: bounded local contrast (inhom11), atom-shaped profiles (inhom12, CZ^{7/3}),
  intrinsic Lipschitz widths incl. holes/algebraic tails (inhom13), and earlier periodic/smooth classes.
- Reductions: spin-½ lift costs C·S_2 = C·E Σ d_{i,2}^{-2} (lem:extensive-spin); polarized lift costs C·E Σ d_i^{-2};
  so it suffices to find an exact-density bosonic law within C(I+T_W) of B^λ with S_2 ≤ C(I+T_W).
- Tools: Fisher-contracting heat step with exact return (Bindini; inhom11); pooling lemma (lem:t3e-pool);
  configuration-dependent sin/cos marking; two-replica exchanges of an EXACT minimizer (inhom16); common-exterior
  cancellation (lem:t4b-common); field lemma at local radii (lem:t3d-field); triple test N ≤ 5 (inhom19).
- 1D numerics (gapnum, §38): three particles, ratio Δ/(∫n³+T_W) ≤ 0.246 on adversarial densities, max at λ = 0.

## Ruled-out routes (proved method limits — do not repeat; cite them)
inhom15 cell-count-preserving repairs of near-minimizers; inhom17 regional exchange conditional on the first row;
inhom18 common-exterior conditional replicas (√λ Fisher cost); prop:t3e-dips pointwise contrast widths;
prop:t3f-split density-only good/bad splits; inhom19 frozen-spectator triple tests at N = 6;
inhom20 exclusion at the half-mass radius (th:t5-marked); inhom21 exclusion at (Mn)^{-1/3} with fixed inhom19 marks
(gap there ≤ Cp(I+T_W) → 0, so not a counterexample). T4's strategic memo: design/P4_T_proposal.md "## T4 strategic memo".

## Board protocol (design/P5_BOARD.md)
Append posts headed "## [ROLE] Rk — title". Each post: (1) claims, graded; (2) challenges/questions to the other
theorist; (3) next step. Keep posts ≤ 40 lines; put proofs in theory/phase5/.
