# Design: The Universal Hohenberg–Kohn Functional — Exact Form, Complete Proofs, and the Limits of Closed Forms

Owner/designer/monitor: Claude (Opus 5.5). Workers: 3 Codex agents (gpt-6.2-astra, xhigh):
**R = Researcher**, **T = Theorist**, **X = Experimenter**. Date: 2026-12-04.

## 1. Intent

The user asked for "the universal functional form in the 2nd Hohenberg–Kohn theorem" with a complete proof, at
the highest level of rigor. HK2 says E_0[v] = min_n { F[n] + ∫ v n }, with F universal (independent of v).

**What we know going in (verified):**
- The exact F *does* have an exact, explicit *variational* form: Levy–Lieb constrained search
  F_LL[n] = min_{Ψ ↦ n} ⟨Ψ|T+W|Ψ⟩ and Lieb's convex functional F_L[n] = min_{Γ ↦ n} Tr[(T+W)Γ] = sup_v (E[v] − ∫vn)
  (Lieb 1983). This is *the* exact universal form; everything else is approximation.
- A closed formula in n alone that is efficiently computable is ruled out under standard complexity assumptions:
  Schuch & Verstraete (Nature Phys. 5, 732 (2009), arXiv:0712.0483) — an efficient universal functional would put
  QMA-complete problems in NP.
- **New probe (done by Claude, 2026-12-04):** for the asymmetric two-site Hubbard model (2 electrons, singlet),
  the exact F(d), d = (n1−n2)/2, is a root of an explicit sextic P(F; U, t, d) (resultant elimination; verified to
  1e-15 against constrained search and Legendre transform at U=t=1, d=1/3). sympy reports Galois group **S6** at
  5 rational specializations ⇒ **not solvable ⇒ the exact functional of even the simplest interacting model is not
  expressible in radicals.** Prior art for this claim unknown — R must check.

So the honest, strongest deliverable is not a mythical closed formula, but a theorem-level answer:
**(i)** the exact universal functional and every property needed for HK1/HK2, proved completely; **(ii)** exact
closed forms where they exist (N = 1: von Weizsäcker; two-site: algebraic of degree 6); **(iii)** a trilogy of
no-go theorems that explain why no general closed form exists — algebraic (Galois, unconditional), structural
(no Hartree+local form, unconditional), computational (QMA, conditional) — each with complete proof or with
imported results stated exactly and cited exactly.

## 2. Goals / non-goals / anti-goals

Goals
- G1. Main Theorem (exact form): for N electrons in R^3, Coulomb interaction, densities in
  I_N = {n ≥ 0, √n ∈ H^1(R^3), ∫n = N}: F_L = ensemble constrained search (minimum attained) = Legendre–Fenchel
  sup over v ∈ L^{3/2}+L^∞; HK2 variational principle with minimizers = ground-state densities; convexity,
  weak lower semicontinuity, universality; F_LL vs F_L relation; N-representability (Harriman/Lieb).
- G2. HK1 with complete proof for molecular Coulomb potentials (via real analyticity of eigenfunctions off the
  coalescence set + connectedness of the complement of a codimension-3 set); general L^p potentials via Garrigue's
  strong UCP (imported, stated exactly).
- G3. Exact closed form N = 1: F_L = F_LL = T_W = ∫|∇√n|^2 (in units ħ = 2m = 1, or state convention), full proof.
- G4. Two-site exact functional: explicit sextic, branch-selection rule (which root is F) with proof, limits
  (U→0, U→∞, d→0, |d|→1), and the **S6 Galois theorem with a rigorous checkable certificate**
  (Frobenius/Dedekind cycle types mod p giving a 5-cycle and a transposition + Jordan's theorem; plus
  Hilbert-specialization argument that the generic group over Q(U,t,d) is S6).
- G5. Structural no-go: no functional of the form J[n] + ∫ f(n, ∇n, …, ∇^k n) (and the strongest generalization T can
  prove, e.g. local + any fixed bilinear two-point kernel) equals F_L or F_LL on N = 2 Coulomb densities in R^3.
  Mechanism: disjoint-support additivity of local terms vs the exact functional's dependence on where fractional
  charge sits (self-interaction / fractional-charge argument), with explicit error bounds.
