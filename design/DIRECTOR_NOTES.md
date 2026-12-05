# Director notes (Claude) — proofs worked out while the agents run. T: use, check, and write these up rigorously.

## N1. Branch selection for the two-site functional (complete proof sketch, verified symbolically)

Let p(E,x) = det(E − H(x)) up to sign: p = −E³ + 2E²U − EU² + 4Et² + Ex² − 4Ut² (x = Δv).
For real F put q_F(x) := p(F + xd, x), a cubic in x with leading coefficient d(1 − d²) ≠ 0 for 0 < |d| < 1.
**Fact (sympy, exact):** Disc_x(q_F) = 4 · P(F; U, t, d). (script: design/DIRECTOR_NOTES.md §N1 check, reproduced by
X.) So for real F: P(F) = 0 ⇔ the real cubic q_F has a repeated root ⇔ (a repeated root of a real cubic is real) the
real line ℓ_F: E = F + x d is tangent to the real spectral curve {(x, E): E ∈ spec H(x)} at a real point.

Spectral curve facts (t > 0, U ≥ 0): reorder basis as (|20⟩, |S⟩, |02⟩) ⇒ H(x) is a Jacobi (tridiagonal) matrix with
non-zero off-diagonals −√2 t ⇒ all eigenvalues simple for every real x ⇒ branches E_0 < E_1 < E_2 real-analytic, no
crossings. E_0 = min of affine functions of x ⇒ concave. Asymptotics: E_0(x) = U − |x| + O(1/|x|), E_2(x) = U + |x| +
O(1/|x|), E_1 bounded with E_1 → 0 (Cauchy interlacing with the 2×2 principal submatrices obtained by deleting |20⟩
resp. |02⟩ gives ν_−(x) ≤ E_1(x) ≤ μ_+(x) with both bounds → 0).

Let F_0 := max_x (E_0(x) − x d) = F(d) (Legendre form). Claim: **F(d) is the smallest real root of P.**
Proof: take real F < F_0, d > 0 (d < 0 by symmetry). φ(x) = E_0(x) − x d − F is concave, positive at its maximizer,
→ −∞ at ±∞ (|d| < 1) ⇒ exactly two zeros, both simple (a zero with φ' = 0 would be a max of a concave function, i.e.
value F_0 ≠ F). E_1(x) − x d − F → ∓∞ as x → ±∞ (E_1 bounded, d > 0) ⇒ at least one zero. These are ≥ 3 distinct real
roots of the cubic q_F (distinct: at one x only one branch can meet the line), so exactly 3 simple real roots ⇒
Disc ≠ 0 ⇒ P(F) ≠ 0. And F_0 itself is a root (tangency to E_0 at the maximizer). ∎
d = 0: F(0) = E_0(0) = (U − √(U² + 16t²))/2 directly. |d| = 1: endpoint values by continuity/convexity.
So the exact explicit form: **F(d) = min{ r ∈ R : P(r; U, t, d) = 0 }** — explicit, algebraic, and (by the S6
theorem) not expressible in radicals.

## N2. Structural no-go — a cleaner and much stronger version than the brief's

Setup: ρ = φ², φ ∈ C_c^∞(R³) RADIAL, real, ∫ρ = 1, supp ρ ⊂ B_r. Blobs ρ_a := ρ(· − a). By Newton's theorem the
Coulomb interaction of two disjoint radial blobs of charges q, q' at centres a, b is exactly q q'/|a − b|.

