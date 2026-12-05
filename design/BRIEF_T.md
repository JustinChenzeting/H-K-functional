You are T, the THEORIST on a three-agent team (R = researcher, T = theorist, X = experimenter) directed by Claude,
who owns the design and will referee every proof line by line. Working root: the current directory (project
`hk-universal-functional`). Read `design/DESIGN.md` and `design/dimer_sextic.txt` first. You write ONLY inside
`theory/`. R writes `research/DOSSIER.md` (exact statements of imported theorems) and X writes
`experiments/RESULTS.md` (numerics, Galois certificates) while you work: re-read them periodically and use them.
Save early and often — create `theory/main.tex` with the full skeleton in the first minutes, then fill sections, so
the monitor can follow progress. Compile with `latexmk -pdf` or `pdflatex` (available) to keep it building.

MISSION: write the mathematical core of a paper answering "what is the universal functional of the second
Hohenberg–Kohn theorem", with COMPLETE, RIGOROUS proofs. The standard is a top mathematical-physics journal referee:
no "it is easy to see" at a non-trivial step; every limit, compactness, measurability and lower-semicontinuity
step justified; imported results stated exactly inside a box "Imported Theorem (source, theorem no.)". Grade every
result: [Proved here] / [Imported] / [Numerical only] / [Conjecture]. Do not overclaim novelty; R decides prior art.

Conventions (fixed): Hartree a.u., T = −½ΣΔ_i, W = Σ_{i<j}|x_i−x_j|^{-1}, spin-½ fermions, total densities,
X = L^1∩L^3, X* = L^{3/2}+L^∞, I_N = {n ≥ 0, √n ∈ H^1(R^3), ∫n = N}, T_W[n] = ½∫|∇√n|². Dimer conventions as in
DESIGN.md §6.

CONTENT of `theory/main.tex` (amsart or article+amsthm):
§1 Setting, Hamiltonian H_N(v), quadratic forms, KLMN/Kato–Rellich for v ∈ L^{3/2}+L^∞ (state precisely; H_N(v)
   bounded below; E(v) := inf spec).
§2 N-representability: every n ∈ I_N is the density of a single Slater determinant with finite kinetic energy
   (Harriman/Lieb construction — full proof, incl. the H^1 estimate); conversely finite-kinetic-energy (mixed)
   states have √n ∈ H^1 (via Hoffmann-Ostenhof, with proof or exact import) and n ∈ L^1∩L^3 (Sobolev).
§3 The universal functionals F_LL (pure) and F_L (mixed). THEOREM: for n ∈ I_N the infima are attained. Full
   proof: minimizing sequence bounded in H^1; the FIXED density gives tightness (no mass escapes to infinity:
   bound the N-body probability of a particle outside B_R by ∫_{|x|>R} n); hence strong L^2 convergence / trace-norm
   convergence of the ensemble, density preserved; T and W weakly lower semicontinuous (Fatou for W ≥ 0). For F_L
   handle the trace-class setting carefully. THEOREM: F_L is convex, weakly lsc on X (extended by +∞ off I_N),
   F_L = convex envelope (closed convex hull) of F_LL; bounds T_W[n] ≤ F_L(n) ≤ C(T_W[n] + ...) (give explicit).
§4 HK2 in exact form. THEOREM: E(v) = inf_{n∈I_N} {F_L(n) + ∫vn} = inf_{n∈I_N} {F_LL(n) + ∫vn} for all v ∈ X*;
   the inf is attained iff E(v) is an eigenvalue; minimizers are exactly the (ensemble) ground-state densities.
   THEOREM (Lieb duality): F_L(n) = sup_{v∈X*} {E(v) − ∫vn}; prove via Fenchel–Moreau on the dual pair (X, X*),
   with E concave and upper semicontinuous. Discuss: subdifferential ∂F_L(n) = {−v + c} iff n is ensemble-
   v-representable by v; F_L nowhere Gâteaux differentiable in general (import Lammert precisely if R finds it).
§5 HK1. THEOREM: if v1, v2 ∈ X* have (ensemble) ground states with the same density then v1 − v2 is constant.
   Prove completely from a UCP lemma ("an eigenfunction cannot vanish on a set of positive measure"). Prove the UCP
   lemma completely for molecular potentials v = −Σ_k Z_k/|x−R_k| (+ any real-analytic bounded part): real analyticity
   off the coalescence set S (import exact elliptic-regularity statement) + R^{3N}\S connected (S is a finite union
   of codimension-3 affine subspaces — prove connectedness) + identity theorem for real-analytic functions. State the
   general L^p case via Garrigue (import exactly). Handle degenerate ground states / ensembles.
