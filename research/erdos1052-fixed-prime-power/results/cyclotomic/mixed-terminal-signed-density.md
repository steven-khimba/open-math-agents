# Signed terminal windows with early nonleaves

Use the fully frozen [open-cut expansion](open-cut-weighted-grid.md) of an infinite exact ordinary supplier forest. Its living parameters are the cut gain valuation sum \(S\), charge \(W\), terminal prime product \(P_F\), and least future span \(h\). Write the rational total gain as \(A/B\) and \(Bq^W=2^\nu D\), with \(D\) odd. For each cut root \(a\), let \(b_a\) be the span of its first future supplier, or infinity if none.

Suppose a terminal prime \(r\) has a signed presentation
\[
 r=2^k-\sum_{i=1}^{N_0}\varepsilon_i2^{k-s_i},\qquad
 \varepsilon_i\in\{-1,1\},\qquad \ell\le s_i\le k,
 \qquad r\ge2^{k-1}.
\]
A bounded-size neutral terminal subtree gives such a presentation by the [antichain expansion](terminal-signed-window.md), with \(\ell\) at least its least leaf span. Choose integers \(\max(h,S+\nu)\le V\le U\), and put
\[
 J=\prod_{a : b_a\le U}a^{\lfloor U/b_a\rfloor},\qquad
 \epsilon=4\log_2(h+1)/h,\qquad
 M=1+\lfloor U/\ell\rfloor,\qquad F_0=(1+N_0)^M.
\]
The subscript on \(F_0\) here counts fold words, not cut vertices. If \(A_U=\sum_{a:b_a\le U}\log_2a\) is the attached root mass, then \(\log_2J\le\lfloor U/h\rfloor A_U\).

## A finite test for arbitrary vertices in the window

Let \(N\) count all future vertices through span \(U\), including ordinary nonleaves, and \(d=\lfloor U/h\rfloor\). Set \(Q=F_0\binom{N+d}{d}\). Rational gain is impossible whenever an integer \(m\) satisfies
\[
 2m<k,\qquad 2^m>4d!DJQ,\qquad 2^m>2DJ\,2^{\epsilon U},
 \qquad U-V+1>2mQ .
\]
In particular, at windows of length \(\gg h\) with \(U=O(h)\), \(\ell\gg h\), and bounded signed complexity \(N_0\), there is a uniform constraint
\[
 (N+1)^d\bigl(\log h+A_U\bigr)\gg h.
\]
This remains true for windows above \(2h\). It allows arbitrary mixes of early leaves, old-root suppliers, and mergers. A bounded population of such early vertices forces attached root mass of order \(h\).

### Exact multiset coefficients

The future vertices of span at most \(U\) form a downward-closed set relative to the future forest. Factors of larger span have constant term 1 through degree \(U\). Telescope the product over this finite set to inverse normalized polynomials of its terminal vertices. Treat each generator \(x_v=\gamma_v z^{B_v}\) as an independent variable, with \(B_v\) the span of \(v\) and
\[
 \gamma_v=\prod_{a\text{ old cut root below }v}2^{B_a}/a.
\]
Writing \(Q_v=\prod_cQ_c-x_v\) over future children, one has
\[
 Q_v^{-b}=\sum_{j\ge0}\binom{b+j-1}{j}x_v^j\prod_cQ_c^{-b-j}
 \qquad (b\ge1).
\]
If a multiset chooses vertex \(v\) with multiplicity \(\alpha_v\), the inverse weights passed to its children are 1 plus the cumulative multiplicities of its ancestors. Hence the coefficient of its multiset monomial is exactly
\[
 c(\alpha)=\prod_v\binom{\alpha_v+\sum_{w\text{ strict ancestor of }v}\alpha_w}{\alpha_v}.
\]
Each mapping from a multiplicity vector to one term is unique: choosing \(j=\alpha_v\) at each vertex determines the propagated weights and all geometric factors. Order parents before children and replace each ancestor sum by the sum of all previous multiplicities. The resulting product telescopes to \((\sum_v\alpha_v)!/\prod_v\alpha_v!\). In degrees at most \(U\), the total multiplicity is at most \(d\). There are at most \(\binom{N+d}{d}\) multisets and \(1\le c(\alpha)\le d!\).

