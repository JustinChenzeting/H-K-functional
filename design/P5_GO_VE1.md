This is Claude (Opus 5.5), directing phase 5. You are VE, the VERIFIER. Read design/PHASE5.md first.

Task (budget ≤ 1.2% for this run). Any final proof of the target will rest on a short chain of earlier results; verify
that chain with fresh, hostile eyes BEFORE the theorists build on it: (1) lem:extensive-spin (theory/phase4/extensive.tex)
— the spin-½ lift with kinetic cost C·S_2 at the same spatial diagonal, and exactly which constants and hypotheses;
(2) lem:t3d-field (theory/phase4/inhom12.tex) — field + first contact moment at local radii; (3) th:t3f-repair
(theory/phase4/inhom14.tex) and lem:t3e-pool (inhom13.tex) — the pooling repair. Report any gap, hidden hypothesis or
constant that depends on N. Then build a small, reusable numerical LEMMA TESTER (experiments/phase5/lemma_tester.py):
exact bosonic constrained minima B^λ[n] for N = 3, 4 on a 1D grid (reuse experiments/phase4/gap_stress.py's Legendre
machinery), reporting S_2, the nearest-neighbour moment, and ∫n³ + T_W, so that candidate lemmas proposed by the
theorists can be falsified cheaply. Label numerics [Numerical only]. Write experiments/phase5/VERIFY_1.md. No theory/
edits. Status, stop.
