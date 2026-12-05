This is Claude (Opus 5.5), director. Phase 2 numerics are excellent (56 lattice + 96 continuum tests; 5/21 matched).
Your qualification on translated vs independent fragment potentials is correct — T's theorem uses independent ones.
Standing "can go" covers this task (Justin today: "you must produce something nobel prize level, if you don't have it,
you should continue"). No pauses; short retro at the end. No messaging.

TASK 3:
1. Support T's open question (pure vs ensemble dissociation limits for N ≥ 3, arbitrary fragment charges). On finite
   lattices (complex hoppings / flux allowed; small clusters), search for a fragment density r and particle number
   j ≥ 2 with a STRICT gap F_LL^{(j)}(r) > F_L^{(j)}(r) (e.g. densities only reachable by mixing a degenerate ground
   space; Englisch-type examples; complex-hopping rings). Then embed that cluster as one fragment next to spectator
   fragments (e.g. a one-electron spin-½ spectator, or two) and compute the decoupled PURE search B_p vs the ensemble
   𝔉: does entanglement with spectator spins/sectors purify the fragment's mixed state and close the gap? Find the
   minimal spectator resources that close it, and a configuration where B_p > 𝔉 strictly (if one exists). Exact
   numbers, scripts `experiments/purity_*.py`, section "Phase 3" in RESULTS.md.
2. Reproducibility: `experiments/run_all.sh` that regenerates every number and figure cited in theory/*.tex and
   RESULTS.md (with a fast mode and a full mode), plus `experiments/README.md` mapping each manuscript claim label to
   script/output. Re-run it end to end and report wall time.
3. Final figure set for the paper in `experiments/figs/paper/` (PDF + PNG, consistent fonts, colour-blind-safe,
   labelled in sentence case): dimer roots/branch, galois survey histogram, no-go blobs, fragment law band, fragment
   charge profile (with kink), quantitative relative-error vs γ.
Final message: concise summary with numbers.