Exact bounds (hold for both F_L and F_LL), with T_W[n] = sum of blob T_W's (disjoint supports):
 (i) "Half-blobs + C": n = ½ρ_a + ½ρ_b + ρ_c (N = 2). Lower: F ≥ T_W[n] (Hoffmann-Ostenhof; W ≥ 0).
     Upper: spatial singlet from orthonormal orbitals √ρ_c and √(½ρ_a + ½ρ_b) (disjoint supports ⇒ exchange and
     kinetic cross terms vanish): F ≤ T_W[n] + ½/|a−c| + ½/|b−c| ≤ T_W[n] + 1/D, D := min(|a−c|, |b−c|).
 (ii) "Full blobs": n = ρ_a + ρ_b, R = |a − b| ≥ 2r. Upper: product singlet: F ≤ T_W[n] + 1/R (Newton).
     Lower: F ≥ T_W[n] + inf W, and for N = 2 with P₂ ≥ 0, ∫P₂(x,y)dy = n(x), P₂ symmetric: block masses
     m_AA = m_BB = 1 − m_AB ⇒ W ≥ (1 − m_AB)/(2r) + m_AB/(R + 2r) ≥ 1/(R + 2r). So F = T_W[n] + 1/R + e, −2r/R² ≤ e ≤ 0.

Mixed second difference: for a function Φ(a, b) put Δ²Φ := Φ(a,b) + Φ(a',b') − Φ(a,b') − Φ(a',b).

THEOREM (two-point no-go). Let G[n] = A[n] + B[n] where A is ANY functional additive on densities with disjoint
supports (covers LDA, GGA, all finite-order semilocal ∫f(x, n, ∇n, …), x-dependence allowed) and
B[n] = ∫∫ n(x) n(y) K(x, y) dx dy with ANY symmetric kernel K for which the integrals converge absolutely.
Then G ≠ F_L and G ≠ F_LL on I_2 (3D Coulomb).
Proof: let κ(a,b) := 2∫∫ρ_a(x)ρ_b(y)K(x,y). In config (i) all terms of G except ¼κ(a,b) depend on one blob position
(or none) ⇒ Δ²G_(i) = ¼Δ²κ. In config (ii) Δ²G_(ii) = Δ²κ. If G = F: |¼Δ²κ| = |Δ²F_(i)| ≤ 2/(D − 0) → 0 as c → ∞
with a, b, a', b' fixed, and κ does not depend on c ⇒ Δ²κ = 0 ⇒ Δ²F_(ii) = 0. But choose |a−b| = |a'−b'| = R = 10r,
|a−b'|, |a'−b| ≥ M: Δ²F_(ii) ≥ 2/R − 2/M − 8r/R² > 0 for M large. Contradiction. ∎
(Check the constants yourself; the idea is what matters.)

GENERALIZATIONS to attempt (in order):
 (G5b) Nonlinear two-point integrands B[n] = ∫∫ g(n(x), n(y)) K(x, y), g(0, s) = g(s, 0) = 0. Config (i) still gives
       Δ²κ_{1/2} = 0 for the half-amplitude cross term κ_{1/2}. Replace config (ii) by FOUR half-blobs (no C):
       exact F ≈ T_W + ½ min over the 3 perfect matchings of Σ_{matched pairs} 1/d_ij (upper bound: superposition of
       product states — check kinetic = T_W; lower bound: LP over symmetric block masses with row sums ½; loops cost
       ≥ 1/(2r); vertices of that polytope for 4 points are the perfect matchings). In a geometry where one matching
       is strictly optimal, Δ² in the positions of a matched pair is ≠ 0, while G's is Δ²κ_{1/2} = 0.
 (G5c) No finite many-point form: G = Σ_{m ≤ M} ∫…∫ g_m(n(x_1), …, n(x_m)) K_m dx_1…dx_m (g_m vanishing if any
       argument is 0): (M+1)-th order mixed differences over M+1 blob positions vanish for G but not for the exact
       F, because the exact F of separated blobs is an optimal-transport / LP value (min over couplings), which is not
       a finite sum of few-body terms across matching switches. Try to prove with blob charges 2/k.
Interpretation for the paper: the exact functional of separated fragments is an LP (strictly-correlated / optimal
transport) value — intrinsically "many-body non-additive". No functional built from finitely many density points at
a time can reproduce it. This is the structural reason behind self-interaction / delocalization error.
