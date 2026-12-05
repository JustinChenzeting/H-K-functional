# Whole-manuscript QA · phase 4

**Build and regression checks passed.** The paper rebuilt to 80 pages and the theory manuscript to 72. All 22 experiment scripts and all four transport tests passed. The main numerical constants and strictness thresholds agree with the theorem statements. The findings below concern the scope of summary sentences, missing ledger entries, a figure caption and bibliography metadata.

## Findings in severity order

1. **Medium — the abstract leaves the coupling of the fragment estimate ambiguous.** In `paper/abstract.tex:7` and `theory/main.tex:29`, “its value” follows a claim about the exchange correction at every coupling. The fragment estimate that follows is for the unit-coupling ensemble functional. The interfragment Coulomb contribution scales with λ if the coupling is retained. Name the subject explicitly: “For compact fragments at unit coupling, the ensemble functional …”. Also make clear in `theory/conclusion.tex:33` that the sub-unit-charge identity with the sum of von Weizsäcker energies is for the decoupled value; the finite-separation search lies in the displayed interval. Sources: `theory/fragment.tex:49`, `theory/fragment.tex:110`, `theory/fragment.tex:119`.

2. **Medium — the opening sentence suggests attainment for all external potentials.** `paper/intro.tex:2` says the energy “is obtained by minimizing.” On the stated potential class an infimum can fail to be attained; the one-electron free Hamiltonian is an example. Use “is the infimum” or state the ground-state hypothesis there. The boxed discussion already gives the correct condition at `paper/intro.tex:31`; the theorem is explicit at `theory/duality.tex:7`.

3. **Medium — the dimer figure caption extends an interior observation to the endpoints.** `paper/numerics.tex:9` says the functional never collides with another root. At either endpoint, the sextic has the factor (Y−U)² and the remaining factor is strictly positive on the real axis; the physical root is double. The plotted statistic is the distance to the next *distinct* real root, and the grid stops at |d| = 0.999999. Qualify the caption by the sampled range. Sources: `theory/dimer.tex:61`–64, `experiments/dimer_grid.py:232`, `experiments/RESULTS.md:59`.

4. **Medium — five numbered phase-4 results lack a result label in the ledger’s first column.** Under the “Numbered results” heading at `theory/CLAIMS.md:5`, all 14 theorem environments have a row, but only 21 of the 26 numbered results across the four environment types do. The uncovered labels are:

   | Source | Label | Current ledger treatment |
   |---|---|---|
   | `theory/phase4/strong.tex:52` | `lem:strong-separation` | Dependency at `theory/CLAIMS.md:67` |
   | `theory/phase4/strong.tex:213` | `cor:strong-gaussian` | Result paraphrased at `theory/CLAIMS.md:67`; label absent |
   | `theory/phase4/strong.tex:226` | `cor:strong-transfer` | Dependency at `theory/CLAIMS.md:71` |
   | `theory/phase4/strict.tex:26` | `lem:strict-mix` | Dependency at `theory/CLAIMS.md:70` |
   | `theory/phase4/strict.tex:52` | `lem:strict-lines` | Dependency at `theory/CLAIMS.md:70` |

   The existing grouped-row format would accommodate these labels and their grades. In the reverse direction, **all 71 distinct labels cited anywhere in the ledger exist in TeX and resolve in both freshly compiled auxiliary files**.

5. **Low — the coupling domain disappears in two ledger rows.** `theory/CLAIMS.md:68` and `theory/CLAIMS.md:69` say “all … λ.” Use λ ≥ 0 in both. The theorem and the concluding conjecture already have this restriction at `theory/phase4/extensive.tex:15` and `theory/conclusion.tex:72`. The abstracts’ phrase “coupling strength … of the repulsion” conveys the sign physically; an explicit λ ≥ 0 would align the notation with `paper/intro.tex:15`.

6. **Low — BibTeX metadata.** Both fresh BibTeX runs warn about an empty publisher for the book chapter at `research/refs.bib:685`. The citation resolves in both manuscripts. The paper also emits three harmless float-placement notices changing h to ht; the relevant figure declarations are in `paper/numerics.tex:6`–30.

## Checks and evidence

| Check | Result and source anchors |
|---|---|
| Full experiment suite | **22/22 passed**, exit 0, 66.809 s. Ran the full manifest at `experiments/run_all.sh:36`–42. This matches the count at `paper/numerics.tex:40`. |
| Separate transport suite | **4/4 passed**, exit 0, 0.619 s, including the coincidence, node-alignment and compression checks in `experiments/phase4/test_transport.py:5`. |
| Two clean builds | Ran `latexmk -C main.tex` then `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` independently from source-only copies of both manuscripts. Final logs: **0 undefined references, 0 undefined citations, 0 multiply defined labels, 0 overfull boxes of any size**. The original manuscript sources and bibliography were byte-identical to the audited snapshot at completion. Entry points: `paper/main.tex:41`–51 and `theory/main.tex:50`–59. |
| Pagination | Cross-checked auxiliary/contents entries against headings on the rendered pages. The seven phase-4 sections begin on paper pp. **42, 47, 54, 59, 61, 65, 68** and theory pp. **38, 43, 49, 55, 57, 61, 64**, in the input order above. The shared `th:main` at `theory/conclusion.tex:1` is paper Theorem **21.1**, p. **74**, and theory Theorem **19.1**, p. **68**. |
| Full-diagonal constants and rank | `theory/phase4/representability.tex:26`–39 gives C₂ = 0, C₃ = C₄ = 2/3 and C_N ≤ K/2 < 23. Lines 42–61 give rank ≤ 4096 at the stated lift cost; this is compatible with the unbounded error of exact minimization at any fixed rank, `theory/phase4/classification.tex:319`–323. The abstract, `paper/intro.tex:45`–52, status table at `paper/intro.tex:129` and `theory/conclusion.tex:21`–25 preserve the distinction. |
| Strong coupling and extensivity | `theory/phase4/strong.tex:13`–28 gives A₁ = A₂ = 0 and, for N ≥ 3, A_N = 64(4π/3)^(2/3) N³ L³ (J_N + C_N L), L = N(N−1)/2, J_N = (3√N+6)²+13. The transfer statement is at fixed N,n and diverging scale (`theory/phase4/strong.tex:226`–233); `paper/intro.tex:53`–60 and `theory/conclusion.tex:4`–8 retain those qualifiers. The universal extensive estimate remains graded conjectural at `theory/conclusion.tex:67`–77. |
| Strictness, spin and HK1 | `theory/phase4/strict.tex:8`–23 requires a connected open region of mass **strictly greater than 2** with locally integrable 1/n; continuity plus connected positivity is the stated sufficient special case. The component-mass equivalence requires **continuous n and λ = 0**, and the two-component counterexample is existential at each λ > 0 (`theory/phase4/strict.tex:187`–197). These agree with `paper/intro.tex:70`–77 and `theory/conclusion.tex:9`–13. The ensemble/pure classification is across the whole density domain (`theory/phase4/classification.tex:25`–33). For HK1 the mixed class uses **p > 2**, locally bounded b and locally Lipschitz f, with one representing potential in that class and competitors in X* (`theory/phase4/hk1-gauge.tex:4`–12; `paper/intro.tex:90`–96). |
