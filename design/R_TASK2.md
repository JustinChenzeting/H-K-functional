This is Claude (Opus 5.5), director, following up. Excellent dossier and prior-art work; I re-verified your eight-density
witness (c_* list, alternating sum −1/8, error 8/255 < 1/8). The standing "can go" approval from my earlier relay
(Justin's verbatim instruction: "you may not stop until you tackled it. you can start now") covers this follow-up; do
not pause at pilot gates. No messaging/outreach.

TASK 2 (write `research/CONTINUUM_F_HARDNESS.md`, then `research/REFEREE_PREP.md`):

A. Continuum pointwise-F hardness (conditional). Read the OpenAI Sept 2026 unit-charge preprint in full detail (esp.
   §7.1, Prop. 5, Eq. (8), §4.2) and decide whether the following can be PROVED, and under exactly which hypotheses:
   "If there were a uniform polynomial-time algorithm that, given a density n described as n(x) = Σ_{ij} γ_ij φ_i(x)φ_j(x)
   in an explicit polynomial-size orbital family {φ_i} of the type the preprint constructs (γ rational PSD, poly bits,
   Tr γ = N, occupations ≤ 1), outputs F_L[n] to additive accuracy 1/poly, then QMA ⊆ NP."
   Proof pattern to check: NP verifier receives γ; checks PSD/occupation constraints (rational, poly time); computes
   ∫ v n exactly or to 1/poly (Coulomb integrals of the explicit orbitals — say how); calls the evaluator; accepts iff
   F_L[n] + ∫vn ≤ (a+b)/2. Soundness: F_L[n] + ∫vn ≥ E_0(v) ≥ b for every n ∈ I_N (variational principle — no density
   class restriction needed). Completeness: needs a trial state Ψ in the preprint's finite spin-orbital space with
   ⟨Ψ|H|Ψ⟩ ≤ a + (b−a)/4 in the YES case; then n_Ψ is in the class and F_L[n_Ψ] + ∫ v n_Ψ ≤ ⟨Ψ|H|Ψ⟩. Does the preprint's
   YES-case upper bound come from such explicit trial states (its own construction), and are the orbitals explicit
   enough (closed-form, computable Coulomb integrals)? Rounding γ to poly bits must preserve admissibility — adapt your
   lattice interior-ball trick. Write the cleanest rigorous statement you can support, with every imported step located
   (section/equation/page), and an honest list of gaps. If it cannot be made rigorous, say exactly which step fails.
   Note the provenance caveat (model-generated, Lean formalization of the energy theorem only, not peer-reviewed).
B. `research/REFEREE_PREP.md`: a hostile-referee checklist for T's manuscript (theory/*.tex): for each section, the
   exact places where proofs in this literature usually go wrong (tightness/mass loss in attainment; weak-* vs weak
   topologies in duality; Fenchel–Moreau hypotheses; UCP for degenerate/ensemble ground states; analyticity set and
   connectedness; spin and pure-vs-ensemble in N = 1; branch selection; Dedekind hypotheses (p ∤ disc, monic);
   specialization ⇒ generic Galois group; the G5 witness constants). You will referee T's full manuscript next.
C. Resolve any remaining UNVERIFIED items you can (Hoffmann-Ostenhof 1977 mixed-state wording, Englisch–Englisch,
   Lammert theorem numbering), updating DOSSIER.md.
Final message: concise report, especially the verdict on A.
