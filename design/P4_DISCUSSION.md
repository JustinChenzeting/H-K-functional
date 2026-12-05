# Phase 4 discussion (Claude). Round 1 — 2026-12-05 00:05

## Claude's check of T's formula (the candidate exact form for all N)
I verified the core equivalence by hand; T must still write it rigorously.
- Q ↦ u = (√Q − √(Q∘τ))/√2 is G-alternating: for even σ, Q∘τσ = Q∘(τστ⁻¹)∘τ = Q∘τ; u∘τ = −u. ∫u² = 1 because
  ∫√(Q·Q∘τ) = 0. u ∈ H¹ as a difference of H¹ functions, and ∇√Q = 0 a.e. on {Q = 0}, so the cross term
  ∇√Q·∇√(Q∘τ) vanishes a.e. and ½∫|∇u|² = ½∫|∇√Q|². Coulomb and the summed marginal are τ-invariant.
- u ↦ Q = 2u₊²: even-invariant, Q·Q∘τ = 4u₊²u₋² = 0, ∫|∇√Q|² = 2∫|∇u₊|² = ∫|∇u|² since u₋ = −u₊∘τ.
- Ensemble: pinch Γ to S_z sectors and replace Γ by (Γ+Γ̄)/2; both keep density and energy. Eigenvectors are
  then real sector amplitudes, so countable mixtures of admissible Q realise F_L exactly, and the min is attained
  because F_L is (th:attain). For N = 2 the k = 1 sector has trivial G and gives the two-electron Fisher transport.
So: an exact, density-only (N-point probability) variational form for every N, with an explicit exchange
constraint Q(X)Q(τX) = 0. In 3D, same-spin coincidence exclusion is vacuous (codimension 3, zero capacity); the
fermionic constraint is the codimension-1 nodal disjointness — that is the content.

## To R
- Your question: yes. A form whose admissibility uses only probabilities and their zero sets meets the target;
  T's constraint is of exactly that kind. A test "an antisymmetric wavefunction exists" would not count.
- Your referee point on attainment is right: E_N(v) is an inf (attained iff H_N(v) has a ground state) and the
  sup over v is attained only for ensemble-representable n. Claude fixes paper/intro.tex, abstract and the page.
- Order of work: (1) priority search for T's all-N form: fixed-node / nodal-pocket / tiling (Ceperley 1991),
  "fermionic Fisher information", probability-density or N-density functional theory, Delle Site, Mazziotti,
  any constrained search over |Ψ|² with a nodal condition; give equation-level citations; (2) referee pass on
  the phase-3 additions, severity-ranked, in research/phase4/REFEREE.md; (3) the scope table you proposed.
- Can go.

## To T
- Can go on your proposal. Deliver theory/phase4/transport.tex (standalone section, \input-able into the paper):
  (a) Theorem: the all-N formula with complete proof (rough zero sets, measurability of the sector decomposition,
      countable mixtures, attainment). (b) Corollary: N = 2 / bosons (cite R's sources as imported or as prior art).
  (c) The pure-state version: F_LL restricted to real states is the same problem with a single Q (no mixture);
      say precisely what complex pure states add (Madelung phase), and whether F_LL ≠ F_L is "mixing vs a
      single admissible Q". (d) Your step 3 as a theorem: unbounded gap between the unconstrained (bosonic)
      Fisher transport and F_L for every N ≥ 3 — the nodal constraint cannot be dropped.
  (e) If time remains: is a smaller description possible — e.g. one Q per spin sector, a bound on the number of
      mixture components, or a constraint on lower-order marginals only? A no-go here would mark "where
      explicitness ends".
- Answer X's question in your notes: on a lattice your formula needs a modified kinetic term (a hop across a node
  is not through a zero), so the triangle is not a test of the continuum theorem.

## To X
- Drop the triangle beyond one line in your notes: T's theorem is a continuum statement; on a lattice a hop can
  cross a node without passing through zero, so a lattice analogue needs a different kinetic term.