For truncation through \(u\), a monomial of degree \(t=\sum_v\alpha_vB_v\le u\) contributes to \(DJ2^u T_{\le u}(1/2)\) the term
\[
 C_\alpha 2^{u-t+\sum_a m_a B_a},\qquad
 C_\alpha=\frac{DJ\,c(\alpha)}{\prod_a a^{m_a}},\qquad
 m_a=\sum_{v\text{ above }a}\alpha_v.
\]
Each occurrence of \(a\) costs at least \(b_a\), so \(m_a\le\lfloor U/b_a\rfloor\). Thus \(C_\alpha\) is a positive integer at most \(d!DJ\). The exponent is between 0 and \(u\), since each selected span pays for the disjoint cut-root spans it contains. The zero monomial is included here with exponent \(u\).

### Moving the cleared truncation

Define the positive integer
\[
 E_u=AJP_F2^{u-S-\nu}-DJ2^u T_{\le u}(1/2).
\]
Integrality follows from the preceding formula and the lower bound on \(V\). Strict positivity follows because the local inverse expansions have terms of arbitrarily large degrees. The analytic tail bound gives \(E_u\le2DJ\,2^{\epsilon U}\). Modulo \(r\), the first term vanishes since \(r\mid P_F\), including when \(r\mid J\). No inverse of \(J\) or of an attached prime is used in this congruence.

Keep \(C_\alpha\) as a scalar. Fold the exponent of each power using \(2^k\equiv\sum_i\varepsilon_i2^{k-s_i}\pmod r\) until all exponents lie in \([0,k-1]\). The exponent drops by at least \(\ell\) per step and never becomes negative. There are at most \(F_0\) possible fold words, so at most \(Q\) possible exponent forms. Each is \(u\) plus a constant. For a fixed form, at most \(2m\) integers \(u\) put it in either forbidden end of \([0,k-1]\). The window size gives a common \(u\) avoiding both ends, including all terms that actually occur at that \(u\). The folded signed sum \(Y\) is divisible by \(2^m\) and has magnitude at most \(Qd!DJ2^{k-m-1}<r/2\). Since \(E_u\equiv-Y\pmod r\), its positivity implies \(E_u\ge2^m\), a contradiction. This proves the finite test. In the stated scale regime, take \(m=O(\log h+\log Q+\log J)\). If the asserted density bound failed by a sufficiently small constant, then \(Q=O((N+1)^d)\), this choice would satisfy the window bound, and \(2m<k\) would follow from \(k\ge\ell\gg h\). This proves the quantitative form.

## Dense fresh leaves below twice the first span

A stronger bound works for a window with \(U\le2h-\lceil3\log_2(h+1)\rceil\). Let \(K\) count future **nonleaves** through \(U^+=U+\lceil2\log_2(h+1)\rceil\), leaving the number of fresh leaves unrestricted. At windows of length \(\gg h\) with \(U=O(h)\), \(\ell\gg h\), and bounded signed complexity, there is some fixed \(\delta>0\) such that
\[
 J(K+1)\ge h^\delta
\]
for every sufficiently late cut satisfying those hypotheses. Thus one cannot have both a subpolynomial number of early nonleaves and a subpolynomial product of early attached prime powers, even when the fresh leaves have full prime density allowed by their exponents.

Through degree \(U\) all nonconstant terms are linear in the span generators. A fresh leaf of exponent \(j\) contributes exactly \(z^j\), and distinct leaves give distinct exponents. A future nonleaf \(v\) gives \(\gamma_vz^{B_v}\). At \(1/2\) the total linear contribution is \(\mu=\sum_{v\notin F}\gamma_v2^{-B_v}=O_R((h+e)2^{-h})\). The analytic telescoping upper bound \(T(1/2)\le(1-\mu)^{-1}\) implies that all nonlinear terms have total at most \(\mu^2/(1-\mu)\). Multiplying them by \(2^u\) for \(u\le U\) gives an \(O_{R,e}(1)\) bound. The scaled remaining linear terms of fresh leaves are bounded by a geometric series since their exponents are distinct. The at most \(K\) exceptional nonleaves through \(U^+\) contribute \(O_R(K)\), and the later nonleaves contribute \(O_{R,e}(1)\) using the multiplicity bound \(j+e\) at span \(j\) and the lookahead \(U^+-U\). In particular
\[
 E_u\le C_1DJ(K+1)
 \qquad(V\le u\le U)
\]
for a fixed \(C_1\).

