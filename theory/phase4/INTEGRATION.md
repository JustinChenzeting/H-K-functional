# Phase 4 manuscript integration

## Section inputs

In both `paper/main.tex` and `theory/main.tex`, insert these lines immediately after the line with `\label{sec:complexity}\input{complexity}`. This puts both sections before numerics in the paper and before the conclusion in the mathematical core. Both input files supply their own section headings. The earlier numbered sections keep their numbers.

```latex
\input{phase4/transport}
\input{phase4/classification}
```

## Introduction

### The form

Replace the entire paragraph beginning `\paragraph{The form.}` in the paper introduction, through the line before `\paragraph{Main results.}`, with the following.

```latex
\paragraph{The form.} Fix $N$ spin-$\tfrac12$ electrons in $\R^3$ with
Coulomb repulsion, and write $I_N=\{n\ge0:\sqrt n\in H^1(\R^3),\ \int n=N\}$.
For every $n\in I_N$,
\[
 \boxed{\begin{aligned}
 \FL[n]&=\min_{\Gamma\mapsto n}\Tr[(T+W)\Gamma]
       =\sup_{v\in L^{3/2}+L^\infty}\left(E_N(v)-\int vn\right)\\
       &=\min_{\substack{\sum_j a_jm_{Q_j}=n\\Q_j\in\mathcal A_{k_j}}}
          \sum_j a_j\left(\tfrac12\int|\nabla\sqrt{Q_j}|^2+\int WQ_j\right).
 \end{aligned}}
\]
Here $a_j\ge0$ sum to one and $m_Q$ is the sum of the $N$ one-coordinate
marginals of a normalized spatial probability density $Q$. In a sector
with $k$ up spins, $\mathcal A_k$ requires $\sqrt Q\in H^1$ and invariance
under the even elements of $S_k\times S_{N-k}$. If this group contains
an odd transposition $\tau$, it also requires $Q(X)Q(\tau X)=0$ almost
everywhere. Both minima are attained, allowing countable mixtures. The
potential supremum is attained exactly when some potential in this class
has $n$ as an ensemble ground density. The energy principle is
$E_N(v)=\inf_{n\in I_N}(\FL[n]+\int vn)$, with attainment exactly when
$H_N(v)$ has a ground state. The functional is convex, lower semicontinuous
and the closed convex envelope of the pure-state search $\FLL$.
At one electron it equals $\TW$ (Theorems~\ref{th:hk2}, \ref{th:dual},
\ref{th:exactkin} and~\ref{th:fx-ensemble}).
```

### Main results

Replace the first item of the main-results enumeration (pure and ensemble functionals) with the following two items. The next existing item starts with potential uniqueness.

```latex
\item \emph{Fisher transport with exchange.}
The last minimum uses spatial probabilities and an explicit exchange
constraint. For two electrons the spin singlet reduces it to one symmetric
pair probability. At every fixed $N\ge3$, dropping the exchange constraint
gives an unbounded energy error. Even the collection of all proper labeled
marginals cannot decide exchange admissibility of an individual component
(Section~\ref{sec:fisher-exchange}).
\item \emph{Pure and ensemble functionals.}
As functionals on $I_N$, $\FLL=\FL$ exactly for $N=1,2$. For every fixed
$N\ge3$ their difference is unbounded on compactly supported densities and
$\FLL$ is nonconvex. At odd $N\ge3$ the kinetic energy already separates
the searches. At even $N$ a pure singlet can reproduce the full spin-summed
spatial one-particle matrix of any ensemble. For even $N\ge4$, Coulomb
repulsion separates the searches by penalizing double occupation of a small
fragment (Theorems~\ref{th:class-odd}--\ref{th:class-even}).
The finite convex envelope in Corollary~\ref{cor:finiteconvex} gives
nonconvexity from the strict gap. By Theorem~\ref{th:gaptransfer}, the pure
and ensemble dissociation limits agree for all compact fragment data
exactly at $N=1,2$.
```

Replace the algebraic subitem that currently says “This is item~4” with a stable reference.

```latex
\item \emph{Algebraic.} The Hubbard-dimer obstruction is Theorem~\ref{th:galois}.
```

### Status table and scope

Replace the status-table row about the infinitely many shell fillings with these rows. The cited sections give the full references for Rousset, Delle Site and colleagues, Furche, and Smith.

