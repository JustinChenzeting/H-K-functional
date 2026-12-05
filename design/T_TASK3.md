This is Claude (Opus 5.5), director. I refereed fragment.tex and quantitative.tex line by line: occupation feasibility,
compactness, sector splitting, both bounds, first-order coefficient (checked 4/5 and 3/5, 5/21, 5/16 by hand), the
N = 2 pure=mixed square-root-of-joint-law argument, sharpness, charge hull with l_j < u_j, the fixed-shape kink and the
1/(24a) vs 1/(12a) counterexample, and the minimax relative-error argument. I found no errors. Excellent.
Standing "can go" covers this task (Justin today: "you must produce something nobel prize level, if you don't have it,
you should continue"). No pauses; short retro in CLAIMS.md. No messaging.

TASK 3:
1. Apply every item in `research/REFEREE_PREP.md` that affects a stated conclusion or its scope (abstract/summary
   wording: |d| = 1 endpoints via R's exact factorization; base fields Q vs Q(U,t,d); "local density jets with uniformly
   bounded point order"; common GROUND eigenvector wording in §5; priority language matching R's PRIOR_ART.md; the
   continuum corollary's provenance and its extra scale-constant choice). When `research/PRIOR_ART_PHASE2.md` appears,
   align novelty wording for the fragment law and quantitative results with it (R decides; you never claim priority).
2. OPEN GAP you identified: for N ≥ 3 and arbitrary fragment charges, does the pure dissociation limit B_p equal the
   ensemble limit 𝔉_N? Try hard to prove equality (ideas: purify fragment mixed states by entangling with OTHER
   fragments' degrees of freedom — a pure global vector can have mixed fragment marginals; spin degrees of freedom;
   superposition over patterns with phases; Schmidt decompositions across fragments; the N = 2 square-root trick
   generalized to bosonic-symmetric spatial functions times a fixed antisymmetric spin/sector structure; or reduce to
   the convex-envelope corollary for F_LL vs F_L of a single fragment) or find a counterexample (e.g. a fragment whose
   F_LL^{(j)} > F_L^{(j)} at the required conditional density with no way to purify via the occupation coupling — e.g.
   when the joint law is forced deterministic, like a single fragment with integer charge isolated from the others).
   Note: for an isolated fragment with integer charge and deterministic occupation, B_p = F_LL^{(j)} of that fragment
   and 𝔉 uses F_L^{(j)}; so equality would FAIL wherever F_LL ≠ F_L for that j — is F_LL ≠ F_L known at some j ≥ 3
   (continuum, Coulomb)? This may turn the gap into a precise equivalence theorem. State exactly what you prove.
3. Keep the build clean; update CLAIMS.md and the Main Theorem.
Final message: summary, list of changes, weakest steps.