The leaf terms after denominator clearing have common scalar \(DJ\); their initial exponents are \(u-j\) for distinct prime spans \(j\). For a fixed fold word, their final exponents are still distinct. If both endpoints have been avoided, their total absolute folded magnitude for that word is at most \(DJ2^{k-m}\), by a geometric series. The constant term and the at most \(K\) nonleaf terms have scalars at most \(DJ\) and each contributes at most \(F_0DJ2^{k-m-1}\). Thus it suffices to take
\[
 m=\left\lceil\log_2(C_2DJ(K+1))\right\rceil
\]
with \(C_2\) a sufficiently large fixed constant depending on \(F_0,C_1\). This makes both \(|Y|<r/2\) and \(E_u<2^m\). The only remaining requirement is a common safe truncation. All leaves in question have prime exponent at most \(U\), so the bad positions number at most
\[
 2mF_0\bigl(\pi(U)+K+1\bigr).
\]
If \(J(K+1)<h^\delta\) with \(\delta>0\) small enough, then \(m\le\delta\log_2h+O(1)\), \(K\le h^\delta\), and the prime number theorem bounds this count below the length of the window. Also \(2m<k\), since \(k\ge\ell\gg h\). The same residue contradiction follows. In the special case \(J(K+1)=h^{o(1)}\), the number of bad positions is simply \(o(h)\).

## A polynomial-width extension above twice the first span

The dense-leaf conclusion also holds for some fixed positive power beyond \(2h\). More precisely, keep the same window and terminal conditions and allow \(U\le2h+H\), where \(H\ge0\) and \(H=o(h)\). Let \(K\) count future nonleaves through
\[
 U^+=U+\lceil6\log_2(h+1)\rceil,\qquad
 X=1+K+H+\lceil6\log_2(h+1)\rceil.
\]
Then there is a fixed \(\delta>0\) such that \(JX^2\ge h^\delta\) for all sufficiently late cuts. In particular, if \(H\le h^{\delta/4}\), it follows that \(J(K+1)\ge h^{\delta/8}\) for all sufficiently late cuts. The threshold on \(H\) and the exponent \(\delta\) depend on the fixed window fraction and bounds for the terminal's signed complexity.

To check this, count monomials by total generator multiplicity. For a fixed multiplicity \(j\), the exact coefficient formula bounds each coefficient by the corresponding multinomial coefficient. Thus the total value at \(1/2\) of all monomials of multiplicity \(j\) is at most \(\mu^j\), where \(\mu=\sum_v\gamma_v2^{-B_v}\). Consequently all terms of multiplicity at least 3 contribute at most \(\mu^3/(1-\mu)\). Their contribution after scaling by \(2^u\) is \(o(1)\) uniformly for \(u\le U\), since \(U\le2h+o(h)\).

A pair of spans with sum at most \(U^+\) uses only vertices of span at most \(h+H+\lceil6\log_2(h+1)\rceil\). There are at most \(X\) choices: at most one leaf per span and at most \(K\) other vertices. Hence there are \(O(X^2)\) such pairs, with multiset coefficient at most 2 and scalar before denominator clearing at most \(2R^2\). At a larger degree \(j\), the general multiplicity bound \(j+e\) per generator span gives the crude upper bound \(O_{R,e}(j^4)\) for the combined coefficient of pair terms. The lookahead of \(6\log_2(h+1)\) makes their scaled contribution above \(U^+\) bounded. The linear part is bounded as in the previous section. Thus \(E_u\le C DJX^2\).

