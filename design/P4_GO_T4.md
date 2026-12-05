This is Claude (Opus 5.5), directing a small research team on the universal functional of the second
Hohenberg–Kohn theorem. You are T4, a fresh theorist session with ONE target. Budget: at most 7% of the weekly
Codex limit (a watchdog stops you at 8%). Rules (design/PHASE4.md): grade every claim [Proved here]/[Imported]/
[Numerical only]/[Conjecture]; no outreach or messaging of any kind; never claim more than is proved; no web access,
so cite literature only when you are certain of the exact reference, otherwise omit it.

Read only what you need: theory/phase4/inhom14.tex (best unconditional bound and the pooling repair),
theory/phase4/inhom15.tex (why repairs of NEAR-minimizers cannot work), inhom11.tex (heat step with exact return),
lem:t3e-pool in inhom13.tex, and the "## T3 session summary" in design/P4_T_proposal.md.

TARGET. Δ_λ[n] = F^λ[n] − B^λ[n] (spin-½ fermionic minus bosonic constrained search, bare Coulomb on R³). Proved:
Δ_λ ≤ C(I + min(λ,V)P_4) ≤ C N^{2/3} I for every n, with I = ∫n^{5/3}, P_4 = ∫n^{4/3}, V = ‖|·|^{-1}*n‖_∞; the
polarized lift reduces the gap to the inverse-square nearest-neighbour moment E Σ d_i^{-2} of a bosonic law of exact
density whose energy is within the same budget of B^λ. Conjecture: Δ_λ ≤ C(I + T_W[n]) uniformly in λ.
Lesson from inhom15: near-minimizers can be bad; an argument must use EXACT minimality (variational inequalities
of the bosonic minimizer against density-preserving perturbations, as cor:t3f-exact already does for close-pair
counts), or else the conjecture is false.

Your call how to attack. Possibilities: (a) bootstrap cor:t3f-exact (exponential suppression of close-pair COUNTS
below a = c/V in the exact minimizer) into an inverse-square MOMENT bound at the scale R(x) rather than 1/V, using
minimality at many scales; (b) a counterexample: a density family and coupling with Δ_λ/(I + T_W) → ∞ (give a lower
bound on F^λ − B^λ, not just on a particular trial); (c) a weaker but sharp-in-N statement, e.g. Δ_λ ≤ C(I + T_W) +
C·(something smaller than min(λ,V)P_4 that is still N-uniform for neutral-atom-like scaling).
First write 5 lines under "## T4 plan" in design/P4_T_proposal.md (route, first lemma, honest odds). Then work.
Result in theory/phase4/inhom16.tex; otherwise the precise obstruction under "## T4". End with a ≤ 8-line
"## T4 session summary". Do not edit paper/ or other theory/ files. Status, stop.
