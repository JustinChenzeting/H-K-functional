# Round 8 manuscript changes

5 December 2026

| File | Change |
|---|---|
| theory/phase4/hk1-gauge.tex | Credited the atomic and molecular Coulomb substitutions. Derived the overlap with Koch–Tataru for the pure gauge and, for $N\ge2$, throughout $p\ge 3N/(N+1)$ within the stated $p>2$ range. Gave separate journal and preprint locators for Garrigue’s estimate and Lewin’s HVZ theorem. Explained how HK1 holds for the isolated logarithmic pole on a connected set of full measure, even though the pole lies outside the mixed coefficient class. |
| paper/main.tex and theory/main.tex | Included the full-diagonal and mixed-potential sections immediately after the classification section in both manuscripts. The paper uses a page-breaking status table with repeated column headings. |
| paper/abstract.tex and the abstract in theory/main.tex | Added the convex transport bounds and incorporated the all-$N$ mixed potential criterion into the uniqueness sentence. Both abstracts have the same text. |
| paper/intro.tex | Added a main-results item on the two attained transport minima and expanded the uniqueness item to cover a rough competitor. The two new status rows identify the qualitative lift and continuation precedents and specify the quantitative conclusions. |
| theory/uniqueness.tex | Linked the earlier uniqueness proof to the mixed theorem and distinguished Garrigue II’s preprint corollary numbering from the journal numbering. |
| theory/conclusion.tex | Included the full-diagonal cost and rank bounds, convexity in the spatial probability, and mixed-potential uniqueness. Recorded the open optimal coefficient and distinguished the rank needed for a bounded-cost lift from the rank needed for energy minimization. Full-dual interacting HK1 at $N\ge3$ remains open. |
| theory/CLAIMS.md | Added the three theorem rows and boxed input A14 for the fractional Carleman estimate. Updated the dependencies of the concluding theorem. |
| design/P4_T_proposal.md | Recorded the completed integration and verification under Status. |

## Build verification

Both production PDFs were rebuilt with latexmk. The logs have zero undefined references, zero undefined citations, and no multiply defined labels. All 34 cited keys in each auxiliary file have corresponding bibliography entries. BibTeX reports a missing publisher field for Regbaoui (2001).

| PDF | Pages | Full-diagonal bounds and lift | Mixed-potential HK1 |
|---|---:|---|---|
| paper/main.pdf | 67 | Theorems 15.1–15.2, p. 53 | Theorem 16.1, p. 58 |
| theory/main.pdf | 61 | Theorems 14.1–14.2, p. 50 | Theorem 15.1, p. 55 |