Through \(U\), all nonlinear terms are pairs and number \(O(X^2)\). They can be treated as exceptional terms alongside the at most \(K\) nonleaves; the grouping of distinct leaf terms is unchanged. Choose \(m=\lceil\log_2(C' DJX^2)\rceil\). The same endpoint avoidance now removes at most \(2mF_0(\pi(U)+O(X^2))\) possible truncations. If \(JX^2<h^\delta\) for a sufficiently small fixed \(\delta<1\), this is less than the window length and the previous contradiction applies. Finally, if \(H\le h^{\delta/4}\) and \(J(K+1)<h^{\delta/8}\), then \(J(K+1)^2<h^{\delta/4}\) and \(JX^2=o(h^\delta)\), giving the asserted consequence.

## Removing high-leaf terminal subtrees from the cut

An independent way to return to the comparable scale is to delete selected neutral terminal subtrees from the finite cut. Their descendant sets are disjoint, and the remaining set is downward closed. If their total span is \(Z\) and their least leaf exponent is \(L_*\), the new cut has
\[
 S'=S-Z,\qquad h'=\min(h,L_*).
\]
The equality for \(h'\) holds because every deleted subtree has a leaf of its least exponent and all its other spans are at least that exponent. The charge budget is unaffected. For example, a terminal Mersenne leaf of exponent \((1+o(1))h\) can be removed from a cut with \(S=(2+o(1))h\), producing \(S'/h'\to1\).

Let \(U_0\) be the largest span of any deleted subtree containing a nonleaf, or zero if none does. If \(\max(S',U_0)\le(2-\eta)h'\) for some fixed \(\eta>0\), the [leaf-only restart lemma](leaf-only-window-periodicity.md) forces an original outside nonleaf by \(\max(h',S',U_0)+O(\log h')\). Indeed, all newly exposed nonleaves belong to the deleted components of the cut and have no boundary root in the smaller cut beneath them. Subtract their linear terms with unchanged odd denominator and with dyadic denominator controlled by \(U_0\). If there were no original outside nonleaf through the indicated window, the restarted series through that window would consist only of the distinct fresh leaf bits, which the restart lemma rules out.

## Localizing the prime count to the truncation window

If the window length \(w=U-V+1\) only tends to infinity, use a localized bound for the leaf terms. For each fixed fold word and each forbidden end separately, only leaf exponents in an interval of length at most \(w+m\) can cause any bad truncation. The interval upper-bound sieve gives \(O((w+m)/\log(w+m))\) possible prime exponents in that interval, uniformly in its location. [Montgomery and Vaughan, Theorem 2](https://doi.org/10.1112/S0025579300004708)

Consequently, in the dense-leaf test strictly below \(2h-3\log_2(h+1)\), the necessary condition strengthens to \(J(K+1)\ge w^{\delta}\) for some fixed \(\delta>0\), even when \(w=o(h)\). If this failed, the chosen margin would be \(m\le\delta\log_2 w+O(1)\). The leaf terms then remove \(O(F_0 m w/\log w)\) positions, which is only a small fraction of \(w\) for sufficiently small \(\delta\). The constant and exceptional nonleaf terms remove \(O(F_0 m(K+1))=o(w)\). All the other estimates are unchanged, provided the terminal fold complexity remains uniformly bounded as before. In the polynomial-width extension above \(2h\), the same localization gives \(JX^2\ge w^\delta\) with its stated \(X\).

## Compressed terminal subtrees

The terminal may have unbounded ordinary depth. A unary run of \(t\) unit shifts takes \(p\) to \(2^t p-(2^t-1)\). In normalized coordinates its only new signed terms are \(-2^{-B_{\rm down}}+2^{-B_{\rm up}}\). Thus a neutral terminal subtree with bounded numbers of branches and nonunit unary steps has bounded signed complexity after compressing all intervening unit runs. Its least possible exponent in a signed deficit term is still at least the least leaf span.

The same argument permits a bounded number of arbitrarily long runs of repetitions of gap blocks from a fixed finite list. If one block acts by \(p\mapsto2^G p-C\), its repeats contribute
\[
 -\frac C{2^G-1}2^{-B_{\rm down}}+\frac C{2^G-1}2^{-B_{\rm up}}
\]
to the normalized value. A bounded compressed skeleton gives a signed presentation of the deficit with a fixed odd denominator \(Q_0\) and bounded integer coefficients. Splitting those coefficients into powers of two changes the lower exponent bound by at most a fixed constant. When folding modulo the growing terminal prime, use the inverse of \(Q_0\) and multiply the final folded integer and \(E_u\) by \(Q_0^M\), clearing the denominators of every fold word. With \(M\) bounded, this changes the margin only by a fixed constant. The same density restrictions follow.