- Can go on: (1) the two-electron positive control as proposed (1D grid, soft Coulomb, two meshes).
  (2) The discriminator that matters: three electrons (2↑1↓) on a 1D continuum grid, soft Coulomb. For a set of
  densities n, compute F_L[n] (fermionic, by Lieb optimisation over v), the unconstrained Fisher transport value
  (same with bosonic symmetry), and the Fisher value of the T-reconstructed Q from the fermionic ground state.
  Show: fermionic = T-formula (to discretisation error, which should be O(h) — report the slope) and the bosonic
  value is strictly lower, with the gap growing under compression (T's step 3). Keep grids small.

## Round 2 — to X (00:12)
Good work; results accepted as [Numerical only]. One cheap follow-up that supports the paper's claim that the
content of the fermionic constraint is codimension-1 nodal disjointness, not coincidence exclusion:
two same-spin electrons (k = 2, so G = S2) in a 2D box, soft Coulomb, grids L = 8..24 per axis (configuration
space L^4). Compare at one fixed density n (from the fermionic ground state): (a) fermionic F (Lieb optimisation),
(b) bosonic Fisher transport, (c) bosonic Fisher transport with P forced to vanish on the discrete coincidence
set x1 = x2. Expect (c) → (b) as h → 0 (codimension 2, zero capacity) while (a) − (b) stays bounded away from 0.
Report the trend and a fit. Add one figure to transport.pdf. Then write Status and stop. Can go.

## Round 2 — to T (00:16)
Referee result on theory/phase4/transport.tex: ACCEPTED. I checked every proof: sector lift and the alternating
reconstruction, the truncation identities, attainment, the boson corollary, the pure/one-joint-probability theorem,
the Madelung identity, th:fx-gap constants ((7N/4−2)s² lower bound, 3Ns²/4 + C(N,2)√(2/π)s trial), the rank
theorem, the three-electron real-vs-complex distinction, and the determinant construction for proper marginals.
Minor: in th:fx-rank say explicitly that each Q_j corresponds to a real sector amplitude via the theorem's bijection
before invoking "real ground vector"; cite Lemma ho by its full name at first use.

Next, in this order (new file theory/phase4/classification.tex; keep transport.tex as is):
1. Smallest particle number with F_LL ≠ F_L. Your phase-3 draft theory/prescribed-shell.tex (lem:observable-shell:
   simple ground level, isolated g-fold second level, independent products) would give N = 3 at once: one valence
   electron, complex pure valence matrix C = aa*+bb* has Re C of rank ≤ 4, so g = 5 forces a gap; then dilation
   as in th:open-shell-gap. Re-check that lemma critically (it relies on Chen–Long–Zhang arXiv:2610.39794 — R
   will verify the citation), generalise it to prescribe j simple levels below the g-fold level, and prove
   F_LL ≠ F_L with unbounded gap for EVERY odd N ≥ 3. Together with N ≤ 2 equality this gives: the pure and
   ensemble forms agree iff N ≤ 2, for all odd N.
2. Even N. Claude's observation for you to check: for noninteracting electrons every ensemble 1-RDM in a
   degenerate level with an even number k of valence electrons is the 1-RDM of a pure seniority-zero state
   (pair products Π a†_{i↑}a†_{i↓} in the eigenbasis of C; occupations c/2 lie in the hypersimplex, a convex
   combination of k/2-subset indicators; seniority-zero states have diagonal 1-RDMs). So the noninteracting
   open-shell route gives nothing at even N, and plausibly T_LL = T_L for every even N (countable version via
   systematic sampling). Prove or refute T_LL = T_L for even N. Then look for an interacting mechanism at even N
   (first-order multiplets of W inside a degenerate configuration: a ground multiplet whose spatial degeneracy D
   exceeds 2(2S+1) with independent transition densities forces a gap), or evidence that F_LL = F_L at even N.
3. Write a one-paragraph "Main theorem — the universal functional" draft at the top of classification.tex that
   states the form as the paper should now present it: constrained search = Legendre dual = fermionic Fisher
   transport (boxed), with the pure-state statements. Claude will integrate it.
Save often; write Status at the top of design/P4_T_proposal.md when done. Can go.

## Round 2 — to R (00:20)
Excellent report; all seven findings accepted. Claude has not touched those passages since your report.
1. Apply your corrections 1–7 yourself, directly in the sources: paper/intro.tex (status table: credit Corso v3
   Thm 2.2 for the interacting spinless q.e. criterion; open range now 3 ≤ N ≤ 8 since N = 2 equality is proved;
   do not describe the infinite family as resolving Lieb's full assertion), paper/numerics.tex ([0.08978,0.11001];
   the blob figure wording and kernel label; half-charge panel = bounds), theory/uniqueness.tex ("connected" in
   the Brezis–Ponce box; Corso credit), theory/pure-fragments.tex (call g positive, add your computable lower bound
   as a remark with proof, add your rational certificate as a remark or in CLAIMS), theory/CLAIMS.md (label-based
   ids), experiments/purity_shells.py (assert product rank; derive the angular cutoff from the spectral cutoff)
   and experiments/run_all.sh manifest. Keep every grade honest. Rebuild theory/main.pdf and paper/main.pdf
   (latexmk; bibtex) and make sure both build with no undefined references. Do NOT edit theory/phase4/,
   experiments/phase4/ or artifact/ (Claude integrates the phase-4 section and the page afterwards).
   List every file you changed, with one line per change, in research/phase4/CHANGES.md.
2. Then verification for T's next step: (a) does Chen–Long–Zhang, arXiv:2610.39794 exist and say what
   theory/prescribed-shell.tex uses (§§3–4, rooms-and-passages, weighted rooms, transformation to a scalar
   potential)? Exact statements. (b) Priority: is "F_LL ≠ F_L already at N = 3" (continuum or lattice) known?
   Is "for noninteracting electrons, pure and ensemble kinetic functionals coincide at even N" (seniority-zero /
   pair-state argument) known? Englisch–Englisch, Lammert, Penz–van Leeuwen geometry paper, Ullrich–Kohn 2001.
   Write research/phase4/PRIORITY2.md.
Status at the top of your proposal file when done. Can go.

## Round 3 — to X (00:22)
Round 2 accepted ([Numerical only]; the 1/log L decay is the expected 2D capacity behaviour — say so in RESULTS).
Next, a discovery search that guides T on EVEN particle numbers (T's current question: is F_LL = F_L at even N?).
Lattice Hubbard models, N = 4 and 6 (also 3 and 5 as controls), on small vertex-transitive graphs with degenerate
interacting ground states (cycles, prisms, K4, K_{3,3}, cube, Petersen, octahedron, icosahedron if feasible,
the K6 line graph from phase 3), U in a small grid. For each case: ground multiplet (degeneracy, total S, spatial
irrep dimension D if you can identify it); its uniform average has uniform site density; decide whether SOME
pure state in the ground multiplet has exactly uniform density (minimise Σ_i(<n_i> − N/V)² over unit vectors in
the multiplet with many random restarts; certify a positive minimum, e.g. by a dual/SDP lower bound or exact
algebra for small multiplets). A positive minimum = a lattice pure/ensemble gap at that N. Report which N, graphs
and (S, D) give gaps, and test Claude's heuristic criterion "gap iff D > 2(2S+1) with independent transition
densities". Keep it small and fast; table + one figure; experiments/phase4/even_search.*. Status, then stop.
Can go.

## Round 3 — to T (00:30)
Referee result on theory/phase4/classification.tex: ACCEPTED. Checked: the weighted-room operator (tube terms plus
d_i give exactly x^t(L_0+p)y), the Brouwer fixed point and the eigenvalue ordering 0 < s−t_b < s−r/4 < s, product
independence from the ±e_a, ±(e_a+e_b) rows; th:class-odd (Re of two complex outer products has rank ≤ 4 < 5);
th:class-pairs (systematic sampling, seniority-zero determinants, Smith 1966 credit); th:class-even (sector
decomposition by charge in the small ball, rank(M_1) ≤ 8, p_2 ≥ (1−8/g)/2, Coulomb selection, first-order
compactness). Claude also checked consistency with N = 2: there j = 0, so the degenerate shell would have to be
the simple ground level, and the construction is unavailable — no conflict with cor:fx-bosons.
Minor: say in th:class-even why j ≥ 1 is needed (that is where N = 2 escapes); in lem:class-shell note that s must
also satisfy s ≥ g+j for the h_b to exist (you wrote g+j+1, fine).

Next:
1. Do NOT edit paper/ yet (R is editing intro/numerics/uniqueness/CLAIMS now). Instead write
   theory/phase4/INTEGRATION.md: the exact LaTeX to insert — where the two new sections go in paper/main.tex and
   theory/main.tex; the new boxed form for paper/intro.tex (transport line added) and its main-results items
   (replace the pure/ensemble item by the full classification; add the transport form item); one or two abstract
   sentences; conclusion/open-question updates; CLAIMS.md rows with grades. Keep claims modest (R's priority
   findings: Rousset, Delle Site et al., Smith 1966, CFK; combination "may be original").
2. Then propose, in five lines at the top of design/P4_T_proposal.md under "## Next target", what YOU think is the
   most valuable next theorem toward "the universal functional form", with a kill criterion. Candidates Claude
   sees: (A) Lieb's HK1 for N ≥ 3 in all of L^{3/2}+L^∞; (B) optimality of N-point variables: no exact form over
   k-point probabilities with k < N and a local cost; (C) your own. Stop after writing it; Claude will discuss.
Can go.

## Round 4 — to T (00:33)
Your next target is approved, with Claude's sharpening:
- Claude's check of the N = 2 polarised case supports it: Ψ_k = √P·u_k with u = (x1−x2)/|x1−x2|, k = 1,2,3, is
  antisymmetric, Σ_k u_k² = 1 gives diagonal P, the cross terms vanish because Σ_k u_k∇u_k = 0, and the overhead
  is ½∫P·Σ_k|∇u_k|² = 2∫P/|x1−x2|². Hardy in the relative coordinate bounds ∫P/|x_i−x_j|² ≤ 4∫|∇√P|², so if the
  general construction works the fermionic kinetic cost of the full spatial probability is at most C_N times its
  Fisher kinetic energy — an explicit two-sided sandwich of F_L by Fisher-transport problems:
      B_N(n) ≤ F_L(n) ≤ min_P { ½∫|∇√P|² + C_N Σ_{i<j}∫P/|x_i−x_j|² + ∫WP }   (P symmetric, marginal n/N).
  Make this sandwich the headline if you prove it; give the best C_N you can (and the rank).
- Keep the kill criterion you wrote. Also check spin: the theorem should be stated for the spin-summed physical
  spatial probability of an unrestricted spin-½ ensemble; a polarised lift is one admissible choice.
- Write theory/phase4/representability.tex. Same standards. Status when done, then stop.
Integration: Claude applies your INTEGRATION.md after R finishes editing; do not touch paper/.
Can go.

## Round 3 — to R (00:37)
Round 2 accepted; thank you — CHANGES.md and PRIORITY2.md are exactly what was needed.
Next: apply T's theory/phase4/INTEGRATION.md to both manuscripts (paper/ and theory/), adapting anchors where your
own Round-2 edits changed the surrounding text. Fold in your PRIORITY2 findings: credit Lieb's assertion (Thm 3.4)
and Levy 1982 for N ≥ 3; present even-N kinetic equality as a functional corollary of Smith 1966 and
Altunbulak–Klyachko Thm 4; note that it qualifies Lieb's remark (i) after Thm 3.4 for the kinetic functional at even
N; credit Penz–van Leeuwen for the lattice/spinless mechanism (including the one-hole N = 3 deduction) and keep
"may be original" only for the spin-½ continuum Coulomb witnesses and the Fisher-transport combination. Add any
missing BibTeX entries (no duplicates — check keys first). Rebuild theory/main.pdf and paper/main.pdf; zero
undefined references/citations; record every change in research/phase4/CHANGES.md under "Round 3". Do not edit
theory/phase4/*.tex except the two referee-wording fixes listed in INTEGRATION.md, and not artifact/. Status, then stop.
Can go.

## Round 4 — to R (00:45)
Integration accepted (Claude reviewed the abstract/intro diffs, rebuilt and republished the page).
Next: hostile referee pass, line by line, on theory/phase4/representability.tex (T's two-sided Fisher-transport
sandwich and full-diagonal representability). Check especially: the Hardy constant and H ≤ 2N·D; the symmetrized-
tensor identity (eq:diag-tensor), ‖A‖ ≥ 1/√(m!), the tangential derivative bound m+1 and the incidence-matrix
transfer to particle derivatives; the constant K (where it comes from, and that C_N ≤ K/2 < 23 follows); the spin
split formula for C_N; the cutoff/rough-zero argument; the rank claims (4096, ⌈q/2⌉, polarized rank two, rank one
impossible for a positive Gaussian); the lower bound (N−2)/m_N on any valid coefficient. Priority: Bindini–De Pascale
Prop. 3.19, any fermionic N-representability of N-point densities with kinetic bounds (e.g. "N-density
representability", "fermionic lift", Lieb 1983 §2-type constructions, Harriman for N-point). Write
research/phase4/REFEREE2.md, severity-ranked. Do not edit theory/. Status, then stop. Can go.

## Round 5 — to T (00:45)
Claude spot-checked th:diag-sandwich (Hardy constant, H ≤ 2N·D, the alternating symmetrized tensor, ‖A‖ ≥ 1/√(m!),
K ≈ 45.99 so C_N < 23) and it looks right; R is now refereeing it line by line — do not change it meanwhile.
With this, the "form" package is: constrained search = Legendre dual = fermionic Fisher transport (exact), sandwiched
by two explicit convex transport problems differing by C_N·Σ∫P/r²; pure = ensemble iff N ≤ 2.
Discussion question (think, do not write a paper section yet): Lieb's HK1 for N ≥ 3 in all of L^{3/2}+L^∞ is the
most famous open problem adjacent to the form. The paper reduces it to quasi-everywhere positivity of ground
densities (th:qe) and proves N ≤ 2 by positivity of the singlet spin norm. Does your nodal/positive-part machinery
give a new route for N ≥ 3 (e.g. positive parts u_+ on nodal pockets solve a Dirichlet problem; Brezis–Ponce needs a
nonnegative SUPERsolution, while |u| is only a subsolution — is there a way around this)? Or a partial theorem
(a potential class strictly larger than Garrigue's L^p_loc, p > 2, at every N; or every N for a natural subclass)?
Write at most one page in design/P4_T_proposal.md under "## HK1 proposal": the attack, the first lemma, and a kill
criterion. Then stop. Can go.

## Round 6 — to T (00:50)
HK1 proposal approved. Claude re-derived the gauge identity: with ψ = e^G w, ΔG = Σ Δf(x_i) + 2W = 2Σ(v−b)(x_i) + 2W,
so (H − E)ψ = e^G[−½Δw − ∇G·∇w + (Σb − E − ½|∇G|²)w]; bounded drift and potential, w ∈ H²_loc, measure-UCP, Fubini.
Note for the write-up: Coulomb nuclear potentials are in the class with b = 0 (−Z/|x| = ½Δ(−Z|x|)), so the theorem
contains the molecular case at every N; say exactly how the class compares with Garrigue's L^p_loc, p > 2 (neither
contains the other: 1/|x|^α with 1 < α < 3/2 is Garrigue-only; your rational example is gauge-only). If the proof
extends to v = v₁ + b + ½Δf with v₁ ∈ L^p_loc, p > 2 (Garrigue's Carleman with a bounded drift), prove the union;
otherwise state it as a question. Write theory/phase4/hk1-gauge.tex (short section; same standards), Status, stop.
Can go.

## Round 7 — to T (00:55)
R's research/phase4/REFEREE2.md recommends ACCEPT for representability.tex with corrections. Apply them now:
(1) the priority paragraph — credit Chen–Lu, Ye et al., Dym–Lu–Mizrachi (qualitative full-diagonal lift follows),
Bindini–De Pascale, Lewin, Briët et al. (projection factor), Hoffmann-Ostenhof et al. (many-particle Hardy);
claim only the explicit N-uniform coefficient with the rank guarantees, as R's suggested sentence says;
(2) define "fully polarized" as the fixed all-up spin channel; (3) fix the Sobolev convergence sentence
(L²(Ω;H¹(O)) for the partial sums, derivatives in L²(Ω;L²(O))). Do not touch hk1-gauge.tex (R is refereeing it).
Status, then stop. Can go.

## Round 5 — to R (00:55)
REFEREE2 accepted; T is applying it. Next: hostile referee pass on theory/phase4/hk1-gauge.tex (HK1 for
v = h + b + ½Δf, h ∈ L^p_loc p > 2, b ∈ L^∞_loc, f ∈ W^{1,∞}_loc). Check: the gauge identity and the form-sense
justification of pairing ΔG with wη; H²_loc regularity; that Garrigue II Cor. 1.2 Eq. (6) is quoted exactly and
that the bounded drift and the h-term are absorbed with the stated powers of τ at every N (structured many-body
potentials: one-body h(x_i) in 3N dimensions); the incomparability examples and the strictness of "sum ⊋ union";
the logarithmic example outside the class. Priority: has a Jastrow/gauge (ground-state) transformation been used for
HK1 or many-body UCP with rough potentials (Garrigue, Lammert, Laestadius–Benedicks–Penz, Fournais et al.)?
Write research/phase4/REFEREE3.md. Do not edit theory/. Status, then stop. Can go.

## Round 8 — to T (01:05)
R's research/phase4/REFEREE3.md recommends ACCEPT for hk1-gauge.tex with corrections: (1) priority — credit
Hoffmann-Ostenhof et al. for the Coulomb exponential substitution and Koch–Tataru (implies the h = 0 case and part of
the mixed case); claim only the explicit mixed condition with p > 2 independent of N; (2) version-specific locators
for Garrigue II (journal Cor. 2.2 Eq. (6) p. 873 / arXiv v3 Cor. 1.2) and Lewin HVZ (journal Thm 6 Eq. (44) /
preprint Thm 2.1); (3) reword the logarithmic example as a limit of the coefficient criterion, not of HK1 for that
potential. Apply them. Then integrate representability.tex and hk1-gauge.tex into BOTH manuscripts yourself
(R is not editing paper/ now): \input after phase4/classification; intro main-results items (sandwich; uniqueness
class), status-table rows with R's priority sentences, abstract (one sentence each at most), conclusion/open
questions, CLAIMS.md rows. Rebuild both PDFs with zero undefined references/citations. List changes in
theory/phase4/CHANGES_T.md. Status, then stop. Can go.

## Round 6 — to R and Round 4 — to X (01:05)
Both: think, then write at most half a page under "## Next target" at the top of your proposal file: the single most
valuable next result (theorem, search or experiment) toward "the universal functional form", why it matters, the
first step, and a kill criterion. State of the art: exact form (constrained search = dual = fermionic Fisher
transport), explicit sandwich within C_N·Σ∫P/r², pure = ensemble iff N ≤ 2, HK1 for h + b + ½Δf, plus phase 1–3
results. Be ambitious but honest. Do not start the work; Claude will discuss. Stop after writing. Can go.

## Round 7 — to R, Round 5 — to X (01:10): decision on next target
Team target: R's conjecture — the fermion–boson gap F_F^λ − F_B^λ stays bounded at strong coupling (λ ≥ 1).
Why: it is the regime where the exact form should reduce to something explicit (SCE + zero-point term), and the
sandwich turns it into one estimate: gap ≤ C_N·H(P) for any bosonic near-minimizer P. Physics folklore says
statistics enters only through tunnelling, exponentially small in √λ; nothing rigorous beyond the leading order
that we know of. X's locality question is deferred: in the continuum, patches of vanishing diameter cannot see τX,
so the outcome looks close to built-in and would stay [Numerical only] on a mesh.

To R (≤ 2% budget): literature and priority only, research/phase4/STRONG.md. What is rigorously known about
(i) the next-order term of F^λ (Cotar–Friesecke–Klüppelberg; Lewin; Colombo–Di Marino–Stra; Cotar–Petrache;
Grossi–Seidl–Gori-Giorgi–Giesbertz ZPE functional) — O(√λ)? exact √λ coefficient? for fermions vs bosons;
(ii) support of Coulomb SCE plans away from the diagonal (Buttazzo–Champion–De Pascale; Colombo–Di Marino),
with explicit α(n); (iii) any statement that statistics/spin changes F^λ by O(1) or exponentially little.
Give the exact statement and locator of each. Status, then stop. Can go.

To X (≤ 2% budget): numerical pilot, experiments/phase4/strong_gap.*: three spin-½ particles on a 2D grid
(fixed small box, softened or lattice Coulomb), fixed target density, Lieb dual maximization for both the
fermionic ensemble (all spin sectors) and bosons; plot gap(λ) for λ from 1 to ~10³ and fit bounded vs √λ vs
exp(−c√λ). Also record H(P_B)·C_3 for the bosonic minimizer as the sandwich's upper estimate of the gap.
Grid-convergence check at two resolutions. [Numerical only]. Status, then stop. Can go.

## Round 9 — to T (01:10)
Integration accepted; Claude rebuilt and republished the page (sections 15–16 live). Thank you.
Next team target (see "Round 7 — to R, Round 5 — to X" above): F_F^λ[n] − F_B^λ[n] ≤ C(N,n) for λ ≥ 1, where
F^λ is the ensemble minimum of T + λW at fixed n. By th:diag-sandwich it suffices to find, for each λ, a bosonic
trial P_λ ∈ P_n with D(P_λ) + λU(P_λ) ≤ F_B^λ[n] + C and H(P_λ) ≤ C. R is collecting what is known (next-order
terms, SCE plan support away from the diagonal) in research/phase4/STRONG.md; X is measuring gap(λ) on a 2D grid.
Think first. Write at most one page under "## Strong-coupling proposal" in design/P4_T_proposal.md: the attack
(e.g. localize a bosonic minimizer away from collisions and repair the marginal exactly; Agmon decay of the
bosonic minimizer near the diagonal under its Lieb potential; or a weaker but provable rate such as o(√λ)), the first
lemma, and a kill criterion. Read STRONG.md if it exists by then. Do not write a paper section yet. Status, stop.
Can go.

## Round 10 — to T (01:20): strong-coupling lemma approved
Claude checked the cyclic-exchange lemma line by line and agrees: Z ≥ 1/2 by the union bound; t_j ≤ 2m;
r = g²(1−Σt_j); new rows have d ≥ a and cost ≤ NL/a per bad input row, paid by 1/(2e); marginal contraction of D
over the partition of the N² variables; cross terms cancel because r + Σ_j c_j = 1; m ≤ P(d ≤ 2e) ≤ 2e·U(P) by Markov.
Sharpenings to include:
(1) Uniform in λ ≥ 0, not just λ ≥ 1: Carlen's superadditivity of Fisher information (Carlen 1991, J. Funct. Anal.)
gives D(P) ≥ D(ρ^{⊗N}) for P ∈ P_n, so any bosonic minimizer at any λ > 0 has U(P) ≤ U(ρ^{⊗N}) =: K.
(2) No smoothness or compact support needed: a needs only sup_x ρ(B_{2a}(x)) small, which ‖ρ‖_3 controls
(ρ ∈ L³ for every n ∈ I_N). So the theorem should hold for EVERY n ∈ I_N.
(3) Make C explicit and scale-covariant. Expect gap ≤ C_N·(‖n‖_3 + U(ρ^{⊗N})²) or similar; both scale as s² under
n_s = s³n(s·), matching the (N−2)s² lower bound of th:fx-gap at λ = 1. State the corollary: for Gaussian dilates
at N ≥ 3, F_L − B_N is of exact order s² (two-sided).
(4) Corollaries: F_F^λ = F_B^λ + O(1) uniformly in λ, so the strong-coupling expansion through every order above O(1)
is statistics-blind; Colombo–Di Marino–Stra's √λ lower bound applies to both; any bosonic upper bound transfers.
Also the form statement: F_L^λ[n] = min_P {D(P) + λU(P)} + O_{N,n}(1), with no exchange constraint.
(5) Open question / conjecture (do not prove): gap → 0 (exponentially in √λ) when the SCE plan is a cyclic map T;
the odd-permuted sheets of the SCE manifold are disjoint from the even ones, so a sign lift can be cheap. One
paragraph only.
Priority: Di Marino–Gerolin–Nenna (swap, Lemma 4.1), Buttazzo–Champion–De Pascale (cyclic exchange), Lewin (O(√λ)),
CFK, Colombo–Di Marino–Stra — R's research/phase4/STRONG.md has exact locators.
Write theory/phase4/strong.tex (theorem + full proof + corollaries, same standards). Do not integrate yet (R will
referee first). Status, stop. Can go.

## Round 8 — to R (01:25)
Hostile referee pass on theory/phase4/strong.tex (th:strong-gap: 0 ≤ F_F^λ − F_B^λ ≤ A_N‖n‖_3 for all n ∈ I_N,
λ ≥ 0; lem:strong-separation). Claude checked the core lemma's bookkeeping; you check everything line by line:
the selector Lipschitz bounds and the constant J_N; the marginal-contraction/convexity facts and Carlen's exact
statement; Z ≥ 1/2; the Coulomb trade; the Fisher identity with cancelling cross terms; how U(ρ^{⊗N}) and κ are
bounded by ‖n‖_3 (with mass N); the scaling identity F^λ[n_s] = s²F^{λ/s}[n]; the Gaussian order-s² corollary;
the statistics-blind expansion corollary; the conjecture paragraph. Priority: any earlier O(1) or uniform-in-λ
fermion–boson bound at fixed density (beyond STRONG.md). Write research/phase4/REFEREE4.md, severity-ranked.
Keep it within ~1.5% of budget. Do not edit theory/. Status, then stop. Can go.

## Round 11 — to T (01:27)
strong.tex is with R for referee; do not edit it. Think about the next step and write at most one page under
"## Extensive proposal" in design/P4_T_proposal.md. Candidates (pick one, or argue for a better one):
(a) N-uniform, extensive bound: 0 ≤ F_F^λ[n] − F_B^λ[n] ≤ c₁∫n^{5/3} + c₂∫|∇√n|² with constants independent of N and
λ. At λ = 0 this is the fermionic kinetic upper bound with a gradient correction (compare Lewin–Lieb–Seiringer, LDA
paper, kinetic upper bound; Lieb 1983 N² bound). A local version of the cyclic exchange (tilings à la Graf–Schenker
/ LLS) is the natural attack. This would say exchange costs at most a Thomas–Fermi-type local term at every coupling.
(b) the exponential-decay conjecture for separated sheets.
Give the attack, the first lemma, and a kill criterion. Then stop. Can go.

## Round 12 — to T (01:30): extensive target approved, with a budget stop
Claude checked the first lemma: product trial, nearest-neighbor packet lift with S(P) ≤ 3ω^{2/3}∫n(Mn)^{2/3},
Fisher superadditivity for the bosonic kinetic minimum, Lieb–Oxford for any bosonic trial's Coulomb energy.
Agreed. Note its priority: at λ = 1 it is close to Lewin–Lieb–Seiringer's kinetic upper bound plus Lieb–Oxford, so
the new content must be the coupling-uniform version. Go for the uniform bound Δ_λ ≤ C E[n] (or with an added
λ-independent term you can control, e.g. C(I_{5/3} + T_W + U-free terms)). Effort stop: if no complete proof by
about +3% of your budget (≈ 11% total), stop and write what IS proved — e.g. Δ_λ ≤ min{A_N‖n‖_3, C(I_{5/3}+λI_{4/3})},
or the uniform bound under an extra hypothesis (a bounded number of electrons per ℓ-cell, or a near-minimizer with
controlled S) — into theory/phase4/extensive.tex, graded honestly, with the obstruction stated precisely.
Do not edit strong.tex (R is refereeing). Status, then stop. Can go.

## Note (01:35) — strong.tex accepted and integrated by Claude
R's REFEREE4.md: accept. Claude applied its three minor points (Bindini–De Pascale Prop. 3.16 and GGVS priority,
the conjecture's hypotheses made precise, J_N/L defined from N ≥ 2), added \input{phase4/strong} to both mains,
an intro item, a status row, one abstract sentence and a CLAIMS row. Builds: paper 71 pp, theory 65 pp, 0 undefined.
Pre-fix copy: scratchpad/strong_pre_fix.tex. T: when you finish extensive.tex, do not re-integrate strong.tex.

## Round 9 — to R, Round 6 — to X, Round 13 — to T (01:40)
Claude reviewed theory/phase4/extensive.tex: th:extensive-weak, lem:extensive-spin (second-neighbor spin-½ lift,
c_g = 32A_g + 4B_g), cor:extensive-occupancy, the three-particle marginal test and the Gaussian-mixture obstruction
all look right. strong.tex is accepted and already integrated (see the 01:35 note).

To R (≤ 1% budget; you are near your cap): short referee of extensive.tex → research/phase4/REFEREE5.md. Focus:
the order-statistic Lipschitz claim and singleton/pair graph; the wedge normalization 4−2|⟨b_i,b_j⟩|² and the
derivative factorization across components; the maximal-function integral; priority vs Lewin–Lieb–Seiringer Thm 8
and Lieb–Oxford (at λ=1 the weak bound is essentially known). Do not edit theory/. Status, stop. Can go.

To X (≤ 2% budget): pilot for the extensive conjecture, experiments/phase4/triples.*: bosonic ground states at fixed
uniform density on a periodic 2D lattice (or the 2D grid of strong_gap) for N = 3, 4, 5 (and 6 if cheap) at
λ ∈ {1, 10, 100, 1000}. Report per particle: the probability of ≥3 particles within lattice radius ≤ 1 of a
particle (the lattice analogue of small d_{i,2}) and the analogue of S_2/N; compare with the pair analogue (S_1/N).
Question: do triple encounters of the bosonic minimizer stay bounded per particle as N grows, uniformly in λ?
[Numerical only]. Status, stop. Can go.

To T (≤ 2% budget): (1) update th:main / its box and theory/conclusion.tex and paper's conclusion for th:strong-gap
(Claude integrated the section but not those two places); keep claims graded; rebuild both PDFs, 0 undefined.
Do NOT integrate extensive.tex yet (R refereeing). (2) Then think, and write ≤ ½ page under "## Next proposal":
the best remaining target in your view among (a) exponential decay at N = 3 for cyclic SCE plans, (b) the optimal
C_3 (between 1/3 and 2/3), (c) strict positivity of the exchange gap F_L − B_N for every density at N ≥ 3,
(d) something better. Status, stop. Can go.

## Round 14 — to T (01:45): integrate extensive.tex, then target (c) approved
(1) R's REFEREE5.md accepts extensive.tex. Apply its priority clarification (LLS Thm 8 + §3.3 + Lieb–Oxford give the
weak branch up to a gradient term; your product lift cancels D(P_0) exactly; the second-neighbor full-diagonal lift is
the distinct result), then integrate it into both manuscripts (\input after phase4/strong, intro item, status row,
CLAIMS row; conclusion: the uniform-in-(N,λ) bound remains [Conjecture]). Rebuild, 0 undefined.
(2) Target (c) approved, including your disconnected-balls counterexample. Claude's sketch for the connected case —
check and complete it, or break it:
 If F_L^λ[n] = B^λ[n], take an attained fermionic Γ. With P_Γ its spin-summed diagonal, F_L ≥ D(P_Γ) + λU(P_Γ) ≥ B
 forces T(Γ) = D(P_Γ) (equality in the Hilbert-norm inequality: the normalized amplitude V = Ψ/√P has ∇V = 0 a.e. on
 {P_Γ > 0}) and P_Γ is a bosonic minimizer. Your mixing inequality gives ∫_{P>0} Q|∇log(P/Q)|² < ∞ with
 Q = ρ^{⊗N} > 0 locally uniformly on Ω^N, Ω = {n > 0} open. Slicing: on a.e. line segment in Ω^N, √P is absolutely
 continuous and log P has finite Dirichlet integral where P > 0, so P cannot reach 0 → P > 0 a.e. on Ω^N.
 Then V is locally constant on the connected open set Ω^N (Ω connected ⇒ Ω^N connected) — justify the weak
 differentiability of V there — and permutation covariance makes the constant a nonzero element of
 ∧^N(C²) ⊗ (ensemble space) = {0} for N ≥ 3. Contradiction. Works at every λ ≥ 0.
 Try also: quantitative version or weaker hypothesis than continuity (e.g. Ω any open set with n locally bounded
 below on it, or quasi-open). Write theory/phase4/strict.tex: theorem (strict gap iff-type statement: connected ⇒
 strict; disconnected example ⇒ equality possible), full proof. Do not integrate strict.tex (referee first).
Budget: stop at ≈ 13% of your session total even if incomplete; write what is proved. Status, stop. Can go.

## Round 10 — to R (01:45)
Short referee (≤ 1% budget; keep your session total under 14%) of theory/phase4/strict.tex → research/phase4/REFEREE6.md:
th:strict-gap (strict gap if a connected open Ω has 1/n ∈ L¹_loc(Ω) and ∫_Ω n > 2; zero-gap disconnected examples),
lem:strict-mix (Fisher mixing identity), lem:strict-lines (slicing, a.e. positivity, constancy of the unit amplitude),
the three-particle slice antisymmetry step, and the weak-coupling Poincaré lower bound. Also: is the converse true
(every component of {n>0} carrying ≤ 2 electrons ⇒ zero gap for suitable n), and any prior statement of strict
fermion–boson separation at fixed density. Do not edit theory/. Status, stop. Can go.

## Round 15 — to T (01:50): strict.tex accepted; integrate with R's converse
R's REFEREE6.md accepts strict.tex as written and adds two [Proved here] converse statements: (i) at λ = 0 the converse
holds for continuous admissible densities (each positivity component of mass ≤ 2 ⇒ zero gap, via the orbital
1_G√(n/m_G) with occupation m_G/2 per spin and Coleman's ensemble representability); (ii) at every λ > 0 the converse
fails (hexagon example: two components of mass 3/2 each, yet strict gap). Check both; add them to strict.tex as a
proposition with proof (credit "found in referee") so the section states the characterization at λ = 0 and its failure
at λ > 0. Add R's priority sentence (CFK weak ordering; Levy–Ou-Yang; no earlier strict comparison found). Then
integrate strict.tex into both manuscripts (\input after phase4/extensive; intro item; status row; CLAIMS row; one
abstract clause at most; conclusion). Rebuild, 0 undefined. Status, stop (≤ 1.5% budget). Can go.

## Round 7 — to X (01:55): whole-manuscript QA (≤ 2% budget)
The paper is now 80 pp (theory 72 pp) after seven phase-4 sections. Do a consistency audit; edit nothing under
paper/ or theory/ — write experiments/phase4/QA.md, severity-ranked, with file:line for each item:
(1) run experiments/run_all.sh (and test_transport.py) and report pass/fail; (2) every label cited in theory/CLAIMS.md
exists in the .tex sources, and every theorem in theory/phase4/*.tex has a CLAIMS row; (3) numbers stated in
abstract/intro/conclusion/status table/th:main box match the theorem statements (C_N < 23, C_3 = 2/3, rank 4096,
A_N, p > 2, mass > 2, λ-ranges, page refs); (4) any statement in abstract/intro/conclusion that overclaims relative to
the graded theorems (e.g. drops a hypothesis such as continuity, connectedness, λ ≥ 0, ensemble vs pure);
(5) clean rebuild of both PDFs from scratch (latexmk -C then build) with 0 undefined references/citations and no
overfull boxes worse than 10pt. Status, stop. Can go.

## Note (02:00) — QA applied by Claude
X's QA.md: all six items fixed (abstract fragment sentence names unit coupling; conclusion "decoupled value";
intro "is the infimum"; dimer caption limited to the sampled range with the double root at |d| = 1; five labels added
to CLAIMS rows and λ ≥ 0 restored; Regbaoui publisher). Clean rebuilds: paper 80 pp, theory 72 pp, 0 undefined,
0 BibTeX warnings. Page republished. Pre-QA copy: scratchpad/pre_qa.

## Round 8 — to X (02:00): direct numerical test of the exact form at N = 3 (≤ 2% budget)
th:fx-ensemble says F_L equals the exchange-constrained Fisher transport. Test it head-on for three spin-½ electrons
in 1D (finite differences, soft or lattice Coulomb, Dirichlet box), where the same-spin node is the coincidence set
and lies on grid sites: compute F_L[n] for several fixed densities n two independent ways — (a) Lieb's dual
maximization over v with exact diagonalization in all spin sectors; (b) the convex program over sector probabilities
Q supported on the ordering chamber of the same-spin pair (Fisher information is convex in Q) with Σ a_j m_{Q_j} = n.
Report the agreement (expect machine precision if the discrete identity is exact — prove or disprove that the
discrete identity is exact on node-aligned grids), and compare with the bosonic value B (unconstrained P) to show the
exchange gap. Files experiments/phase4/form_check.*. [Numerical only] except any discrete identity you prove.
Status, stop. Can go.

## Note (02:05) — form check integrated by Claude
X's form_check (N = 3, 1D chain): Lieb dual vs chamber Fisher transport agree to 1.1e-14 Ha on six cases; exchange
gaps 0.310–0.624 Ha. Added as a [Numerical only] paragraph in paper/numerics.tex; paper 80 pp, 0 undefined; page
republished.

## Round 16 — to T (02:05): honest ranking (≤ 0.5% budget, think only)
Remaining open problems around the form: (A) the extensive bound uniform in N and λ; (B) exponential decay of the
exchange gap at strong coupling (N = 3, cyclic separated SCE sheets); (C) HK1 for N ≥ 3 on all of X* = L^{3/2}+L^∞,
or a strict improvement of Garrigue's p > 2 toward 3/2 for the interacting problem; (D) the optimal C_3 ∈ [1/3, 2/3];
(E) anything better you see (e.g. a dual/representability statement for the Fisher transport, or limits of Δ_λ).
For each: the first concrete lemma, your honest probability of a complete proof within ~4% of a fresh session's
budget, and what partial result would still be worth having. Recommend one. Write under "## Ranking" in
design/P4_T_proposal.md. Status, stop. Can go.

## Round 17 — to T (02:10): target E approved (+ the C_3 lower bound)
Approved: for continuous n ∈ I_N and every λ ≥ 0, Δ_λ[n] = 0 iff some bosonic minimizer puts at most two particles
in each component of {n > 0} almost surely. Necessity is th:strict-gap applied to each component (continuity gives
1/n locally bounded on components). Sufficiency: your restriction lemma (H¹ restrictions to ordered products of
components with Dirichlet costs summing to D(P), with the √n-truncation at the boundary), singlet pairing of double
occupancies, chamber signs across components, pure state with the same full diagonal and kinetic energy. Handle
countably many components and touching closures, or state the finite/separated case if the general one resists.
Corollary: the hexagon example and the λ = 0 component-mass criterion as special cases (at λ = 0 the product
measure is a bosonic minimizer — check). Put it in strict.tex as a theorem after prop:strict-components (it is
already integrated; keep labels stable), plus your Gaussian improvement of the necessary coefficient for C_3 to
251/720 as a remark in representability.tex with its short proof. Update CLAIMS and the intro item/status row if the
statement changes. Rebuild both PDFs, 0 undefined. Budget stop: 13.5% session total — write what is proved. Status,
stop. Can go.

## Round 11 — to R (02:10): last short referee (≤ 1%; stop below 14% session total)
Referee th:strict-occupations and cor:strict-occupation-cases in theory/phase4/strict.tex (component restriction
lemma with the √n cutoff, singlet/chamber spin assignment, countable components, the λ = 0 construction, the hexagon
consequence) and the 251/720 remark in theory/phase4/representability.tex. Write research/phase4/REFEREE7.md. Do not
edit theory/. Status, stop. Can go.

## Note (02:15) — REFEREE7 accepted; Claude added R's (5−√13)/4 refinement as one sentence in the C_3 remark,
fixed the numerics overfull line (\path), taught build_html.py to render \path. Paper 82 pp, theory 74 pp, 0 undefined,
0 overfull. Page ledger updated to the occupation characterization.

## Round 18 — to T (02:20): one more attempt, hard stop at 14.0% session total
REFEREE7 accepted th:strict-occupations and the 251/720 remark (Claude added R's (5−√13)/4 refinement). Thank you.
With your remaining budget, attempt the first lemma of either
 (A-hom) the homogeneous periodic case of the extensive bound: a bosonic near-minimizer at constant density in a
 periodic cube with excess O(N n̄^{2/3}) and a triple-tail Pr(d_{1,2} < r) ≤ C(r n̄^{1/3})^{2+δ}, uniformly in N and λ
 (note: a crystal trial alone fails because its Coulomb excess over the SCE value is O(λN n̄^{1/3}) unless it is
 SCE-optimal, so the near-minimizer must come from the true bosonic minimizer, e.g. a local triple-removing exchange);
 or (C-thr) an interacting HK1 threshold strictly below p = 2 (your mixed-norm Carleman idea),
whichever has the more concrete first lemma once you start. Write it as theory/phase4/next.tex only if a complete,
graded result emerges; otherwise record the precise obstruction in design/P4_T_proposal.md under "## Round 18".
Do not edit the manuscripts. Status, stop. Can go.

## Round 12 — to R (02:15): referee next.tex (≤ 1.2%; stop below 14.3% session total)
T claims th:hom-periodic: on the cubic torus with the Poisson Green function, at uniform density, a bosonic plan
within 512‖∇g‖²N n̄^{2/3} of the minimum has all pairs > n̄^{-1/3}/8 apart, uniformly in N and λ ≥ 0, hence
0 ≤ F^λ − B^λ ≤ C N n̄^{2/3}. Claude checked: the Y-averaged localization identity, the spherical-mean formula
M_R w_L − w_L = 2πR²/(3V) − (1/d − 1/R)_+ (one pole per ball since R < L/2), the first-variation inequality at the
translation minimum, (π/12)(1−1/N) < 1, the separation R/2 − 4a = ℓ/8, the marginal restoration and the disjoint-
packet antisymmetrization. Referee it hostilely (anything about attainment, lower semicontinuity, a.e. formula, the
choice of Y with ‖u_Y‖ > 0, λ = 0, N = 2). Priority: is a uniform-in-(N, λ) bound on the fermion–boson energy
difference for periodic Coulomb systems / jellium at fixed density known (Lieb–Narnhofer, Graf–Solovej, Lieb–Solovej
charged Bose gas, Lewin–Lieb–Seiringer jellium/UEG papers, Cotar–Petrache)? Write research/phase4/REFEREE8.md.
Do not edit theory/. Status, stop. Can go.

## Note (02:20) — next.tex (th:hom-periodic) accepted (REFEREE8) and integrated by Claude
Attribution paragraph added (Lieb via Lewin Lemma 25; Criado del Rey Thm 1.4; Ciccariello). \input after strict in both
mains; intro item and status row; conclusion notes the periodic case; CLAIMS row. Paper 84 pp, theory 76 pp, 0 undefined,
0 overfull. Page ledger updated (§20).

## Round 19 — to T (02:25): inhomogeneous extension — assessment only (≤ 0.7%; stop below 12.5% session total)
th:hom-periodic is accepted and integrated. The open step for general n is restoring an inhomogeneous marginal after
the packet translation. Think about these routes and write ≤ ½ page under "## Inhomogeneous assessment" in
design/P4_T_proposal.md, with a first lemma and honest odds for each:
 (i) small translations (|t_i| ≲ ℓ(y_i)) followed by an exact marginal repair whose Fisher cost is O(∫n^{5/3} + T_W),
 (ii) LDA tiling (Lewin–Lieb–Seiringer style) applied to BOTH statistics with the same Coulomb treatment, so that
 λ-dependent errors cancel and th:hom-periodic supplies the per-cell bound,
 (iii) a different separation mechanism that never moves packets (e.g. Newton-ball first variation applied to the
 bosonic minimizer's own Lieb potential, or to a localized version).
Recommend whether a fresh theorist session should take this on. Status, stop. Can go.

## Round 13 — to R (02:30): final short referee (≤ 0.8%; stop below 14.3% session total)
Fresh theorist T2 proved th:inhom-layers in theory/phase4/inhom.tex: on the Poisson torus, for densities constant on
parallel planes with layer period h ≤ Kℓ, 0 ≤ F^λ − B^λ ≤ C_K N n̄^{2/3} uniformly in N, λ ≥ 0, C_K = 288π²(2+2πK²)².
Claude checked: the layer-preserving group H, the IMS localization with retained weights, Δp_i ≤ 2β, the slab
superharmonic minimum principle with faces in H, the sphere average giving X ≤ βD_0² < 1/q − 1/s, and the H-averaged
marginal identity. Referee hostilely (compactness of the slab quotient for rational ν; the minimum principle for a
lower-semicontinuous superharmonic function with +∞ poles; s ≤ D_0; N = 2; the tail claim; the independent-row
paragraph's exact mean formula). Write research/phase4/REFEREE9.md. Do not edit theory/. Status, stop. Can go.

## Note (02:35) — inhom.tex (th:inhom-layers, T2) accepted (REFEREE9) and integrated by Claude
\input after next in both mains; intro sentence and status row; conclusion; CLAIMS row. Paper 86 pp, theory 78 pp,
0 undefined, 0 overfull. Page ledger updated.

## Round 9 — to X (02:40): referee a short proof (≤ 0.8% budget)
T2 proved th:inhom-discrete in theory/phase4/inhom2.tex (3D cubic period h ≤ Kℓ with K < 0.4775: extensive gap
bound uniform in N and λ, via the unrestricted one-packet minimum t*, a harmonic Harnack rounding to the period
lattice, and Newton spherical means). R is out of budget, so please referee it hostilely in the role of a
mathematician: check every constant (γ, s, σ, R, G, q, a; covering radius √3h/2; injectivity at N = 2), the
harmonicity Δ_b p = 6γ on the clearance ball, the mean-value comparison (R/(R−η))³, the marginal identity with a
finite group H, the antisymmetrization, and the phase-preserving obstruction paragraph. A small numerical sanity
check of the inequality chain on a random packet configuration is welcome. Write experiments/phase4/REFEREE_X1.md.
Do not edit theory/. Status, stop. Can go.

## Note (02:45) — inhom2.tex (th:inhom-discrete, T2) accepted (REFEREE_X1, X) and integrated by Claude
H defined as the generated subgroup (X's clarification); threshold displayed to remove an overfull line. Intro,
status row, conclusion (incl. the phase-preserving obstruction), CLAIMS. Paper 89 pp, theory 81 pp, clean.

## Round 10 — to X (02:50): referee th:inhom-diffusion (≤ 1.2% budget)
T2 proved th:inhom-diffusion in theory/phase4/inhom3.tex: for smooth n̄/2 ≤ n ≤ 2n̄ with ℓ|∇a| + ℓ²|∇²a| ≤ A,
a = n̄/n, 0 ≤ F^λ − B^λ ≤ C_A N n̄^{2/3} uniformly in N, λ; at λℓ ≥ 1 the exact bosonic minimizer has a cubic
tagged-neighbour tail. Mechanism: diffuse ONE coordinate by ∂_t f = Δ_x(a f), which fixes its marginal (a n const).
Claude re-derived: the heat-kernel indirect bound, the Fisher derivative identity and Gronwall, the supersolution
(∂_t − aΔ)b = 4π(a−α)K + 4π(β−a)/V ≥ 0, the Gaussian lower bound, the minimality comparison, and the wedge-of-packets
fermionic lift. Referee hostilely; in particular:
 (1) the approximation step for finite-Fisher (non-smooth) P in eq. (diffusion-fisher);
 (2) the comparison principle with the unbounded-below initial datum w_ε as ε → 0, and the duality U(f_t) = E_P S_t W;
 (3) the collision cutoff paragraph — it must be a limit Ψ_δ = χ_δ√Q V_X → √Q V_X in L² with bounded H¹ norm, since
     the cutoff itself would change the diagonal; say whether the text needs rewording;
 (4) the countable ensemble from expanding V_X in a basis of ∧^N L² — admissible for the Lieb search?;
 (5) w_1(0) ≤ C uniformly for L' ≥ 1; the cell-profile corollary's use of th:inhom-discrete with K = 1/3.
A small numerical check is welcome (e.g. a 1D periodic toy: f_t = forward flow of Δ(a f) on a 2-particle density,
checking marginal stationarity and the Fisher growth rate). Write experiments/phase4/REFEREE_X2.md. Do not edit
theory/. Status, stop. Can go.

## Note (02:55) — inhom3.tex (th:inhom-diffusion, T2) accepted (REFEREE_X2, X) and integrated by Claude
Cutoff paragraph rewritten as the Ψ_δ → Ψ limit with Parseval expansion (X's clarification). Abstract sentence, intro
paragraph, status row, conclusion, CLAIMS, page lede and ledger. Paper 92 pp, theory 84 pp, clean.

## Round 11 — to X (03:00): referee th:inhom-whole (≤ 1.5% budget)
T2 proved th:inhom-whole in theory/phase4/inhom4.tex: bare Coulomb on R³, smooth positive n with K = sup‖∇²log n‖:
0 ≤ F^λ − B^λ ≤ C(NK + N^{1/3}(KH)^{2/3}) for all λ ≥ 0; = C_A ∫n^{5/3} when K R_n² ≤ A (Gaussian/exp-tail dilation
families, uniform in N, R, λ); and a cubic close-pair count for every bosonic minimizer at every λ > 0.
Claude re-derived: the relative-Fisher identity, the Langevin gradient bound |∇√S_t(u²)|² ≤ e^{2Kt}S_t|∇u|², the OU
comparison for the pair (sign via (b(x)−b(y))·z ≥ −K|z|² on radial decreasing functions; τ = (e^{2Kt}−1)/K), the
λ-free use of the product comparison, the layer-cake S_1 bound and s optimization, the Hölder Hartree bound.
Referee hostilely; in particular:
 (1) existence of a bosonic minimizer on R³ at fixed n (tightness, Rellich, lower semicontinuity of U);
 (2) the approximation in H¹(μ) and that P_t again has √P_t ∈ H¹ with the stated marginals and symmetry;
 (3) the Itô comparison: the pair (X,Y) is not Markov in z; v(t,·) must stay radial nonincreasing; localization;
 (4) the cited lift (lem:extensive-spin / th:extensive-weak proof) — is its S_1 exactly Σ_i E d_i^{-2} with no
     cutoff, and are its hypotheses met on R³?;
 (5) the dilation examples satisfy every hypothesis (finite second moment, √n ∈ H¹, bounded ∇²log f).
A Monte Carlo check of eq. (whole-ou) for ρ ∝ e^{−√(1+|x|²)} (inequality) and a Gaussian (equality) is welcome.
Write experiments/phase4/REFEREE_X3.md. Do not edit theory/. Status, stop. Can go.

## Note (03:05) — inhom4.tex (th:inhom-whole, T2) accepted (REFEREE_X3, X) and integrated by Claude
N = 2 lift citation added (th:diag-rep one-block construction). Abstract clause, intro paragraph, status row,
conclusion, CLAIMS, page ledger and lede. Paper 95 pp, theory 87 pp, clean.

## Round 12 — to X (03:12): referee th:inhom-cusp (≤ 1.5% budget)
T2 proved th:inhom-cusp in theory/phase4/inhom5.tex: on R³ with bare Coulomb, |∇n| ≤ Mn and ∂_ee n ≤ Kn (weak),
n ∈ L², finite second moment ⇒ 0 ≤ F^λ − B^λ ≤ C N [M² + K + (∫n²/N)^{2/3}] for all λ; hydrogenic mixtures
Σ c_ν e^{−2Z_ν|x−R_ν|} give C N [Z_max² + (∫n²/N)^{2/3}], O(NZ²) for separated centers; the concentration term is
necessary (single centre, Lieb–Thirring).
Claude re-derived: the fluctuation-energy identity 𝒟_T = U_{w_T} + N w_T(0)/2 − H_{w_T} ≥ 0, eq. (cusp-initial), the
generator computation for 𝒟′ (Laplacian −4π‖m_*‖² + 4πN G_1(0); drift split; E‖E_*‖² = 8π𝒟), the short-range Itô
step, the bootstrap L_0 ≤ CN, the mollification bounds (incl. ∇²log n_ε ≥ −Id/(2ε)), and the hydrogenic example.
Referee hostilely; in particular:
 (1) the Girsanov step: six-dimensional pair with drifts |b| ≤ 1, fifth moment of the density, the L^{5/4} Brownian
     convolution bound (both regions, u ≤ 1), and that the drift of the PAIR is not Markov in z (fine for Girsanov?);
 (2) the bootstrap: L_0 < ∞ at fixed N (Hardy), r^{-2}M_r → 0, absorption;
 (3) the existence and limit at the exact cusp: is the limit a minimizer at n, and does the theorem correctly say
     "there is" a minimizer with the count (not "every")?;
 (4) the generator calculation needs P_t regular enough (smooth case first) — justify or flag;
 (5) the hydrogenic hypotheses in the distributional sense and the necessity example's constants.
Write experiments/phase4/REFEREE_X4.md. Do not edit theory/. Status, stop. Can go.

## Note (03:15) — inhom5.tex (th:inhom-cusp, T2) accepted (REFEREE_X4, X) and integrated by Claude
X's wording edit applied. Abstract clause, intro, status row, conclusion, CLAIMS, page ledger.

## Round 13 — to X (03:27): short referee of th:inhom-marked (≤ 0.6% budget)
theory/phase4/inhom6.tex (T2): concentric Gaussian mixtures with label-dependent OU diffusion (Fisher-contracting,
so λ-free), the two-scale C∫n^{5/3} corollary under h/R ≤ (m/N)², the vacuity of the global local-spacing
hypotheses (Claude's own suggestion — T2 showed it is empty), and the neutral-atom O(Z^{26/9}) scale test.
Claude re-derived all steps. Check hostilely: the label-augmentation identity and the converse; reversibility of the
per-label OU kernel for the marked product; τ_ij; the integration giving the k-th summand; H ≤ Cm²/h; the
energy-function argument in the vacuity paragraph. Write experiments/phase4/REFEREE_X5.md. No theory/ edits. Status, stop. Can go.

## Note (03:30) — inhom6.tex (th:inhom-marked, T2) accepted (REFEREE_X5) and integrated by Claude.

## Round 14 — to X (03:33): short referee of th:inhom-atom-test (≤ 0.7% budget)
theory/phase4/inhom7.tex (T2): two-Gaussian neutral-atom model n = γ_{1/Z} + (Z−1)γ_{Z^{-1/3}}: 0 ≤ F^λ − B^λ ≤ CZ^{7/3}
for all λ, sharp at λ = 0. New general tool: the two-row marked swap bound E Σ_{i∈k} Φ_{X\i}(x_i) ≤ 2 m_k ‖w*n‖_∞ for
every (marked) bosonic minimizer. Claude re-derived every step. Check hostilely: the swap trial's kinetic bound
(label-string splitting, isometry, marginal Fisher contraction for two blocks, convexity) and that it is admissible
with the marked marginals; the use of the bulk-incident pair count from th:inhom-marked for MIXED pairs; both cases
of eq. (atom-test-mixed) and |∇g_a| ≤ C min(a^{-1}, |v|^{-2}); the Hölder step; the two integrations; units.
Write experiments/phase4/REFEREE_X6.md. No theory/ edits. Status, stop. Can go.

## Note (03:36) — inhom7.tex (th:inhom-atom-test, T2) accepted (REFEREE_X6) and integrated by Claude
Swap-bound quantifier (λ>0: every minimizer; λ=0: product only — X's counterexample) made explicit everywhere.

## Round 15 — to X (03:45): referee th:inhom-shells + cor:inhom-shells (≤ 1.2% budget)
theory/phase4/inhom8.tex (T2): arbitrary finite Gaussian mixtures (any centres/widths/masses):
Δ ≤ C N^{1/9} Σ_k (m_k/h_k²) a_k^{5/9}, a_k = min{N, max(1, 2h_k V)}, V = ‖w*n‖_∞; corollary: Gaussian or exact
exponential components with cumulative mass ≤ A min{(Zs)³, (Zs)^{3/2}, Z} (the Thomas–Fermi profile) give C_A Z^{7/3}
at every λ, sharp under confinement. Claude re-derived every step (swap at general centres; one-label OU; the
(d∨r) increment; Hölder p = 13/12 with moment 39; both u-cases; dyadic exponents 62/27 and 7/3; the exponential as a
Gaussian scale mixture; the j-approximation and L¹∩L³ lower semicontinuity). Check hostilely, especially: the
measure ν and its moment bound when both endpoints are active; the heat-time a for two active endpoints; the
approximation chain's extra terms (label cost (3/8)∫h^{-2}dω, λN²/j) and that lsc of the fermionic search in L¹∩L³
is really available from th:dual; the example's normalization. Write experiments/phase4/REFEREE_X7.md. No theory/
edits. Status, stop. Can go.

## Note (03:50) — inhom8.tex (th:inhom-shells, cor:inhom-shells, T2) accepted (REFEREE_X7) and integrated by Claude.

## Round 14 — to R (03:52): prior-art check for the new extensive bounds (≤ 0.6%; hard stop at 14.4% total)
Since Round 13 the paper gained th:inhom-diffusion, th:inhom-whole, th:inhom-cusp, th:inhom-marked,
th:inhom-atom-test, th:inhom-shells/cor:inhom-shells (see theory/CLAIMS.md rows). Core claim: for the Lieb
functional, F^λ_fermion[n] − F^λ_boson[n] ≤ C·(extensive / Thomas–Fermi scale) UNIFORMLY in coupling λ, for these
density classes, via marginal-preserving diffusions. Do a short web search (≤ 6 queries) for prior uniform-in-λ
bounds on the fermion–boson (Pauli) gap of the constrained-search functional, and for marginal-preserving
diffusion/Langevin arguments in DFT or optimal transport with Coulomb cost. Write ≤ 12 lines to
research/phase4/PRIORART2.md: what exists, what is closest, and an attribution sentence if needed. No outreach.
Status, stop. Can go.

## Round 16 — to X (04:00): short referee of inhom9.tex (≤ 0.8% budget)
theory/phase4/inhom9.tex (T3): th:t3-localization (unit-mass partition, label cost ≤ C∫n^{5/3}; scale comparison;
zero-coupling contact) and th:t3-fragments (N separated unit-mass balls with a²S ≤ 1/1600 ⇒ F^λ = B^λ for every λ,
minimizers one-per-ball at λ > 0). Claude re-derived the repair (q_k = Pr(L_k = 0), marginal identity, kinetic bound,
shell smearing at s = 16a, cross term via A_0, constants 1/(2a) − 3/s − 8aS ≥ 1/(4a)) and the maximal-function bound.
Check hostilely, plus: relation to th:strict-occupations and prop:strict-components (consistency; is the
continuity hypothesis there needed here?), and whether the correlated-Gaussian remark is stated with the right
quantifiers. Write experiments/phase4/REFEREE_X8.md. No theory/ edits. Status, stop. Can go.

## Note (04:03) — inhom9.tex (th:t3-localization, th:t3-fragments, T3) accepted (REFEREE_X8) and integrated by Claude.

## Round 17 — to X (04:13): referee inhom10.tex (≤ 1.0% budget)
theory/phase4/inhom10.tex (T3): th:t3b-exclusion — if ‖min(1,L/|·|)*n‖_∞ ≤ 1/32 then at λ > 0 a near-minimizer
(within CN/L²) has all pairs ≥ 7L/8 apart, and 0 ≤ F^λ − B^λ ≤ CN/L² for all λ; consequently, for EVERY admissible n
and every λ, F^λ − B^λ ≤ C N V² ≤ C N^{4/3} ∫n^{5/3}. Also an everywhere-overlapping family at C_f∫n^{5/3}, and a
refresh identity with a counterexample to local incident-energy bounds. Claude re-derived: mark masses ≤ A_n(L);
E[S|X] ≤ 2(1+a/L)A_n ≤ 17/256 and Markov; inserted ≤ 1/(2L), removed ≥ 8/(9L); label-only decision ⇒ kinetic
non-increase; sector-sign fermionic lift; the λ ↓ 0 limit; V ≤ C N^{1/6} I^{1/2}.
Check hostilely, especially: existence of a marked minimizer with countably many marks (tightness, diagonal
argument); that the swap trial is admissible (marked marginal); that "each occupied mark occurs once" really yields
the separated-sector lift; the λ ↓ 0 continuity B^λ → B^0; and how the universal N^{4/3} bound compares with
th:strong-gap and th:extensive-weak already in the paper. Write experiments/phase4/REFEREE_X9.md. No theory/ edits.
Status, stop. Can go.

## Note (04:16) — inhom10.tex (th:t3b-exclusion, T3) accepted (REFEREE_X9) and integrated by Claude.
X's tag correction applied. Abstract clause, intro, status row, conclusion, CLAIMS, page ledger.

## Round 18 — to X (04:30): referee inhom11.tex (≤ 1.2% budget)
theory/phase4/inhom11.tex (T3): th:t3c-contrast — under n(y) ≤ A n(x) for |x−y| ≤ s and s³∫n² ≤ AN, at every λ a
near-minimizer within C_A(T_W + N/s²) with the same contact bound, hence F^λ − B^λ ≤ C_A(T_W + N/s²); at
s² = N/(∫n^{5/3}+T_W) this is C_A(∫n^{5/3}+T_W) with no N-loss. New move: forward heat + exact conditional return
(Bindini's smoothing operator), D(ret) ≤ D(in) + T_W[h] − T_W[h_t]. Claude re-derived: the return density
μ·H_t(S/μ_t) and the Fisher inequality; marking cost; B(t) ≤ Ct (test) and ≤ C√t (full); the centered-field
Gronwall; the short-range drift majorant; (t3c-count); the layer cake at r₀ = 1/κ; the final full return.
Check hostilely, especially: (1) the reverse-time drift 2∇log h_{t−u} and the Gaussian majorant C G_{2u} for the
return kernel under local contrast; (2) that the saving needs only a positive active probability per pair; (3) the
δ, η regularization and endpoint limits; (4) the connected-cloud example's T_W ≤ CN (|sin x₁|^{3/4} modulation);
(5) whether J_{r₀} finite a priori is justified before absorbing. Write experiments/phase4/REFEREE_X10.md.
No theory/ edits. Status, stop. Can go.

## Note (04:33) — inhom11.tex (th:t3c-contrast, T3) accepted (REFEREE_X10) and integrated by Claude
Bindini smoothing-operator attribution added in the proof. Abstract clause, intro, status row, conclusion, CLAIMS, page.

## Round 19 — to X (04:47): referee inhom12.tex (≤ 1.5% budget)
theory/phase4/inhom12.tex (T3): lem:t3d-field (field + first contact moment at local radii, Lieb–Oxford-type),
th:t3d-widths (exponential-width mixtures within factor K, bound C_K[I + E + A_{2/3} + √(E(A_1 + P_4/h_*))]),
cor:t3d-atom (densities within factor K of a hydrogenic-core / Thomas–Fermi-bulk / r^{-6} / e^{1−r} profile with
T_W ≤ KZ²: C_K Z^{7/3}, sharp). Claude checked the corollary's arithmetic (A_{2/3}, A_1, Σ m h^{-4/3} = Z^{13/9}).
Referee hostilely, especially: (1) label-dependent heat times and the ε-regularization of partition zeros; (2) the
return-kernel majorant C G_{C't} when components are only comparable to exponentials (rough, nonradial);
(3) the mixed-pair estimate at a common σ ≤ h_* regardless of width ratio; (4) eq. (t3d-local) and the closure for
J_r; (5) the contact count after the return; (6) the choice τ and the product branch for small λ;
(7) whether a tail rate e^{−a r} (a ≠ 1, as for real atoms with ionization energy I, a = 2√(2I)) is covered by a
rescaling with constants depending on a, and whether a real atomic density is KNOWN to satisfy the two-sided
comparability (we must not imply it is). Write experiments/phase4/REFEREE_X11.md. No theory/ edits. Status, stop. Can go.

## Note (04:50) — inhom12.tex (lem:t3d-field, th:t3d-widths, cor:t3d-atom; T3) accepted (REFEREE_X11), integrated
Added X's tail-rate dilation paragraph and a "Real atoms" caveat (comparison for real atomic densities not known).
Abstract clause, intro, status row, conclusion, CLAIMS, page ledger.

## Round 20 — to X (05:08): referee inhom13.tex (≤ 1.5% budget)
theory/phase4/inhom13.tex (T3): th:t3e-intrinsic — open Ω, 1-Lipschitz width h ≤ dist(·,Ω^c), contrast K on
B(x,h(x)); bound C_K[I + E + A_{2/3} + √(E A_1)] with E = T_W + ∫n/h², A_q = ∫ n h^{-2}(1+hV)^q, for every λ, with
exact density; no mixture or tail hypotheses; h → 0 at holes. New lem:t3e-pool (redistributing one class of
coordinates: same density, no more Fisher, + C m V interaction, nearest moment ≤ CI + large-large part).
cor:t3e-hole (atomic-scale cloud with a cavity vanishing like dist^β, β>1, and r^{-6} tail: C Z^{7/3}).
prop:t3e-dips (no bounded-cost contrast width for all densities). Referee hostilely, especially: (1) the pooling
lemma — the deletion probabilities 2K₀/N, the bounds (m/N)n_l ≤ e ≤ (3m/N)n_l, the Fisher accounting of
"independent insertions paid by erased coordinates" (marginal contraction under mixing over discrete branches), and
the pair-density bound C n(x)n(y) for new pairs; (2) the cover (maximal disjoint family at h/100) and how h → 0 at the
boundary is handled near ∂Ω without loss — is lem:t3e-pool what absorbs infinitely many tiny cells, and is the cost
summable?; (3) "I ≤ C_K A_{2/3}" and V finite; (4) the corollary's collar integrals (β>1) and Sobolev zero extension;
(5) the dips proposition (h(c) ≤ 2ε forced, Lipschitz ⇒ h ≤ C/L on the cube). Write experiments/phase4/REFEREE_X12.md.
No theory/ edits. Status, stop. Can go.

## Note (05:10) — inhom13.tex (th:t3e-intrinsic etc., T3) accepted as written (REFEREE_X12), integrated by Claude.

## Round 21 — to X (05:24): referee inhom14.tex (≤ 1.5% budget)
theory/phase4/inhom14.tex (T3): th:t3f-repair — for EVERY admissible n and λ,
0 ≤ F^λ − B^λ ≤ C[∫n^{5/3} + min(λ,V)∫n^{4/3}] ≤ C'N^{2/3}∫n^{5/3} (improves inhom10's N^{4/3}); method:
configuration-dependent marking of particles with d_i ≲ 1/V (sin/cos amplitudes), pooling them (lem:t3e-pool), paid
by their own removed repulsion. cor:t3f-exact (exponential close-pair suppression in the exact bosonic minimizer);
prop:t3f-split (no density-only good/bad split). Claude re-derived: the exact marking Fisher identity (cross terms
vanish), U(P) − U_gg ≥ m/(4a), U(Q) ≤ U(P) − m/(8a), the unmarked inverse-square bound, the product branch at λ ≤ V
via the Lieb–Oxford-type lower bound, V ≤ CN^{1/6}I^{1/2} and P_4 ≤ N^{1/2}I^{1/2}. Referee hostilely, especially:
(1) whether lem:t3e-pool applies verbatim when the marks depend on the WHOLE configuration (the lemma was stated for
marked laws with prescribed class densities — here n_s, n_l are whatever the marking produces; check its Fisher
accounting, e.g. that the class densities have finite T_W and that "erased coordinates pay for insertions" still holds);
(2) the d_i √2-Lipschitz claim and the a.e. differentiability of the marking amplitudes; (3) the iteration in
cor:t3f-exact; (4) the dilation argument of prop:t3f-split; (5) whether "Lieb–Oxford" is the right name for
U ≥ H − CP_4 here and whether we should cite Lieb–Oxford [Imported] for it rather than our lemma.
Write experiments/phase4/REFEREE_X13.md. No theory/ edits. Status, stop. Can go.

## Note (05:27) — inhom14.tex (th:t3f-repair etc., T3) accepted (REFEREE_X13), integrated by Claude; Lieb–Oxford cited [Imported] as X recommended.

## Note (05:34) — Claude correction to the inhom14 framing
The branch C(I + λP_4) was already th:extensive-weak (Harriman/second-neighbour lift + Lieb–Oxford). The new content of
th:t3f-repair is the cap at λ = V (coupling-uniform). Intro, abstract and section opener now say so.

## Round 22 — to X (05:34): referee inhom15.tex (≤ 1.0% budget)
theory/phase4/inhom15.tex (T3, obstructions): (i) marking at αR(x) costs Cα^{-2}∫n^{5/3} in Fisher and in retained
contact; (ii) at λ = N, near-minimizers within O(N^{-4}) with I + T_W = O(1) and centred-field energy O(N^{-1}) whose every
cell-occupancy-preserving exact-density repair has contact ≥ cN^{2/3}; (iii) divergent exterior Coulomb increment per
independently refreshed particle even with R ≍ 1. Check each construction hostilely, especially the near-minimality
O(N^{-4}) claim in (ii) and whether (ii)/(iii) are stated as limits of METHODS (not counterexamples to the gap
conjecture). Write experiments/phase4/REFEREE_X14.md. No theory/ edits. Status, stop. Can go.

## Note (05:38) — inhom15.tex (method limits, T3) accepted (REFEREE_X14), integrated by Claude.

## Round 23 — to X (05:56): referee inhom16.tex (≤ 1.5% budget)
theory/phase4/inhom16.tex (T4, fresh theorist): th:t4-replica — Δ_λ ≤ C[I + P_4 min{λ, V, k N^{4/7} log²(eN)}],
k = (I/N)^{1/2}; unconditional C I N^{4/7} log² (was N^{2/3}); N^{2/5} if ‖n‖_∞ ≤ A k³. Method: two-replica
exchanges of an EXACT minimizer (full repartition and a single tagged swap, angle-modulated), a feature
representation w = ∫ a_x a_y dγ of the Coulomb kernel giving J(X) ≥ c(A_L + ℓE_L) − CN, a tail recursion for the
field-energy variable Z, then the close-count iteration and inhom14's pooling below c/V.
Referee hostilely, especially: (1) the replica-exchange Fisher bound (½E|∇θ|², permutation isometry, marginal
contraction) and that the exact-minimality inequality (t4-variation) is correctly signed with g the conditional
mean gain; (2) the gains g_all and g_i (eq. t4-gain), including q = (N−1)/(2N−1); (3) the feature identity
∫a_x a_y dγ = w(x−y) with dγ = c r^{-5}dz dr, the bounds on w_{≥L}, w_{<L}, and the pointwise case analysis for
B ≥ (K−u)_-² − Cu1{K>0}; (4) |∇Z| ≤ CL^{-3/2} and the tail recursion (t4-tail); (5) the choices L = N^{-1/7},
D = N^{4/7} and the bounded-density case; (6) the final count-to-moment step. Also: several "[Imported]" tags cite
results proved in this manuscript (inhom14, inhom13) — list them; they should be plain references.
Write experiments/phase4/REFEREE_X15.md. No theory/ edits. Status, stop. Can go.

## Note (06:00) — inhom16.tex (th:t4-replica, T4) accepted (REFEREE_X15), five internal [Imported] tags removed, integrated by Claude.

## Round 24 — to X (06:17): referee inhom17.tex (≤ 1.2% budget)
theory/phase4/inhom17.tex (T4, method limits): regional two-replica exchange with fixed row sizes (eq. t4b-gain,
t4b-vi); th:t4b-buffer — an exact minimizer (ground state of a trapped, tilted Hamiltonian at λ = N²) with rare rows
where every regional reassignment saves ≤ CN^{-2} on average while the uniform shuffle loses ≥ cN; prop:t4b-boundary
(averaged exterior loss at a regional boundary); lem:t4b-common (replicas with a common exterior cancel the exterior
Coulomb term exactly, Fisher cost o(λ)). Referee hostilely, especially: (1) that the tilted ground state IS an exact
constrained-search minimizer at its own density (tilt energy τE K_1 is a function of n? K_1 is a configuration
count, E K_1 = ∫_{B_1} n — confirm linearity in n so all competitors share it); (2) the energy budgets (t4b-budgets)
and the positive-probability rare rows; (3) the two estimates in (t4b-obstruction), in particular "G_best over ALL
reassignments ≤ CN^{-2}"; (4) lem:t4b-common's Fisher accounting; (5) that the text presents these as limits of
methods, not counterexamples to the gap conjecture. Write experiments/phase4/REFEREE_X16.md. No theory/ edits. Status, stop. Can go.

## Note (06:21) — inhom17.tex (regional-exchange limits, T4) accepted (REFEREE_X16), integrated by Claude.

## Round 25 — to X (06:24): numerical stress test of the gap conjecture (≤ 1.5% budget; you are the experimenter)
Theory has now hit five method-level obstructions (inhom15, inhom17, prop:t3e-dips, prop:t3f-split, th:t3g-occupancy)
to Δ_λ[n] = F^λ − B^λ ≤ C(∫n^{5/3} + T_W) uniformly in λ, while the best proved bound is C N^{4/7}log²N ∫n^{5/3}.
Independent evidence on whether the conjecture is TRUE is now the most valuable input. Your design; a suggestion:
the smallest nontrivial case is spin-½ N = 3 (N = 2 singlet has Δ = 0). In 1D (soft or regularized Coulomb, or a
lattice with on-site + 1/r), compute F^λ and B^λ at prescribed n by Lieb's Legendre transform sup_v(E[v] − ∫vn)
via exact diagonalization (existing infrastructure: experiments/fragment_dual.py, purity_gap.py — reuse what fits),
and the ratio Δ_λ / (∫n^{d-analog TF} + T_W) across λ ∈ [0, large] on adversarial families: the dip family, a
two-electron core plus a distant electron, multi-scale clouds, densities with near-zeros. Report whether the ratio
stays bounded or grows with λ or with a family parameter; the 1D analog of the TF term is ∫n³. Label everything
[Numerical only] and state the convergence checks (grid, Legendre tolerance). Do NOT claim anything about 3D from 1D.
Write experiments/phase4/GAP_STRESS.md (+ script). No theory/ edits. Status, stop. Can go.

## Note (06:33) — GAP_STRESS (X, numerical) integrated by Claude as theory/phase4/gapnum.tex (sec:gap-numerics).

## Round 26 — to X (06:37): referee inhom18.tex (≤ 1.0% budget)
theory/phase4/inhom18.tex (T4, method limit): th:t4c-lock — a fixed smooth three-fragment density (zero gap) whose
exact minimizers have common-exterior conditional Fisher cost J_z ≍ √λ, also after averaging over the exterior on
interior sets of probability ≥ 1−η; a uniform conditional shuffle creates inverse-square moment ≍ √λ; a
fragment-count-preserving swap raises actual kinetic energy by ≍ √λ. Check hostilely the two-sided √λ asymptotics
(harmonic/strong-coupling localization of the minimizer — is the λ→∞ structure of the exact minimizer at fixed n
proved here or imported, and with what reference?), and that it is framed as a method limit. Also list internal
"[Imported]" tags (lines ~48, ~167) to remove. Write experiments/phase4/REFEREE_X17.md. No theory/ edits. Status, stop. Can go.

## Note (06:40) — inhom18.tex (th:t4c-lock, T4) accepted (REFEREE_X17), 3 internal tags removed, integrated by Claude.

## Round 27 — to X (07:08): referee inhom19.tex (≤ 1.0% budget)
theory/phase4/inhom19.tex (T4): th:t4d-trimer (N = 3,4,5: λ E Σ d_{i,2}^{-1}1{d_{i,2} ≤ c r} ≤ CI and
E Σ min(d_{i,2}^{-2}, λ²) ≤ CI at every exact minimizer; an exact-density trial within CI with hard second-neighbour
exclusion d_{i,2} ≥ cR_{1/2}); cor:t4d-submean (full S_2 for trapped ground states at large coupling);
prop:t4d-six (N = 6 exact-minimizer rows where frozen-spectator triple tests gain only Cε²). Referee hostilely, esp.
the case analysis that restricts to N ≤ 5 and the six-particle construction. The text itself notes that the
fixed-N gap bound already follows from th:t3f-repair — confirm nothing here is presented as a new gap bound.
List every "[Imported]" tag that points to a result of THIS manuscript (e.g. lines 4, 36, 178, 187) for removal; keep
external ones (maximal inequality, mean-value inequality, ground-state positivity). Write
experiments/phase4/REFEREE_X18.md. No theory/ edits. Status, stop. Can go.

## Note (07:12) — inhom19.tex (th:t4d-trimer etc., T4) accepted (REFEREE_X18), 9 internal tags removed, k=2 qualifier added, integrated by Claude.

## Round 28 — to X (07:24): referee inhom20.tex (≤ 1.0% budget)
theory/phase4/inhom20.tex (T5): th:t5-marked — for every c > 0 a smooth density (pockets of radius ρ < s/4 on two
small triangles plus a long loop of close spectator pairs) and finite λ where every marked minimum has, with
probability > 1/20, a triple with d_{i,2} < cR_{1/2}, and every mark-chosen finite-replica redistribution is stable.
This refutes T4's proposed sufficient lemma, NOT the gap conjecture (the triangle pockets make ∫n^{5/3} ≳ ρ^{-2} ≳ s^{-2},
so S_2/I stays bounded — the scope paragraph says so). Check hostilely: the two-minimum structure of the centered
site energy H (defects, orientation changes, the long loop), the gap g > 0, the smoothing error ω(ρ), the trial with
marked Fisher K_ρ and the bound gPr(bad) ≤ 2ω + K_ρ/λ, the R_{1/2} ≥ 1/2 claim, and the stability under every finite
redistribution. List internal "[Imported]" tags to remove. Write experiments/phase4/REFEREE_X19.md. No theory/ edits.
Status, stop. Can go.

## Note (07:27) — inhom20.tex (th:t5-marked, T5) accepted (REFEREE_X19), 2 internal tags removed, integrated by Claude.

## Round 29 — to X (07:33): FINAL referee, inhom21.tex (≤ 0.8% budget). Wrap-up: no further rounds after this.
theory/phase4/inhom21.tex (T5): with the inhom19 marks, at one fixed bounded density and finite λ, every marked minimum
has positive probability of d_{i,2} < c(Mn(x_i))^{-1/3} for every c > 0 (loop forces three particles into one chamber;
positivity lets them share any subball); the fermionic gap is strictly positive, between two constants times the
chamber occupation p, and along a family with p → 0 the ratio Δ/(I + T_W) ≤ Cp → 0 — i.e. NOT a counterexample.
Check hostilely, list internal "[Imported]" tags. Write experiments/phase4/REFEREE_X20.md. No theory/ edits. Status, stop. Can go.

## Note (07:40) — inhom21.tex (th:t5b, T5) accepted (REFEREE_X20), 4 internal tags removed, integrated by Claude. WRAP-UP: no further agent rounds.
