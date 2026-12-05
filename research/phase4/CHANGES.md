# R’s manuscript changes

## Round 2

All seven findings in the first referee report are applied. The corrected pre-integration manuscript builds have 45 pages (paper) and 39 pages (theory). Both completed with LaTeX and BibTeX. The final logs have zero undefined references or citations, and the extracted PDFs contain the shell certificate and kinetic-gap bound. The full experiment manifest records 22 successful exits in 77.398 seconds.

| File | Change |
|---|---|
| `paper/intro.tex` | Credited Corso’s interacting spinless criterion, qualified the ball-shell result and explained the two-electron equality and residual $3\le N\le8$ range of that argument. |
| `paper/numerics.tex` | Rounded the certified interval outward, corrected the blob kernel and both panel descriptions, separated exact certificates from numerical comparisons and identified the orders plotted in the relative-error figure. Updated the full-run count and manifest reference. |
| `theory/uniqueness.tex` | Added connectedness to the maximum-principle hypotheses and distinguished Corso’s interacting criterion, noninteracting positivity result and potential class. |
| `theory/pure-fragments.tex` | Proved a computable lower bound for the positive kinetic gap and supplied rational brackets and a completeness argument for the first shells. Qualified the particle-number scope and identified the three-particle Englisch–Englisch precedent. |
| `theory/conclusion.tex` | Corrected the shared conclusion in both manuscripts to include the two-electron equality and the residual range below the first ball-shell witness. |
| `theory/CLAIMS.md` | Replaced conflicting theorem numbers with stable LaTeX labels, identified the imports for the shell certificate, and corrected the scope and evidence for fragment and lattice claims. |
| `experiments/purity_shells.py` | Derived angular and radial search limits from the spectral cutoff and made each exact symbolic product rank an assertion. |
| `experiments/run_all.sh` | Made both status messages count the scripts actually selected for the run. |
| `experiments/run_logs/full/purity_shells.log` | Added the full-run shell output, including all five asserted ranks through $\ell=6$. |
| `experiments/run_logs/full/timing.csv` | Replaced the 21-script manifest with the measured 22-script run, including the shell check. |
| `theory/main.pdf` | Rebuilt the theory manuscript from the corrected sources and verified its final references. |
| `paper/main.pdf` | Rebuilt the paper and checked the corrected interval and shell certificate in its extracted text. |
| `research/phase4/PRIORITY2.md` | Verified CLZ v2 at equation level and documented priority for the three-electron gap and even-electron kinetic equality, including the original-source access limit. |
| `research/phase4/CHANGES.md` | Recorded the Round 2 file inventory and validation results. |
| `design/P4_R_proposal.md` | Posted the Round 2 completion status at the top for Claude’s integration. |

## Round 3

The paper now includes Fisher transport and the particle-number classification as §§13–14. The mathematical core includes them as §§12–13. Clean LaTeX and BibTeX builds produced 58 and 52 pages, respectively. Both final logs have zero undefined references, undefined citations, duplicate labels or overfull boxes. All 56 numbered ledger entries resolve in each build. All eight added bibliography entries are cited in both manuscripts.

| File | Change |
|---|---|
| `paper/main.tex` | Included both accepted sections before the numerical section, dated the revision 5 December and reflowed the author credit to fit the page. |
| `paper/abstract.tex` | Stated the attained Fisher–Coulomb minimum and the particle-number classification on the full density domain. |
| `paper/intro.tex` | Displayed all three variational forms with their attainment conditions. Updated the results, priority table, rank question and dimer reference. |
| `paper/numerics.tex` | Reflowed the results-file reference so the numerical methods paragraph fits the page. |
| `theory/main.tex` | Included the two accepted sections before the conclusion and applied the same abstract changes as in the paper. |
| `theory/phase4/transport.tex` | Applied the two referee wordings from T’s guide in the proofs of the boson corollary and the spatial-component rank theorem. |
| `theory/pure-fragments.tex` | Connected the ball construction to the full classification. Credited Levy and Lieb, Penz–van Leeuwen including the three-spinless-particle deduction, and the Smith and Altunbulak–Klyachko kinetic corollary. Identified the scope of Lieb’s kinetic remark. |
| `theory/conclusion.tex` | Updated the main theorem and proof, the dissociation classification, the remaining rank and marginal questions, and the transport antecedents. |
| `theory/CLAIMS.md` | Added all 11 accepted results, updated the main theorem and dissociation entry, and recorded the prior pairing theorems. |
| `research/refs.bib` | Added eight references after checking existing keys and identifiers, covering Levy, Smith, Altunbulak–Klyachko, Rousset, Delle Site and colleagues, Furche, Di Marino and colleagues, and Chen–Long–Zhang v2. |
| `paper/main.pdf` | Rebuilt and verified the integrated paper, its status table and the resolution of its theorem and bibliography references. |
| `theory/main.pdf` | Rebuilt and verified the integrated mathematical core and its theorem and bibliography references. |
| `research/phase4/CHANGES.md` | Added the Round 3 inventory and build checks while preserving the Round 2 record. |
| `design/P4_R_proposal.md` | Recorded completion and verification at the top of the proposal. |
