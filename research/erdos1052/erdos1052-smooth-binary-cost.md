# A quantitative dyadic cost for fixed transfer support

Fix a nonempty finite set \(S\) of odd primes containing
all prime factors of the binary transfer \(D=D_{2^a}\).
Put \(B=C_{2^a}\), its group dyadic cost, and let \(N\)
count the simple vertices in that group. For sufficiently
large \(a\), there is a constant \(K_S\ge2\) such that
\[
 a\le K_S(B+1)\bigl(K_S(1+\log a)\bigr)^{2^N}.
 \tag{1}
\]
In particular, since \(N\le B\),
\[
 B\ge \log_2\log a-\log_2\log\log a-O_S(1).
\]
If \(N\le N_0\) is fixed, (1) instead gives
\(B\gg_{S,N_0}a/(1+\log a)^{2^{N_0}}\).
More generally, on any family with \(B\le a^{1-\delta}\)
for a fixed \(\delta>0\), it forces
\(N\ge \log_2\log a-\log_2\log\log a-O_{S,\delta}(1)\).

## The expansion and the complementary divisors

Use the [actual successor expansion](erdos1052-s-unit-binary-cost.md#expanding-the-actual-successors).
It writes \(2^a+1\) as at most \(2^N\) signed terms,
each of the form \(2^b M\) with \(0\le b\le B\)
and \(M\mid D\). Subtract \(1\) and \(2^a\), and take a
minimal vanishing subcollection containing \(-2^a\).
Group the other selected terms by their odd divisors \(M\).
We obtain
\[
 2^a=\sum_{i=1}^{t}c_iM_i,\qquad
 D\ge M_1>\cdots>M_t\ge1,\qquad t\le2^N+1 .
\]
Each \(c_i\ne0\), and no nonempty proper subsum of the
right side vanishes. These facts follow from minimality
before grouping. Put \(C=\max_i|c_i|\). Then
\(C\le(2^N+1)2^B\), so \(\log(tC)=O(B+1)\).

The binary group abundance gives
\(2^{a-B}<D<2^{a+1-B}\) whenever there are repeated
bases, as its abundance lies strictly between 1 and 2.
The case \(B\ge a/2\) already satisfies (1). In the
remaining case \(\log D\gg a\), and
\[
 R_1=O(B+1),\qquad R_i=\log(D/M_i).
\]
Indeed \(2^a\le tCM_1\) and \(D<2^{a+1}\).
If the repeated part is empty, the binary group
uses the full cost \(a+1\), which is already covered.

For \(1\le i\le t\), put \(G_i=\gcd(M_1,\ldots,M_i)\).
The complementary divisors satisfy
\[
 D/G_i=\operatorname{lcm}(D/M_1,\ldots,D/M_i).
\]
For each prime of \(S\), its valuation in this least common
multiple is attained in one of the complementary divisors.
Its contribution to the logarithm is at most \(R_i\).
Thus \(\log(D/G_i)\le |S| R_i\). Also \(G_t=1\),
since it is odd and divides \(2^a\).

## The quantitative step

For \(i<t\) put \(P_i=\sum_{j\le i}c_j M_j\).
The remaining sum is nonzero and
\[
 0<|P_i/2^a-1|\le 2tC\exp(-R_{i+1}).
\]
When \(R_{i+1}>\log(4tC)\), this implies \(P_i>0\).
Write \(P_i=G_i U_i\), with \(U_i\) a positive integer.
From the upper bound \(P_i\le iCD\) and the complementary
divisor estimate,
\[
 \log U_i\le \log(tC)+|S|R_i.
\]
Use [Matveev's Corollary 2.3](https://www.mathnet.ru/eng/im314)
on the nonzero logarithm
\(\log U_i +\sum_{q\in S}v_q(G_i)\log q-a\log 2\).
The variable base \(U_i\) has height at most
\(O_S(B+1+R_i)\), the other bases are fixed, and the
coefficients are \(O_S(a)\). Unit bases and zero
coefficients may be omitted. On the interval in question
the absolute logarithm is at most twice
\(|P_i/2^a-1|\). Comparison with the lower bound in
Matveev therefore gives
\[
 R_{i+1}\le K_S(1+\log a)(B+1+R_i).
\]
The case \(R_{i+1}\le\log(4tC)\) obeys the same
inequality after enlarging \(K_S\).

Iterating from \(R_1=O(B+1)\) gives
\(R_t\le K_S(B+1)(K_S(1+\log a))^{t-1}\).
Since \(G_t=1\), we have
\(a\ll \log D\le |S|R_t\). This proves (1), including
\(t=1\), where the recurrence is empty.

For the stated lower bound on \(B\), the case
\(B\ge\log_2\log a\) is immediate. Otherwise take
logarithms in (1), use \(2^N\le2^B\), and absorb
\(\log(K_S(B+1))=o(\log a)\). Then
\(2^B\gg_S\log a/\log\log a\). For the lower bound on
\(N\) under \(B\le a^{1-\delta}\), the same comparison
leaves at least \(\delta\log a-O_S(1)\) after the
\(\log(K_S(B+1))\) term.

## Varying support of bounded cardinality

The dependence on the primes in (1) can be kept explicit.
For \(s=|S|\ge1\) and \(P_S=\prod_{q\in S}\log q\), there
is a constant \(K_s\) such that
\[
 a\le K_s(B+1)\bigl(K_s(1+\log a)P_S\bigr)^{2^N}.
\]
Indeed the height factors for the fixed-prime logarithms in
Matveev's estimate are precisely the factors \(\log q\),
and the remaining constants in the proof depend only on
the number of logarithms. For bounded \(B,N,s\) and
\(a\to\infty\), the largest prime in \(S\) must then
exceed \(\exp(a^\delta)\) for every fixed
\(\delta<1/(s2^N)\), when \(s,N\) are fixed upper bounds.

## A fixed repeated odd origin

Fix an odd prime \(p\) and consider its component \(w=p^e\).
Use \(B=C_w\), \(D=D_w\) and \(N\) for its own group,
with \(D\) supported on a fixed set \(S\).
The origin multiplier is even, so every term in the
successor expansion is even. A minimal vanishing
subcollection containing the odd term \(-p^e\) must
therefore contain the other odd term \(-1\). After grouping,
the coefficient at odd divisor 1 is odd and survives.
Thus \(G_t=1\) even if \(p\) belongs to \(S\).

The preceding proof carries over with \(p^e\) in place
of \(2^a\). The group abundance lies between 1 and 2, so
\(e\log p-B\log 2<\log D<e\log p+\log 2\).
Use the logarithm of \(p\) in the normalisation, combining
its coefficient with the one from \(G_i\) if necessary.
If \(B\ge e\log p/(2\log 2)\) the bound is immediate.
Otherwise \(\log D\gg_p e\), and the same induction gives
\[
 e\le K_{p,S}(B+1)
       \bigl(K_{p,S}(1+\log e)\bigr)^{2^N}.
\]
In particular a fixed support forces quantitative growth
of the cost of each repeated origin with diverging exponent.

The [single-prime proof](erdos1052-prime-power-binary-cost.md)
uses exponent gaps directly. The complementary-divisor
estimate supplies the height bound when the odd terms
use several primes and need not be nested by divisibility.
