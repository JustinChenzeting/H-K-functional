# Round 22 referee report — local refresh at the one-electron radius

**Verdict — accept all three results as written [Proved here].** The occupancy example uses near-minimizers with absolute energy excess \(O(k^{-4})\) at \(\lambda=k\). Its obstruction applies to every repair preserving the specified cell counts. The exterior example gives an increasing cost per refreshed particle for one specified independent redraw. Both conclusions have the stated method-level scope.

**Local marking (lines 11–32).** Ball inclusion gives \(\operatorname{Lip}(R)\le1\). On the transition shell \(d_i\le2\alpha R_i\), where \(R_i=R(x_i)\), the quotient rule gives
\[
 |\nabla_X(d_i/(\alpha R_i))|
 \le \sqrt2/(\alpha R_i)+2/R_i
 \le (\sqrt2+2)/(\alpha R_i).
\]
The angle is constant off the shell. Local Lipschitz regularity suffices since \(R>0\) on compact sets and \(\int nR^{-2}\le CI\) controls the global gradient integral. The sine/cosine square-root weights have unit norm, so summing over mark strings cancels the cross terms even for shared positional derivatives. The marking cost is at most \(C\alpha^{-2}I\). Every unmarked particle has \(d_i\ge\alpha R_i\), and restricting its eligible neighbors can only increase their nearest distance. This gives the same upper bound on retained contact.

**Occupancy and near-minimality (lines 34–110).** For a bump \(a f_r\), the contributions to \(T_W,I,P_4\) scale as \(a/r^2,\ a^{5/3}/r^2,\ a^{4/3}/r\), respectively. The central bump of mass \(s^2\) therefore contributes orders \(1,s^{4/3},s^{5/3}\). The \(k\) diffuse bumps contribute orders \(k/L^2,k/L^2,k/L\). By disjointness, the sum of their one-body kinetic costs equals the branch-averaged product kinetic energy. Convexity and the marginal lower bound then force \(D(P_k)=T_W[n_k]\) exactly.

On the rare branch the unconditional pair cost is at most \(Cpk^2/s=Cks=Ck^{-5}\). On the diffuse branch distinct balls are separated by at least \(A-2L\), giving \(Ck^2/(A-2L)=O(k^{-8})\). Repulsion is nonnegative, so \(B^k[n_k]\ge T_W[n_k]\) and the excess is between zero and \(kU(P_k)=O(k^{-4})\). Separately, the diffuse Hartree self-energies sum to at least \(ck/L\), giving \(U(P_k)\le H[n_k]\) for large \(k\). Thus the field lemma bounds the mean centered field energy by \(CP_4=O(k^{-1})\).

For central \(x\), \(R(x)\le A+L+s\). Any admissible cell ball containing \(x\) has diameter at most \(2R(x)/3<A-L-s\) for large \(k\). Every cell occupied by the all-central row therefore misses all diffuse supports. Exact output density gives zero expected count off the support, hence zero such count almost surely, including on this rare branch. The same argument uses \(\beta(A+L+s)<A-L-s\) for any fixed \(\beta<1\). Packing the disjoint \(d_i/2\) balls in \(B(0,2s)\) gives \(\sum d_i^3\le Cs^3\). Jensen applied to \(u^{-2/3}\) gives contact at least \(ck^{5/3}/s^2\) on the branch and \(ck^{2/3}\) after multiplication by \(p\). The unrestricted repair on these very densities costs \(O(k^{-3})\), since \(V=O(k^{-2})\) and \(P_4=O(k^{-1})\).

**Exterior covariance (lines 112–196).** The spectator ensures \(1\le R\le3\) throughout the central ball, while the central separation is at most \(2\varepsilon\le\alpha R\). The added mark covers both particles with probability one on the rare branch and its angle changes only where \(n=0\). Convolution with the probability bump preserves the bound \(\|w*q\|_\infty\le\|w*f_{b/4}\|_\infty\). The two replacement draws restore exactly the aggregate central marginal \(2p q\).

Conditional on that branch, radiality and separation give original central–remote energy \(2M/(D+b)\). After redraw it is \(M[(D-b)^{-1}+(D+b)^{-1}]\). The spectator contribution is unchanged by independence. The original central pair costs \(C_f/\varepsilon\), and the refreshed pair costs at most \(\|w*q\|_\infty\). Thus for fixed \(\varepsilon\) the total increment divided by \(m=2p\) is
\[
 \frac M2\big[(D-b)^{-1}-(D+b)^{-1}\big]+O_\varepsilon(1).
\]
The coefficient is positive. The absolute increment is only \(O_\varepsilon(M^{-3})\). Conditioning on the common translation bounds the unrecovered kinetic cost by \(Cp/\varepsilon^2\). The spectator supplies a fixed positive Hartree lower bound, and the two branches give \(U(P)=O_\varepsilon(M^{-2})\). At \(\lambda=M\) the excess is therefore \(O_\varepsilon(M^{-1})\). The divergence tests the per-particle price of erasing the exterior correlation. The arbitrary-density gap conjecture and the effect of exact minimality both remain open, as stated.
