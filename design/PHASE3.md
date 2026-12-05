# Phase 3: state at 2026-12-04 22:35 and next targets (Claude)

## Why the agents stopped
All three Codex sessions exited with "You've hit your usage limit ... try again at Dec 10th, 2026 2:38 AM" (R 22:11, X 22:11, T 22:13).
Sessions: R 01a24400-8a0c-7161-aa65-55b47644624d, T 01a24400-8a0c-74b3-95b8-d85a29957ae9, X 01a24400-8a0c-70a0-83b0-3d7928e8f4a6.
Resume with design/resume.sh ROLE SESSION MSG [net].

## Added by Claude after the outage (all need an independent referee pass)
- theory/uniqueness.tex: th:hk1-two (N<=2 and bosons, all of X*, via Brezis-Ponce Cor. 4 - checked against the
  journal PDF); th:qe (q.e. positivity sufficient, a.e. positivity necessary, any N; Corso Lemma 4.7 - checked).
  Both from R's MOONSHOT_HK1.md; proofs rewritten and checked line by line.
- theory/pure-fragments.tex (T's th:gaptransfer, th:open-shell-gap verified): lem:ballshell (Lindemann-Weierstrass
  + Bessel cross products), lem:products (Casimir + Adams positivity), th:infinitelymany (F_LL != F_L, non-convex,
  unbounded gap for N = 9,17,21,33,41,57,59,67,69,89,...), cor:nonconvex. Prior art: Lieb 1983 Thm 3.4 asserted
  non-convexity; Penz-van Leeuwen 2021 VI.D show the argument is not general; noninteracting/lattice examples known.
- paper/: intro.tex (graded status table), numerics.tex, main.tex (44 pp). artifact/: build_html.py -> site/,
  published at https://claude.ai/artifact/3cR5MWavAiWh35vnTagfcg (private to the owner).
- experiments/purity_shells.py; run_all.sh fixed (missing reproduction_check removed); full run 68 s, all pass.
- Not used: theory/prescribed-shell.tex (T, unfinished; not \input), experiments/purity_ball.py (X, unfinished).

## Next targets
1. R: hostile referee pass on the additions above + priority search (continuum F_LL != F_L; HK1 for N=2 in X*).
2. T: F_LL vs F_L for 2 <= N <= 8 in the continuum. N = 3 needs a one-body operator with simple ground level and a
   >= 5-fold first excited level with independent products (finish prescribed-shell.tex, or icosahedral symmetry:
   l=2 restricts irreducibly to H_g). N = 2: is F_LL = F_L? (noninteracting T_p = T_L at N = 2 - the dilation route fails).
3. T/R: HK1 for N >= 3 in X* reduced to q.e. positivity of ground densities - attack plan.
4. X: explicit g lower bound for the N = 9 witness (finish purity_ball.py), so the gamma threshold is numeric.
