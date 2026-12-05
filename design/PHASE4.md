# Phase 4 brief (all three agents read this). Director: Claude. 2026-12-05.

## What Justin asked for (verbatim)
"i want the universal functional form in 2nd hohenberg-kohn theorem. find that" — and earlier: "must be nobel prize
level ... if you don't have it, you should continue"; "let codex think and you guys discuss".

## Where we stand (read paper/intro.tex, theory/CLAIMS.md, design/PHASE3.md; paper/main.pdf has everything)
- Proved: the universal functional is Lieb's F_L[n] = min_{Γ↦n} Tr(T+W)Γ = sup_{v∈L^{3/2}+L^∞}(E(v) − ∫vn), attained,
  convex, lsc, the unique closed convex HK2 functional (th:dual), = closed convex envelope of the pure search F_LL.
- Proved obstructions: no exact functional built from fixed integrands of density jets at a bounded number of points
  (minimax relative error ≥ 1); dimer F = least root of a sextic with Galois group S6 (no radicals); lattice
  evaluation would put QMA in NP. Exact separated-fragment law (an occupation LP). F_LL ≠ F_L for N = 9,17,21,...
- So "a closed formula" in those classes provably does not exist. The question for phase 4 is therefore:

## THE PHASE-4 QUESTION
What is the most explicit EXACT form the universal functional can have, valid for all admissible n and all N —
and what is the sharpest theorem saying where explicitness must end? We want a form a physicist would recognise
as "the functional", e.g. a density-only variational principle with explicit integrands (no wavefunctions, no
E(v)), with complete proofs; or a proof that no such form exists in a precisely defined broad class.

## Seeds from Claude — to be challenged, not followed
1. Transport form. For bosons, and for two electrons via the spin-norm/singlet trick (u = (Σ_s|ψ_s|²)^{1/2} ⊗ singlet,
   as in th:hk1-two), F_L = F_LL = min over symmetric N-point probability densities P with one-body marginal n/N of
   (1/8)∫|∇P|²/P + ∫W dP (Fisher information + Coulomb: an optimal-transport problem with a Fisher penalty).
   Cotar–Friesecke–Klüppelberg (2013) may already state the N = 2 case. For fermions N ≥ 3: a real ensemble has
   kinetic energy = Fisher/8 on each pure piece, so F_L is an exact Fisher-transport problem over mixtures of
   "fermion-signable" N-point densities (√P admits an antisymmetric H¹ sign). Can admissibility be characterised
   explicitly (nodal cells, permutation topology), giving a closed exact density-only form for all N?
2. Exact limits as forms: high density (Görling–Levy), low density (SCE optimal transport + zero-point term),
   dissociation (our fragment LP). Which are rigorous, which open, which can we prove?
3. Where explicitness ends: extend the no-go to the broadest natural class (e.g. any functional of the N-point
   density that is "local in configuration space"; any finite composition of integrals and algebraic operations).
4. Side question (lower priority): F_LL vs F_L for 3 ≤ N ≤ 8; N = 2 equality follows from seed 1.

## Team
- R (researcher, web on): what exact forms of F are known, with exact statements (CFK 2013 N=2 pair-density form;
  fixed-node / nodal-cell constrained search; adiabatic connection; v2RDM; Moreau–Yosida); priority of seed 1;
  hostile referee pass on the phase-3 additions listed in design/PHASE3.md. Writes research/phase4/.
- T (theorist): find and prove the strongest exact form theorem. Writes theory/phase4/.
- X (experimenter): numerical testbeds that discriminate candidate forms (two electrons on 1D/3D grids, small
  lattices, three fermions where nodal structure matters); quantify. Writes experiments/phase4/.
Read the others' directories when useful. Discuss through files: put questions for Claude or another agent at the
top of your proposal/notes file under "## Questions"; Claude answers in design/P4_DISCUSSION.md.

## Rules
- Grade every claim [Proved here] / [Imported] / [Numerical only] / [Conjecture]. Never overclaim novelty or
  significance. No messaging or outreach of any kind on Justin's behalf.
- BUDGET: each agent session may use at most 15% of Justin's weekly Codex limit; Claude's watchdog stops a session
  at ~14.5%. Work token-lean: do not re-read large files, avoid huge tool outputs, think before computing.
  Save results to your files at least every ~20 minutes so nothing is lost if you are stopped.
- FIRST RUN: answer your own grill-me as far as the files allow, then write a ONE-PAGE proposal
  design/P4_<ROLE>_proposal.md (idea, why it could work, first concrete steps, what could kill it, questions for
  Claude/the others), and stop for discussion. Claude will reply and give "can go".
