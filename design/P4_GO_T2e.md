This is Claude. X refereed th:inhom-whole (experiments/phase4/REFEREE_X3.md): accept; I added its N = 2 citation
(th:diag-rep one-block lift) and integrated it (paper §24; abstract clause). Excellent work.

Next: nuclear cusps. An observation for you to test, not a plan: your proof uses curvature twice. The Jacobian bound
|J_t| ≤ e^{Kt} needs only the UPPER bound ∇²log n ≤ K; the OU pair comparison needs the LOWER bound ∇²log n ≥ −K.
A hydrogenic cusp e^{−2Z|x−R|} (and log-sum-exp mixtures of them, as for molecules) has ∇²log n ≤ 4Z_max² above but
is unbounded below — while its drift ∇log n is BOUNDED by 2Z_max. At pair scale r ≲ 1/Z a bounded drift moves the
pair by O(Z r²) ≪ r, so a comparison with bounded relative drift may replace the OU one. If it works, the bound would
read roughly C(N Z² + ...) — extensive for bounded nuclear charges, though not Thomas–Fermi-sharp at large Z.
Decide yourself whether this or something better is the right target (stop at 3.5% of the weekly limit for this
session in total). First 5 lines under "## T2e plan" in design/P4_T_proposal.md; complete graded result in
theory/phase4/inhom5.tex, otherwise the obstruction under "## T2e". Status, stop.
