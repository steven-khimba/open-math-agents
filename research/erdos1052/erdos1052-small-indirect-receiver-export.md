# A quantitative export bound for a small, highly powered receiver

Let \(q\) be an odd prime with full row value \(q^e\) in a candidate unitary perfect number, and let \(a\) be the binary exponent. Exclude the row \(q\) from a downstream odd block \(K\). The block may send omitted payments back to \(q\). Choose at most one retained output from every row of \(K\), and write its exact equation as

\[
 x_p+1=2\widetilde D_p\,p_{f(p)}^{u_{f(p)}}
\]

or \(x_p+1=2\widetilde D_p\) at a sink. Here \(x_p=p^{e_p}\) and \(\widetilde D_p=2^{v_2(x_p+1)-1}D_p\) includes both the odd omitted factor \(D_p\) and any dyadic cost above one. Put \(B=\sum_p\log \widetilde D_p\), and let \(r\) count its nonunit terms. In a high block of primes \(1\bmod4\) this is exactly the odd omitted budget already used in the [retained-core argument](erdos1052-core-height-gap-and-primitive-resonance.md).

Designate at most \(k\) actual receipts \(P_i^{v_i}\) into distinct bases of \(K\) paid by the source row \(q^e\). They may be the assigned payments from a specified subset of the source's cyclotomic layers. Let \(M\) be the total logarithmic mass of all genuine and omitted receipts into the retained block after removing exactly the designated payments. Suppose the selected source factor has an exact logarithmic identity

\[
 \sum_i v_i\log P_i+\sum_\nu c_\nu\log S_\nu+b\log2-E\log q=\delta,
 \qquad 0<|\delta|\le C_0e^{-T}.
\]

Here \(S_\nu\) are odd positive integers coprime to \(q\), \(c_\nu\ge0\), and \(E\ge1\). The coefficients are at most polynomial in \(a+E+B+3\). Let \(s\) bound the number of logarithms \(\log S_\nu\). For the full successor \(q^e+1\), take \(E=e\), \(b=v_2(q^e+1)\), and let the \(S_\nu\) represent the undesignated odd cofactor. The seed error is then the strictly positive \(\delta=\log(1+q^{-e})\) and \(T=e\log q\).

Define

\[
 H_0=\max\big(10,4+B,2+M,1+\log q,\log(a+E+B+3),\max_\nu(2+\log S_\nu)\big).
\]

For fixed \(k,r,s,C_0\) and the coefficient bound, there is an effective constant \(C\) such that these hypotheses imply

\[
 \min(E\log q,T)\le C H_0^C. \tag{1}
\]

The number of other receiving vertices is unrestricted. In particular, this supports a bounded number of distinct designated primitive factors, without asking a single primitive factor to dominate the exported mass.

## Retained core and the height gap

Restrict to the forward retained core of the designated recipients. The exact subtree cut gives disjoint funding for all off-core retained suppliers into it. If each extra core mark above logarithmic height \(H_0\) is assigned its direct receipt or an off-core supplied input, none is possible because its prime alone would exceed the total other receipt mass \(M\). Thus the only high marks are the designated sources and retained in-core merges, at most \(2k\) of them. A sink is controlled because \(x_p=2\widetilde D_p-1\). The proof of the core count is unchanged for the effective factors \(\widetilde D_p\), since every row still costs a factor at least two and its payment identities are exact.

The full cut is \(J_*\prod(1+1/x_p)=2^{|K|}\prod\widetilde D_p\). It bounds \(\log J_*\) by \(O(a+B)\). The transient subtree bound and the strict integer gap on cycles bound all full logarithmic row heights by \(O(a+B)\), as in the fixed-support note. Hence affine-spine and peeling coefficients stay within the prescribed scale, up to extending the power by an absolute amount when clearing boundedly many denominators.

Apply the finite ladder \(H_j=H_0^{\lambda^j}\), \(0\le j\le2k+1\), and use an empty open interval between successive levels to choose an ordinary height cap \(H\) and giant height floor \(F\ge H^\lambda-1\). For sufficiently large fixed \(\lambda\), the ordinary-forward closure proof applies with \(\widetilde D_p\) in place of its odd factor. To check the only relevant changes, each affine multiplier is \(K_i=2\widetilde D_i\ge2\), so positivity of its inverse form and the exact centred recurrence remain the same. In the anchored-surrogate argument, any powers of two in the omitted factors can be combined into the dyadic coefficient. The valuation at the ordinary source prime in the backward nonzero check is unchanged. Crossing a branch increases the controlled frontier logarithm by at most \(O(B)\) beyond the bounded pure length. This proves that an ordinary marked head cannot feed a giant marked endpoint. Since there are no other receipts into giant marks, giant-to-ordinary terminal spines count at most \(k\).

## The new nonzero check uses \(q\)-adic valuation

Assume for contradiction that \(min(E\log q,T)>C H_0^C\), enlarging \(C\) to exceed all ladder-scaled Matveev and peeling exponents. Sum the inverse forms of all giant-headed spines and add the exact source identity. The giant logarithms cancel using the complete valuations at their receivers, leaving an integer linear form with terms

- one integer multiple of \(\log 2\),
- the single negative source term \( -E\log q\),
- positive seed cofactor and ordinary designated-prime logs,
- each still uncentred ordinary endpoint contribution \(u\log r\),
- the combined remaining omitted factors and any centred frontier logs \(\log Y\).

All ordinary logarithmic bases except the pooled frontier have height at most a fixed power of \(H\). The number of ordinary endpoint terms and seed terms is bounded by the designated and cofactor complexity. The pooled frontier height is the sum of its individual frontier heights and the logarithmic omitted cost. At the initial step the error is the sum of the signed source error, negligible giant-to-giant inverse errors, and \(O(r^{-u})\) at ordinary landings. At later steps it additionally has \(O(1/(2^hY))\) for a centred trailing pure length \(h\). This estimate uses absolute values and works with either sign of the correction.

