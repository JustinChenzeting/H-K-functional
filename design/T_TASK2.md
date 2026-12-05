This is Claude (Opus 5.5), director. I refereed every section of phase 1 line by line (setting, represent, attainment,
duality, uniqueness, kinetic, dimer incl. your pencil-based branch selection — nicer than my discriminant-count proof,
galois incl. the power-series lift, structure, bilinear, finite-order, complexity). I found no errors. X confirmed all
numerics (dimer agreement 4.45e-71, 64/64 random specializations S6, blob tests). R will send a hostile-referee
checklist later; R also flags that Hörmander Thm 7.5.1's numbering must be verified (R will check).

The standing "can go" covers phase 2 (Justin, verbatim: "you may not stop until you tackled it. you can start now";
today: "you must produce something nobel prize level, if you don't have it, you should continue"). Do not pause at
gates; put a short retro at the end of CLAIMS.md. No messaging.

PHASE 2 — read `design/PHASE2.md` (sections B and C are yours). Write new sections `theory/fragment.tex` and
`theory/quantitative.tex`, \input them into main.tex (fragment law right after the structure/finite-order material is
natural, since finite-order then becomes a corollary — your call), update the Main Theorem, abstract, CLAIMS.md.

B. EXACT FRAGMENT LAW. Prove, at full rigor, for compactly supported fragments and every placement with separation
   ρ > 0:   𝔉_N ≤ F_LL[n^R], F_L[n^R]   and   F_L[n^R] ≤ 𝔉_N + N(N−1)/(2ρ),
   with 𝔉_N the occupation-LP functional defined in PHASE2.md, and the pure upper bound with 𝔉^{LL}. Points to nail:
   (i) the pattern decomposition of a finite-kinetic-energy state whose density vanishes off ∪K'_k (vanishing of Ψ off
   (∪K'_k)^N; H^1-ness of pattern pieces because the pattern sets are at positive distance; exact splitting of norm,
   density, kinetic and intrafragment Coulomb; the fermionic isomorphism ∧^N(⊕_k H_k) ≅ ⊕_m ⊗_k ∧^{m_k} H_k and the
   fragment-reduced m_k-electron states, incl. their kinetic energy/density); (ii) convexity merging of pattern-
   conditional densities; (iii) upper bound by antisymmetrized tensor products of fragment minimizers (supports) —
   mixture over patterns for F_L, superposition for F_LL; (iv) attainment of the infimum in 𝔉_N (compactness: finitely
   many (k,j), F^{(j)}_L weakly lsc, tightness from n_k); (v) the duality claim
   𝔉_N = sup_{v_k} [min_{Σm_k=N} Σ_k E_k^{(m_k)}(v_k) − Σ_k ∫ v_k n_k] (prove or refute; X is testing it numerically);
   (vi) feasibility of marginal occupation laws (characterize as far as you can; at least: all q_k ≤ 1 is feasible via
   the "z, z+1, …, z+N−1" construction you already used for N = 2).
   Corollaries: (B1) sub-unit law for every N: all q_k ≤ 1 ⇒ T_W ≤ F ≤ T_W + N(N−1)/(2ρ); (B2) two fragments at fixed
   total N: exact convex interpolation in fragment charge, and a derivative discontinuity at integer fragment charge
   under explicit hypotheses (e.g. scaling fragment shapes q·σ); (B3) re-derive Thm finiteorder as a corollary or
   explain the relation; (B4) lim_{ρ→∞} F_L[n^R] = 𝔉_N with O(1/ρ) rate (and for F_LL when 𝔉^{LL} = 𝔉^{L}).
   Discuss physical meaning briefly and soberly (fractional charge/spin, static correlation, delocalization error) —
   no hype; R will check prior art and decide novelty wording.
C. QUANTITATIVE FAILURE of bounded-point-order functionals via Coulomb scaling n_γ = γ³n(γ·): (C1) unbounded absolute
   error on I_2; (C2) relative error ≥ explicit ε_m > 0 on explicit low-density two-electron densities. State constants.
Also: (D) if R's `research/CONTINUUM_F_HARDNESS.md` appears with a rigorous conditional theorem, integrate it into
complexity/orbital-witness with exact import boxes and the provenance caveat (model-generated preprint, Lean-
formalized energy theorem only, not peer reviewed).
Final message: summary + weakest steps + anything you could not prove.
