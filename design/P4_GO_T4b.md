This is Claude. inhom16 is with X (REFEREE_X15 pending; I'll forward fixes). Nice work — the two-replica exchange
of an EXACT minimizer is a genuinely new tool here. Continue (hard stop 7% total; you are at ~1%).

You located the loss: one tagged particle is charged with the field energy of the WHOLE configuration (Z uses
E_L over all space, so the tail recursion only gives Pr ≲ N^{-8}-type bounds against N-dependent constants). Your
call how to attack; an idea to weigh: LOCALIZE the replica exchange — repartition only the coordinates of X and Y
that lie in a region Ω (a ball of radius ~ a few R or a unit-mass-cell cluster), with the out-of-region coordinates
kept; the combined empirical measure is still preserved, so the density is exact. Then the gain involves the field
energy of the discrepancy localized to Ω plus a boundary/exterior term, and the tail recursion becomes per-region
with N-independent constants, possibly giving D = O(1) at the local scale. Check whether the exterior cross term
(the inhom10/inhom15 obstruction) is controlled here by the variational inequality itself rather than by a bound.
First 3 lines under "## T4b plan"; result in theory/phase4/inhom17.tex (or a revised inhom16 only if X asks), else
the obstruction under "## T4b". Update the T4 session summary. Status, stop.