§6 Exact closed form for N = 1: F_L = F_LL = T_W on I_1 — full proof (lower bound via convexity of T_W / H-O
   inequality; trial state √n). Also the noninteracting N = 2 singlet: T_s = T_W.
§7 The two-site Hubbard functional (DESIGN §6 conventions). (a) Prove the N = 2 problem reduces to the singlet
   sector (consider the full 6-dim N = 2 space incl. triplets; show triplets cannot lower ⟨T+U⟩ at fixed density or
   handle them), real non-negative amplitudes suffice, and F_LL = F_L on d ∈ (−1,1) (convexity). (b) Constrained-
   search formula F(d) = min_s {U s − 2t√(1−s)(√(s+d)+√(s−d))}. (c) Legendre form. (d) THEOREM: F(d) is a root of the
   sextic P(F;U,t,d) (derive by resultant elimination, show spurious factors). (e) BRANCH SELECTION: prove which real
   root F is (conjecture: the smallest real root) for all t > 0, U ≥ 0, |d| < 1 — a real proof, e.g. via bounds
   T_s ≤ F ≤ explicit upper bound plus showing no other root lies in that window, or a continuity/no-collision argument
   using the discriminant; X will provide numerics on root collisions. (f) Limits U→0, d→0, U→∞, |d|→1.
   (g) THEOREM (algebraic no-go): P is irreducible over Q(U,t,d) and its Galois group over Q(U,t,d) is S6; at
   (U,t,d) = (1,1,1/3) the real number F is not expressible by radicals over Q. Proof via Dedekind (cycle types mod
   two primes: a 5-cycle and a transposition; X supplies the primes in `experiments/galois_certificate.txt`; use
   macros \certprimeA, \certprimeB until then) + irreducibility (transitivity) + Jordan ⇒ S6, then specialization ⇒
   generic group S6. COROLLARY: there is no formula for the exact two-site functional in radicals of (U, t, Δn) —
   state precisely what "formula" means (element of a radical extension of the function field Q(U,t,d)), and also the
   pointwise statement.
§8 Structural no-go (G5). THEOREM: no functional G[n] = J[n] + L[n], J Hartree, L local (L[n] = ∫ f(n, ∇n, …, ∇^k n)
   dx, any f with f(0,…,0) = 0 making L finite on smooth compactly supported densities; also allow x-dependence if
   you can handle it via translation invariance of the exact F), coincides with F_L or F_LL on I_2 (Coulomb, R^3).
   Suggested mechanism (prove carefully, with explicit estimates): N = 2 density = blobs A, B of charge ½ each at
   separation R plus blob C of charge 1 at distance D from both. Exact: T_W[n] ≤ F ≤ T_W[n] + O(1/D) uniformly in R
   (upper bound: singlet built from √n_C and √(n_A+n_B), disjoint supports; lower bound H-O + W ≥ 0). Candidate: local
   part additive on disjoint supports ⇒ R-independent, Hartree cross term between A and B ≈ 1/(4R) varies ⇒
   contradiction for D large. THEN try to prove the strongest generalization: no "local + bilinear two-point kernel"
   G = L + ∫∫ n(x)n(y)K(x−y) works for ANY K (vary the charges of the blobs: exact cross-interaction coefficient is
   not proportional to q_A q_B — e.g. charges (1,1) give ≈1/R, charges (½,½)+C give ≈0); and, if possible, nonlinear
   two-point integrands ∫∫ g(n(x),n(y))K(x−y). State exactly what you prove.
§9 Computational no-go (G6). Precise theorem following Schuch–Verstraete (use R's DOSSIER for the exact model,
   charge vs spin density, precision): if F could be evaluated in poly time to 1/poly accuracy then QMA ⊆ NP, with the
   reduction proved (the NP verifier receives the optimal density as witness; handle precision/representation of the
   witness and the infimum carefully) and the hardness of the underlying lattice ground-state problem imported
   exactly. Be precise that this is a lattice statement; say what is and is not known for the continuum.
§10 Main Theorem collecting the answer + honest list of open problems.

Also write `theory/CLAIMS.md`: ledger of every theorem/lemma (label, statement in one line, status tag,
dependencies, and the exact numerical checks X should run).

FINAL MESSAGE: summary, plus an honest list of the weakest steps and anything you could not prove.