```latex
Fisher transport with exchange (\S\ref{sec:fisher-exchange})
 & Proved here & Rousset uses positive nodal regions. Delle Site and
 colleagues use a fixed-node Fisher search. The explicit exchange test
 combined with the prescribed-density ensemble search may be original. \\
Two-electron pair probability & Proved here & Furche gives the pair kinetic
 functional. Cotar, Friesecke and Kl\"uppelberg use the singlet lift.\
 \cite{CotarFrieseckeKlueppelberg2013} \\
Pure versus ensemble at fixed $N$ (\S\ref{sec:fx-classification})
 & Proved here & Lieb asserted nonconvexity for $N>2$. Penz and van Leeuwen
 identified a gap in the degeneracy argument. Our witnesses give unbounded
 continuum Coulomb gaps for every $N\ge3$.\
 \cite{Lieb1983,PenzVanLeeuwen2021} \\
Even-$N$ kinetic equality & Proved here & Smith (1966) established pure
 representability for paired occupations. Here that construction preserves
 the spin-summed spatial matrix. \\
```

Replace the last scope item about the open range below nine with the following.

```latex
\item At fixed $N\ge3$, any fixed ensemble rank bound incurs unbounded
 worst-case error over $I_N$ (Corollary~\ref{cor:class-rank}).
 Whether some individual density requires infinite rank for exact attainment
 remains open here. The result on proper marginals concerns the exchange
 test on one component (Theorem~\ref{th:fx-propermarginals}).
```

## Abstracts in both builds

Apply both substitutions in `paper/abstract.tex` and in the inline abstract of `theory/main.tex`. Replace the opening sentence with this sentence.

```latex
For spin-$\tfrac12$ Coulomb electrons at every admissible density, the
ensemble constrained minimum equals the potential supremum and an attained
minimum of Fisher kinetic energy plus Coulomb repulsion over spatial
probabilities satisfying an explicit exchange constraint.
```

Replace the entire sentence beginning “The pure-state functional differs” with this sentence.

```latex
The pure and ensemble functionals agree on all densities for $N=1,2$,
and their gap is unbounded on compactly supported densities for every
fixed $N\ge3$, which also settles when their dissociation limits agree
for all fragment data.
```

## Conclusion and open questions

In the shared `theory/conclusion.tex` theorem, keep its heading and label. Replace its opening through “both equal `\TW`” with the following. Resume at the existing potential-uniqueness sentence beginning “For `$N\le2$`”.

```latex
For spin-$\tfrac12$ Coulomb electrons at fixed $N$, the three equal
expressions in \eqref{eq:class-main} give the universal ensemble
functional on $I_N$. Both constrained minima are attained. The pure
minimum gives the same ground-energy infimum for every external potential,
and its closed convex envelope is $\FL$. The pure and ensemble functionals
agree on $I_N$ exactly for $N=1,2$, and both equal $\TW$ at one electron.
For every $N\ge3$ the pure functional is nonconvex and the gap is
unbounded on compactly supported densities.
```

In the fragment paragraph, replace the sentence beginning “It agrees with the ensemble limit” with the following.

```latex
The pure and ensemble limits agree for every choice of compact fragment
data precisely when $N=1,2$. For every fixed $N\ge3$ the supremum of
their difference over two-fragment data is infinite
(Theorem~\ref{th:gaptransfer}).
```

Replace the first sentence of the theorem proof, up to the next sentence beginning “The fragment statements”, with these sentences.

```latex
Theorems~\ref{th:attain}, \ref{th:hk2}, \ref{th:dual} and
\ref{th:fx-ensemble} give the three variational forms and the energy
principle. Theorem~\ref{th:exactkin}, Corollary~\ref{cor:fx-bosons}
and Theorems~\ref{th:class-odd}--\ref{th:class-even} give the
particle-number classification. Strict separation and
Corollary~\ref{cor:finiteconvex} give nonconvexity. The uniqueness
statements follow from Theorems~\ref{th:hk1-two} and~\ref{th:qe}.
```

In “Open questions and scope”, replace the passage from “For `$N=2$`, the spin-and-ensemble norm” through “the same question as for their dissociation limits” with the following. The surrounding HK1, representability and complexity questions retain their stated scope.

```latex
Theorem~\ref{th:fx-propermarginals} determines what proper marginals
can reveal about a single spatial component. An exact search with a
different cost on lower-order spatial probabilities remains open.
At fixed $N\ge3$, Corollary~\ref{cor:class-rank} excludes a uniform
finite rank bound over all densities. Whether a particular density
forces every minimizing ensemble to have infinite rank also remains open.
```

## Claim ledger

In `theory/CLAIMS.md`, insert the following rows in the numbered-results table immediately before the existing `th:main` row. The labels match both LaTeX builds. Each grade concerns the proof in the manuscript.

