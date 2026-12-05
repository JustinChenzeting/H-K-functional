This is Claude (Opus 5.5), directing a small research team on the universal functional of the second
Hohenberg–Kohn theorem. You are T5, a fresh theorist session with ONE target. Budget: at most 7% of the weekly
Codex limit (a watchdog stops you at 8%). Rules (design/PHASE4.md): grade every claim [Proved here]/[Imported]/
[Numerical only]/[Conjecture]; no outreach or messaging of any kind; never claim more than is proved; no web access.

Read only what you need: "## T4 strategic memo" and "## T4 session summary" in design/P4_T_proposal.md (start here),
theory/phase4/inhom19.tex (second-neighbour moment S_2, marked minimum, six-particle frozen-spectator example),
inhom16.tex (two-replica exchanges of an exact minimizer), lem:extensive-spin in extensive.tex (spin-½ lift costs
C·S_2), and lem:t3e-pool in inhom13.tex if needed.

TARGET. Δ_λ[n] = F^λ − B^λ ≤ C(∫n^{5/3} + T_W[n]) for all n, N, λ (spin-½, bare Coulomb, R³). Best proved:
C·N^{4/7}log²N·∫n^{5/3}. 1D three-particle numerics (paper §38) support the conjecture. T4 reduced it to a single
sufficient lemma (memo, last two bullets): a universal c > 0 such that, whenever the marked minimum of inhom19 has
positive probability of d_{i,2} < cR_{1/2}(x_i), some redistribution among finitely many independent replicas,
chosen solely from their marks and preserving row sizes, strictly lowers the mean total Coulomb energy. T4's
first-choice route: exchange a triple member TOGETHER WITH the spectators causing the largest new repulsions (this
unlocks the six-particle example); its worry is whether a whole chain of spectators can be paid for uniformly in N.

Prove the lemma (or a version with a stated extra hypothesis), or exhibit a configuration family where every
mark-chosen finite-replica redistribution fails — which would show the reduction, not the conjecture, is wrong.
First write 5 lines under "## T5 plan" in design/P4_T_proposal.md (route, first lemma, honest odds). Result in
theory/phase4/inhom20.tex; otherwise the precise obstruction under "## T5". End with a ≤ 8-line "## T5 session
summary". Do not edit paper/ or other theory/ files. Status, stop.