If the controlled main form vanished at any step, take the \(q\)-adic valuation of its exact integer equality after clearing the power of 2. Every designated and ordinary endpoint prime belongs to \(K\), so it differs from \(q\). Every source cofactor is coprime to \(q\). The only terms that can supply this valuation are the pooled omitted factors and the centred frontiers. Therefore

\[
 E\log q\le B+\sum \log Y.
\]

This is incompatible with the hypothesis as long as the frontier is controlled. No coprimality assumption is needed on the omitted output back to \(q\), since it is included in \(B\). There is no Fermat-prime exception and no parity sign issue.

Consequently Matveev applies at every step. If all errors are negligible, this gives a contradiction directly. Otherwise it bounds either one previously uncentred ordinary terminal power or a trailing pure length of a centred spine. In the former case centre that endpoint. In the latter, crossing one branch keeps the pooled frontier bounded by a fixed power of \(H\), or exhaustion makes the entire giant head logarithm bounded by that power. Relatively few steps are needed: at most \(k\) endpoint centres and \(r\) branch crossings. Enlarge \(\lambda\) when choosing the gap so that all final controlled bounds are below \(F\), and enlarge \(C\) so that they are below \(min(E\log q,T)\). If there are no giant designated roots, Matveev on the direct source identity with controlled bases already rules out the hypothesis. This proves \(1\).

## Near-ceiling and primitive-factor versions

Use the [residual notation](erdos1052-binary-transfer-support-tail.md). Here \(D\) is the binary transfer to repeated bases, \(G_*=2^b-D>0\), and \(1+G_*/D\) is the abundance of the proper residual. A small repeated prime \(q\) forced by the binary-forest argument lies in the residual, so

\[
 e\log q\ge\log(D/G_*).
\]

If its full successor is covered as above, (1) gives a power bound in terms of actual downstream mass and complexity. In the regime \(B,M,\log q,\log S_\nu=\operatorname{polylog}(a)\) and fixed \(k,r,s\), it gives \(e\log q\le(\log a)^{C'}\) for some fixed \(C'\). The apparent \(\log e\) inside \(H_0\) is harmless: if \(\log e\) dominates the other polylogarithmic terms, the inequality \(e\log q\le C''(\log e)^{C''}\) forces bounded \(e\). Otherwise replace it by the same polylog upper bound. In particular \(G_*/D\ge\exp[-(\log a)^{C'}]\). A family approaching the ceiling faster than every such scale must have significant nondesignated downstream input, significant omitted mass, or growing designated/branch/cofactor complexity. The [local receiver sieve](erdos1052-local-receiver-sieve.md) supplies a small receiver near the dyadic ceiling. Controlling these downstream quantities remains a separate requirement.

Also write \(e=2^t m\) with \(m\) odd. If the designated receipts and controlled cofactors account for the raw top factor \(\Phi_{2e}(q)\), take \(E=2^t\varphi(m)\). The exact ratio to \(q^E\) gives \(\delta=\sum_{d\mid m}\mu(m/d)\log(1+q^{-2^t d})\), whose first nonzero exponent is \(2^t m/\operatorname{rad}(m)\). Thus \(T=(2^t m/\operatorname{rad}(m))\log q\) is a valid seed scale with an absolute multiplier. This works even when the much larger complementary factors of \(q^e+1\) are outside the designated block, provided their receipts or other exports into that block are included in \(M\). Exact primitive primes of this layer have multiplicative order \(2e\) for the base \(q\), but the proof only needs the exact assigned factorisation and \(q\notin K\). A small primitive signed scale, or a substantial indirect cross-payment from a complementary factor, can leave this version ineffective.

## Moving branch count

The same proof gives an explicit branch-count alternative when \(k,s\) are fixed but \(r\) may grow. After the core restriction and at any ladder level \(H\ge H_0\), the ordinary-forward surrogate uses at most \(2k+1\) nontrivial omitted-spine logarithms, independently of how many branches lie inside each spine: the entire omitted product of one affine spine is one controlled integer. This keeps the dimension and the logarithmic coefficient bound in each Matveev application fixed. During an ordinary-forward peel, its new frontier logarithm is at most \(H^{C_1}\) times the previous controlled frontier height, for a constant \(C_1=C_1(k,s)\) depending also on the fixed coefficient/error bounds. The same multiplier works in the telescope by pooling the centred frontiers. Ordinary sources, \(\log q\), all individual omitted products, and the controlled seed bases are bounded in logarithmic height by \(H\). There are at most \(r+k+O(1)\) updates. The forward, nonzero and termination estimates therefore only need \(F\) and \(min(E\log q,T)\) to exceed \(H^{C_2(r+1)}\), where \(C_2\) depends on \(k,s\) but not on \(r\).

Choose the ladder exponent \(\lambda=C_3(r+1)\), with a sufficiently large fixed \(C_3=C_3(k,s)\). The last potential ordinary cap is \(H_0^{\lambda^{2k}}\) and all terminal estimates are below \(H_0^{\lambda^{2k+1}}\). This yields the explicit necessary bound

\[
 \log\min(E\log q,T)
 \le [C_3(r+1)]^{2k+1}\log H_0.
\]

In particular, for a full successor in a family with large \(log(D/G_*)\), a retained block with small nondesignated and omitted mass must either have many branch rows or many designated/cofactor factors. The former alternative can be stated as \(r+1\gg_{k,s}(\log\log(D/G_*)/\log H_0)^{1/(2k+1)}\), with the inequality interpreted only when the inner logarithms are positive. Counting further branches in a low-height region is allowed and does not invalidate this lower bound.