- G6. Computational no-go: precise statement of Schuch–Verstraete (which functional — charge vs spin-density,
  which lattice model, which precision), with proof of the reduction "efficient F ⇒ QMA ⊆ NP" and exactly cited
  imported hardness results.
- G7. Numerical verification of every quantitative claim (X), reproducible scripts.
- G8. Final artifact: LaTeX paper (PDF) + a published page with the form and proofs.

Non-goals
- Inventing a new approximate functional (B3LYP-style). Not asked; not "the" functional.
- Re-proving deep imported analysis (Garrigue's Carleman estimates, Kitaev QMA-completeness). Import, state exactly,
  cite exactly, mark as imported.

Anti-goals (would make this a failure even if it "works")
- Claiming a closed-form exact functional exists, or overstating novelty. Every claim graded:
  [Proved here] / [Imported: exact citation] / [Numerical evidence only] / [Conjecture].
- Hand-waving at the hard steps (existence of minimizers, lower semicontinuity, branch selection, separated-pieces
  limits). Those are exactly where rigor must be complete.
- Fabricated citations. R verifies every reference (arXiv id / DOI) against the source.

## 3. Approaches considered

A. **Chase an explicit closed-form F[n]** (ansatz search, symbolic regression, etc.). Rejected: contradicted by
   QMA-hardness and now by the S6 result; would produce an approximation dressed up as exact.
B. **Survey only** (restate Lieb 1983 + references). Rejected: not a complete proof, no new content.
C. **(Chosen)** Exact variational form with complete proofs + exact solvable cases + three no-go theorems
   (algebraic/structural/computational), numerically verified. This answers "what is the universal form" as fully
   as mathematics currently allows, and adds genuinely new results (G4, likely G5 in this generality).

User delegated the "how" to Claude; C is Claude's call.

## 4. Division of labour (files are the shared bus; each agent writes only in its own folder)

- R → `research/`: `DOSSIER.md` (exact statements + hypotheses + verified citations for every imported result),
  `PRIOR_ART.md` (novelty verdicts for G4, G5 and any other "new" claim, with search log), `refs.bib`.
- T → `theory/`: `main.tex` (+ section files) with full proofs; `CLAIMS.md` ledger (each theorem, status tag,
  dependencies, what X must check numerically).
- X → `experiments/`: scripts + `RESULTS.md` (every number, how produced, tolerance), certificates
  (`galois_certificate.txt`), figures. Python: `.venv/bin/python` (numpy, scipy, sympy, mpmath, matplotlib).
  No network.
- Claude → `design/` (this file, monitoring notes), `paper/` (integration), final artifact. Claude reviews every proof
  and re-runs every key computation before accepting it.

## 5. Phases

1. Parallel first pass (R dossier, T proofs of G1–G5 draft, X verification suite).
2. Claude review; cross-feed (R's exact statements → T; X's results → T; T's claims → X).
3. Adversarial referee pass (R re-tasked as hostile referee of `theory/main.tex`), fixes.
4. Integration into `paper/`, compile PDF, publish artifact.

## 6. Conventions (fixed now so pieces fit)

- Units: Hartree atomic units, T = −½ Σ Δ_i, W = Σ_{i<j} 1/|x_i − x_j|. Then T_W[n] = ½∫|∇√n|^2 = ⅛∫|∇n|^2/n.
- Spin: spin-½ fermions; densities are total (spin-summed) unless stated.
- Spaces: X = L^1 ∩ L^3 (densities), X* = L^{3/2} + L^∞ (potentials), I_N as above.
- Hubbard dimer: H = −t Σ_σ (c†_{1σ}c_{2σ} + h.c.) + U Σ_i n_{i↑}n_{i↓} + Σ_i v_i n_i, t > 0, U ≥ 0, N = 2,
  Δv = v1 − v2, d = (n1 − n2)/2 ∈ [−1, 1], E(Δv) = min_d [F(d) + Δv·d] (with v1 + v2 = 0).
  Singlet basis {|↑↓,0⟩, |0,↑↓⟩, |S⟩}: H = [[U+Δv, 0, −√2t], [0, U−Δv, −√2t], [−√2t, −√2t, 0]].
  Constrained search: F(d) = min_{s∈[|d|,1]} { U s − 2t √(1−s) (√(s+d) + √(s−d)) }.
  Sextic: see `design/dimer_sextic.txt`.
