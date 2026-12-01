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

## Counting only the vertices that transfer odd factors

Let (m) be the number of simple vertices with (A_v>1), in the
notation of the successor expansion. Partition these vertices into
ancestry chains of lengths (m_1,ldots,m_k), each ordered from
ancestor to descendant. Set
[
  H=prod_{j=1}^k(1+m_j).
]
The empty partition has (H=1). In (1), (2^N) can be replaced
by (H), as can the exponents in the varying-support and odd-origin
bounds below. The singleton partition gives (H=2^m).

Each term of the expansion chooses the multiplier (2^{b_v}A_v)
at an included vertex (v), or chooses (-1) and ends that branch.
An included vertex therefore has all its ancestors included. Its odd
monomial is the origin multiplier (A_0) times the product of (A_v)
over the included vertices with (A_v>1). In any chain the included
vertices form a prefix, which allows at most (H) distinct odd
monomials. The subtracted constant contributes at most one more,
hence (t-1le H). The coefficient estimate
(Cle(2^N+1)2^B) still uses the total number of raw terms.
Since (Nle B), it still gives (log(tC)=O(B+1)).

If (ell>0) vertices with (A_v>1) have no proper descendant
with (A_u>1), assign each of the (m) vertices to one such
descendant, allowing assignment to itself. Each assignment class
forms a chain, so the arithmetic-geometric mean inequality gives
[
 Hle (1+m/ell)^ell.
]
At fixed (S) and bounded (mle m_0), this proves
(B+1gg_{S,m_0}a/(1+log a)^{2^{m_0}}), regardless of the
number of simple vertices with (A_v=1). For fixed (S) and
(0<delta<1), a family with (Ble a^{1-delta}) must have
(Hgg_{S,delta}log a/loglog a). Thus
[
 mgelog_2log a-log_2loglog a-O_{S,delta}(1).
]
If also (ellle L) for a fixed positive integer (L), the bound
(Hle(1+m)^L) gives
(mgg_{S,delta,L}(log a/loglog a)^{1/L}).

## One transfer site on a path

Suppose there is exactly one simple vertex with (A_v>1).
Let (D_1=A_v), so (D=D_0D_1) with (D_0=A_0).
Let (P) be the total dyadic cost of the simple vertices
off the path from this vertex to its root. Those vertices
form subtrees with no repeated transfer, whose root product
(J) satisfies (Jle 2^P) by successor cancellation.

Fold the off-path subtrees into the multipliers along the path
and at the origin. Nested substitution of the path successors
gives
[
 2^a+1=D_0(U D_1-V),qquad U=2^{B-P}J,qquad 0<V<U.
]
To see the last inequality, expand the subtractions by one at
the simple vertices on the path. After dividing by (U) their
sum is bounded by the initial segment of the geometric series
(sum_{jge1}2^{-j}=1), since each simple multiplier is at
least two. Thus
[
 0<1-rac{2^a}{UD}
    =rac{D_0V+1}{UD}lerac{2}{D_1}.
]
Apply Matveev to the logarithm of (UD/2^a), using the
fixed primes in (S), the base 2 and the integer (J) of
logarithmic height at most (Plog2). The coefficients are
(O_S(a+1)), and comparison with the displayed upper bound
for (D_1>4) gives
[
 log D_1ll_S(1+P)(1+log a).
]
The bounded case (D_1le4) satisfies the same estimate.
Also (D_0ll_S a): for each (qmid D_0) the least
positive (h) with (2^hequiv-1mod q) divides (a),
with (a/h) odd and (q
mid h). Lifting the exponent
gives (v_q(2^a+1)=v_q(2^h+1)+v_q(a)). The product
of the terms (q^{v_q(a)}) divides (a).
Using (B=a-lfloorlog_2 D
floor) now gives
[
 Bge a-O_S((1+P)(1+log a)).
]
In particular a single path ending at its only simple
transfer site uses (Bge a-O_S(log a)), even when
the path has unbounded length.

## The budget for the terminal transfer sites

Let (ell>0) again count the simple vertices with (A_v>1)
and no proper descendant with that property, and put (s=|S|).
Their subtrees are disjoint. At each of these vertices write
(p_i+1=c_i d_i), with (d_i=A_i) and
(c_i=2^{b_i}prod_{u	ext{ child of }i}p_u).
Each child subtree has no repeated transfer, so a child
root (p_u) is less than two to the power of that subtree's
dyadic cost. This follows by multiplying its successors
and cancelling all simple primes except (p_u). Consequently
[
  sum_ilog c_ile Blog 2,qquad
  sum_ilog d_ilelog D.
]
The pairs ((c_i,d_i)) are distinct because so are the primes
(p_i). For (0<	aule1), summing over all positive
integers in the first coordinate and (S)-smooth integers
in the second gives
[
 sum_i c_i^{-2}d_i^{-	au}
 le zeta(2)prod_{qin S}(1-q^{-	au})^{-1}
 ll_s 	au^{-s}.
]
The last comparison uses (qge3) and is uniform in (S) of
the given cardinality. The arithmetic-geometric mean inequality
bounds the left side below by
(ellexp(-(2Blog2+	aulog D)/ell)). Taking
(	au=min(1,ell/max(1,log D))) shows that
[
 2Blog 2 ge ellleft(logell-slog(1+log D/ell)-O_s(1)
ight).
]
For the binary origin (log D=O(a)), and (ellle Ble a+1).
For any fixed (arepsilon>0), either
(ell<a^{s/(s+1)+arepsilon}) or the bracket is
(gg_{s,arepsilon}log a) for large (a).
It follows that
(ellll_{s,arepsilon}a^{s/(s+1)+arepsilon}+B/log a).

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