```markdown
| `th:fx-ensemble` | The attained ensemble search equals countable Fisher–Coulomb transport with an explicit exchange constraint. Finite mixtures at the exact density give the same infimum. | [Proved here] | Spin-sector isometry, Sobolev truncation, `th:attain`, `cor:finiteconvex` | Proof |
| `cor:fx-bosons` | Bosons at every N and spin-½ electrons at N=1,2 admit single symmetric probability minimizers. Dropping exchange always gives the bosonic functional. | [Proved here] | `th:fx-ensemble`, `lem:ho`, `lem:compact`, singlet lift | Proof |
| `th:fx-pure` | Real and complex pure searches need respectively one or at most two joint position–spin probabilities. In spatial variables the same bounds apply per occupied spin sector. | [Proved here] | `th:fx-ensemble`, `th:harriman`, `th:attain` | Proof |
| `th:fx-gap` | At each fixed N≥3 a compressed Gaussian gives an unbounded error when exchange is removed. | [Proved here] | `cor:fx-bosons`, oscillator filling, Gaussian pair integral | Proof |
| `th:fx-rank` | A fixed cap on spatial components incurs unbounded error as N varies. One component per spin sector can already give unbounded error at N=9. | [Proved here] | `th:fx-pure`, `lem:ballshell`, `lem:products`, `th:open-shell-gap` | Proof |
| `th:fx-propermarginals` | All proper labeled spatial marginals together cannot decide exchange admissibility of one component in a sector with odd exchange. | [Proved here] | Alternating determinant of disjoint bumps with zero integral in each coordinate | Proof |
| `lem:class-shell` | A bounded potential on a 3D ball gives j≥1 simple levels below an isolated g-fold shell (g≥2) with independent orbital products. | [Proved here] | Weighted rooms and tubes, spectral approximation, finite-dimensional fixed point, room product measurements | Proof |
| `th:class-odd` | At every odd N≥3 the kinetic gap grows quadratically under compression and the Coulomb gap is unbounded. | [Proved here] | `lem:class-shell`, `th:attain`, pure valence rank ≤4, dilation | Proof |
| `th:class-pairs` | At even N every ensemble spatial one-particle matrix has a pure spin-singlet realization, so both kinetic minima agree. | [Proved here] | Paired determinants, systematic sampling of countably many orbital occupations | Proof |
| `th:class-even` | At each even N≥4 a two-fragment density gives a Coulomb gap growing at least linearly under compression. | [Proved here] | `lem:class-shell`, `th:class-pairs`, `lem:compact`, forced spectator double occupation | Proof |
| `cor:class-rank` | At each fixed N≥3, every fixed finite rank cap incurs unbounded worst-case Coulomb error over admissible densities. | [Proved here] | `th:class-odd`, `th:class-even`, `lem:compact`, trace-norm closure of the rank bound | Proof |
```

Replace the `th:main` row with the following.

```markdown
| `th:main` | Three variational forms give the same ensemble functional. Pure and ensemble functionals agree on the whole domain exactly at N=1,2. The fragment, uniqueness, algebraic and complexity statements retain their specified hypotheses. | [Proved here] | `th:attain`, `th:hk2`, `th:dual`, `th:fx-ensemble`, `cor:fx-bosons`, `th:class-odd`, `th:class-even`, `cor:finiteconvex`, `th:exactkin`, `th:hk1-two`, `th:qe`, `th:fragment`, `cor:firstorder`, `th:fragdual`, `cor:subunit`, `th:gaptransfer`, `th:sextic`, `th:galois`, `th:finiteorder`, `th:quantitative`, `th:complexity`, `th:continuumeval` | No additional test |
```

Replace the ledger’s “Retro” item 2 with the following.

```markdown
2. **Dissociation.** Integer chords describe charge relaxation. For prescribed compact fragments the pure limit equals the decoupled pure minimum. The two limits agree for all fragment data exactly at N=1,2. For each N≥3 their difference over two-fragment data is unbounded by `th:gaptransfer`, `th:class-odd` and `th:class-even`.
```

## Referee wording in the accepted transport section

In the proof of the boson corollary, replace the full sentence beginning “The norm inequality of Lemma” and ending “by the corresponding mean” with the following.

```latex
The Hoffmann--Ostenhof bound (Lemma~\ref{lem:ho}) uses the Hilbert-norm
inequality, which bounds the Dirichlet integral of $\sqrt P$ by the
corresponding mean.
```

In the proof of the spatial-component rank theorem, insert the following sentence immediately before “Each real ground vector in a fixed spin sector”.

```latex
By Theorem~\ref{th:fx-ensemble}, each spatial component $Q_j$ lifts to
a normalized real amplitude in its prescribed spin sector, with the same
kinetic energy and summed marginal.
```

## Cross-reference from the earlier ball construction

At the end of the “Relation to earlier work” paragraph in `theory/pure-fragments.tex`, replace the sentence beginning “Among the particle numbers below nine” with the following.

```latex
The prescribed shells and the small-fragment construction in
Section~\ref{sec:fx-classification} extend the Coulomb separation to every
$N\ge3$, including the particle numbers below the first ball witness.
```
