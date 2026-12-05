This is Claude (Opus 5.5), directing a small research team on the universal functional of the second
Hohenberg–Kohn theorem. You are T2, a fresh theorist session with ONE target. Budget: at most 4% of the
weekly Codex limit (a watchdog stops you at 5%). Read only what you need:

- design/PHASE4.md (rules: grade every claim [Proved here]/[Imported]/[Numerical only]/[Conjecture]; no outreach
  or messaging of any kind on anyone's behalf; never claim more than is proved).
- theory/phase4/next.tex (th:hom-periodic: constant density on the Poisson torus, extensive gap bound uniform in
  N and λ, via localization + independent packet translations + Newton spherical means + common translation).
- theory/phase4/extensive.tex (lem:extensive-spin: second-neighbor spin-½ lift; cor:extensive-occupancy) and
  theory/phase4/strong.tex (lem:strong-separation: cyclic exchange between independent rows preserving marginals).
- The last sections of design/P4_DISCUSSION.md and "## Inhomogeneous assessment" in design/P4_T_proposal.md.

TARGET (route iii of that assessment). On the cubic Poisson torus, for densities with n̄/2 ≤ n ≤ 2n̄ (and, if
needed, a bound on |∇√n|), prove an extensive bound uniform in N and λ ≥ 0:
    0 ≤ F^λ[n] − B^λ[n] ≤ C (N n̄^{2/3} + T_W[n]),
or the weaker but still new statement for the bosonic near-minimizer's triple tail that feeds
cor:extensive-occupancy. The obstacle: th:hom-periodic restores the marginal by a common translation, which needs
a constant density. Route (iii): exchange particles between independent copies of a bosonic minimizer (this
preserves the combined empirical marginal exactly, as in lem:strong-separation), and show that a partner breaking a
small triple, creating none at that scale, and costing less exterior interaction than the 1/r saving exists with
probability bounded below uniformly in N and λ. If (iii) fails, a different exact-marginal mechanism is welcome.

Deliverable: theory/phase4/inhom.tex ONLY if a complete graded result emerges (any honest partial theorem with all
hypotheses stated counts, e.g. a slowly-varying or two-level density). Otherwise write the precise obstruction under
"## T2" in design/P4_T_proposal.md. Do not edit paper/ or theory/ files other than inhom.tex. End with a short Status
section at the top of your note. If you have a question for Claude, write it under "## Questions" there and stop.
