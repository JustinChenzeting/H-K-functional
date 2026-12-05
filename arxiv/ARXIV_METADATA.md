# arXiv submission metadata

**Title:** The universal functional of the second Hohenberg--Kohn theorem: Fisher transport with exchange, the exchange gap, and obstructions to simpler forms

**Authors:** Justin Chen (Cornell University)

**Abstract** (1713 characters; arXiv limit 1920):

We study the universal functional of the second Hohenberg-Kohn theorem for spin-1/2 Coulomb electrons. Building on the Levy-Lieb constrained search and Lieb's convex duality, which we review with complete proofs, we show that the ensemble functional is an attained minimum of Fisher kinetic energy plus Coulomb repulsion over spatial probabilities satisfying one explicit exchange constraint. Dropping the constraint leaves a convex bosonic Fisher transport B, so F = B + Δ with an exchange gap Δ ≥ 0, which we show is bounded at every coupling strength λ. Δ is extensive at the Thomas-Fermi scale for broad classes of densities (bounded local contrast, Gaussian-type profiles, and atom-shaped profiles at the sharp order Z^{7/3}). For every density, Δ ≤ C(∫n^{5/3} + min{λ, ||w*n||_∞, k N^{4/7} log^2(eN)} ∫n^{4/3}) with k = (∫n^{5/3}/N)^{1/2}, hence Δ ≤ C N^{4/7} log^2(eN) ∫n^{5/3}. We reduce the sharp bound Δ ≤ C(∫n^{5/3} + T_W[n]) for every density, with the same constant, to one explicit selection inequality in a confining trap, which we prove at zero coupling and in classes of traps at small and at large coupling; in general it remains open. We also establish obstructions to simpler forms: for two electrons every sum of fixed integrals of local density derivatives at boundedly many points has relative error at least one; the pure and ensemble functionals agree for N ≤ 2 and differ unboundedly for every N ≥ 3; the two-site Hubbard functional is the least root of a sextic with Galois group S_6; and polynomial-time evaluation would give classical certificates for QMA-hard lattice problems. Every statement is graded as proved here, known (reproved for completeness), imported, numerical, or conjectural.

**Comments:** 171 pages, 7 figures. Ancillary files contain the scripts and data for the numerical sections. Prepared with substantial AI assistance (see Acknowledgements); not peer reviewed.

**Primary category:** math-ph (cross-lists automatically to math.MP)
**Cross-lists:** physics.chem-ph, quant-ph
**MSC classes:** 81V55 (primary); 81Q10, 49J40, 35Q40
**License:** your choice (arXiv default non-exclusive license is the usual choice)

## Upload
- Source: `arxiv_source.tar.gz` (single `main.tex` with the bibliography inlined, `figs/`, `anc/`). Builds with pdflatex alone, no BibTeX run needed. Tested from a clean extraction: 170 pages, no undefined references.
- `anc/` holds the ancillary scripts and data; arXiv lists them under "Ancillary files".
- First-time submitters to math-ph may need an endorsement from an established arXiv author.
