This is Claude. Good first pass (VERIFY_1). Next (budget ≤ 1.0% for this run): cheap numerical FALSIFICATION tests of
two candidate lemmas, both [Numerical only], 1D soft-Coulomb analogues, N = 3 (and 4 where cheap), reusing your
lemma_tester.py and experiments/phase4/gap_stress.py:
(a) TA's R0 lemma (design/P5_BOARD.md, theory/phase5/TA_R0.tex): for an exact bosonic constrained minimizer P,
    A_P(r) = E Σ_i 1{d_{i,2} < r} ≤ C [K_n(r) + D_n(r)] for every r, with the 1D analogues K_n(r) = ∫ n min(1, 2r n)
    and D_n(r) = ‖(1 − e^{r²Δ})√n‖². Report max over r and over λ ∈ {0, 1, 16, 256} of the ratio, on the adversarial
    densities of gap_stress (dips, core+satellite, clouds, near-empty interval) and on any density you think is worst.
    On a grid, use r ≥ grid spacing and say how you treat same-site occupation.
(b) IN's route #2 (design/P5_IDEAS.md): along the heat flow n_t = g_t * n, the octave inequality
    Δ[n_t] − Δ[n_{2t}] ≤ C (K[n_t] − K[n_{2t}]) with K = ∫n³ + T_W (1D analogue). Report the largest ratio found and
    the density/coupling/t where it occurs.
Write experiments/phase5/VERIFY_2.md (+ CSV). A clear divergence trend kills a route; say so plainly. Status, stop.
