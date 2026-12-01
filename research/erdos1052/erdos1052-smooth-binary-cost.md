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

Let \(m\) count the simple vertices with \(A_v>1\), in the notation
of the successor expansion. Partition them into ancestry chains of
lengths \(m_1,\ldots,m_k\), ordered from ancestor to descendant, and
set \(H=\prod_{j=1}^k(1+m_j)\). The empty partition has \(H=1\).
The estimate (1) holds with exponent \(H\), as do the varying-support
and odd-origin estimates below. Singleton chains give \(H=2^m\).

An expansion term either chooses \(2^{b_v}A_v\) at a visited vertex
\(v\), or chooses \(-1\) and ends the branch. Consequently every
included vertex has all its ancestors included. Its odd monomial is
\(A_0\) times the product of \(A_v\) over the included transfer sites.
The included vertices in each chain form a prefix, which gives at
most \(H\) odd monomials. Allowing the subtracted constant gives
\(t-1\le H\). The coefficient bound \(C\le(2^N+1)2^B\) uses the raw
term count, so \(\log(tC)=O(B+1)\) since \(N\le B\).

Let \(\ell>0\) count the transfer sites with no proper descendant
that is a transfer site. Assign each of the \(m\) sites to one such
descendant, allowing assignment to itself. These classes are chains,
so arithmetic-geometric mean gives \(H\le(1+m/\ell)^\ell\).
At fixed \(S\) and bounded \(m\le m_0\) the estimate becomes
\(B+1\gg_{S,m_0}a/(1+\log a)^{2^{m_0}}\).
If \(B\le a^{1-\delta}\) for fixed \(0<\delta<1\), then
\(H\gg_{S,\delta}\log a/\log\log a\). Thus
\[
 m\ge\log_2\log a-\log_2\log\log a-O_{S,\delta}(1).
\]
If also \(\ell\le L\) for a fixed positive integer \(L\), the bound
\(H\le(1+m)^L\) gives
\(m\gg_{S,\delta,L}(\log a/\log\log a)^{1/L}\).

## One transfer site on a path

Suppose there is exactly one simple vertex with \(A_v>1\).
Let \(D_1=A_v\), so \(D=D_0D_1\) with \(D_0=A_0\).
Let \(P\) be the total dyadic cost of the simple vertices off the
path from this vertex to its root. Those vertices form subtrees
with no repeated transfer, whose root product \(J\) satisfies
\(J\le 2^P\) by successor cancellation.

Folding these subtrees into the multipliers along the path and at the
origin gives
\[
 2^a+1=D_0(U D_1-V),\qquad U=2^{B-P}J,\qquad 0<V<U.
\]
To see the last inequality, expand the subtractions by one at
the simple vertices on the path. After dividing by \(U\) their sum
is bounded by the initial segment of the geometric series
\(\sum_{j\ge1}2^{-j}=1\), since each simple multiplier is at least two.
Thus
\[
 0<1-\frac{2^a}{UD}
    =\frac{D_0V+1}{UD}\le\frac{2}{D_1}.
\]
In the logarithm of \(UD/2^a=JD/2^{a-B+P}\), combine the
coefficients of \(\log 2\) before applying Matveev. Since
\(a-B=\lfloor\log_2 D\rfloor\), all coefficients are
\(O_S(1+P+\log D)\), and \(J\) has log height at most \(P\log 2\).
Comparison with the error bound when \(D_1>4\) gives
\[
 \log D_1\ll_S(1+P)\log(2+P+\log D).
\]
The bounded case \(D_1\le4\) satisfies the same estimate.
For bounded \(P\), this implies
\(\log D_1=O_{S,P}(\log(2+\log D_0))\) by absorbing
the contribution of \(\log D_1\) inside the outer logarithm.

Also \(D_0\ll_S a\). For each \(q\mid D_0\), the least positive
\(h\) with \(2^h\equiv-1\bmod q\) divides \(a\), with \(a/h\)
odd and \(q\nmid h\). Lifting the exponent gives
\(v_q(2^a+1)=v_q(2^h+1)+v_q(a)\), and
\(\prod_{q\mid D_0}q^{v_q(a)}\) divides \(a\).
For bounded \(P\) it follows that
\(B\ge a-O_{S,P}(1+\log a)\), even when the path has
unbounded length. If \(D_0\) is bounded as well, then \(D\) is bounded.

## Removing the path above a transfer subtree

Suppose all simple vertices with \(A_v>1\) lie in one
subtree headed by a simple prime \(p\). Let \(L\) be the
dyadic cost strictly above \(p\) on the path from \(p\)
to its binary root. Write \(b=B-L\) for the remaining cost,
put \(A=a-L\), and write \(D=D_0D_*\), where \(D_0=A_0\)
is the direct transfer and \(D_*\) is the transfer from the
subtree. Assume \(D_*>1\). With \(H\) the chain product of
the simple transfer sites as above,
\[
 \log D_*\ll_S (b+1)\bigl(K_S(1+\log A)\bigr)^{H-1}.
 \tag{2}
\]
Here \(A\ge1\) since \(a=B+\lfloor\log_2 D\rfloor\).

Let \(Q\) be the product of the binary forest's other
roots. Folding in the pure subtrees beside the path writes
its root as \(2^LJp-V\), where \(J\) is the product of their
roots and \(0\le V<2^LJ\), by the same geometric bound as
for one transfer site. Both \(Q\) and \(J\) are odd, with
\(QJ\le 2^b\) by pure-subtree cancellation. The seed identity
gives
\[
 2^A = D_0 QJp - T,\qquad
 T=(D_0 Q V+1)/2^L,\qquad 1\le T\le D_0QJ.
\]
In particular \(T\) is an integer.

Expand \(QJp=\sum_{i=1}^{t} c_i M_i\) using only the
subtree. Order the distinct odd monomials \(M_i\mid D_*\)
in decreasing order, omitting zero coefficients.
There are at most \(H\), and \(\log(\sum_i|c_i|)=O(b+1)\)
from the raw term count and the dyadic cost within the
subtree. The monomial \(1\) survives because the term
\(-QJ\) is odd and all other terms in the expansion
of \(QJp\) are even.

If \(D_0>1\), keep the correction \(-T\) separate. For every
partial sum \(P_i=\sum_{j\le i}c_j M_j\) with \(i<t\),
we have \(D_0P_i\ne2^A\) by divisibility. The signed tail,
including \(-T\), has absolute value at most
\(D_0(\sum_j|c_j|+QJ)M_{i+1}\).
If \(D_0=1\), include \(-T\) at monomial 1. Before grouping,
choose a minimal vanishing subcollection containing
\(-2^A\) as in the original recurrence. The number of
distinct monomials is still at most \(H\), the same height
bound holds, and all partial errors prior to the final term
are nonzero by minimality. In this case the gcd of the
selected monomials is 1 since they sum with integer
coefficients to \(2^A\). In the case \(D_0>1\) the gcd is
1 because the expansion retains the monomial 1.

Put \(R_i=\log(D_*/M_i)\) and \(G_i=\gcd(M_1,\ldots,M_i)\).
The binary abundance gives
\(D_0D_*<2^{A-b+1}\le2^{A+1}\).
The representation of \(2^A\) therefore gives
\(R_1=O(b+1)\), and a partial error relative to \(2^A\)
is at most \(\exp(O(b+1)-R_{i+1})\) in both cases.
As before \(\log(D_*/G_i)\le |S|R_i\).
When the error is less than \(1/2\), write \(P_i=G_iU_i>0\),
with \(\log U_i=O_S(b+1+R_i)\).
Apply Matveev to \(\log(D_0G_iU_i/2^A)\). The coefficients
at primes in \(S\) are \(O_S(A+1)\) since \(D_0G_i\mid D\).
Thus \(R_{i+1}\le K_S(1+\log A)(b+1+R_i)\), with the
same inequality covering errors above the threshold.
Iterate at most \(H-1\) times and use \(G_t=1\) to prove (2).

In particular, at fixed \(S\) and bounded \(b\), the number
of transfer sites and \(H\) are bounded. The direct bound
\(D_0\ll_S a\) from the previous section and the exact identity
\(A=b+\lfloor\log_2(D_0D_*)\rfloor\) give
\[
 A\ll_{S,b}(1+\log a)+(1+\log A)^{H-1}.
\]
Absorbing the last term for large \(A\) gives \(A=O_{S,b}(1+\log a)\).
Consequently the repeated origins together have cost
\(a+1-B=O_{S,b}(1+\log a)\), and the transfer from the
subtree satisfies
\(\log D_*\ll_{S,b}(1+\log(1+\log a))^{H-1}\).
The estimate permits arbitrarily long paths above a subtree
with several transfer sites.

### Finiteness with bounded direct transfer and bounded cost off the path

If \(S\), \(b\) and \(D_0\) are bounded in the sense that \(S\)
is fixed and \(b,D_0\) have fixed upper bounds, then there
are only finitely many solutions of this form. In fact (2)
and \(A=b+\lfloor\log_2(D_0D_*)\rfloor\) bound \(A\)
absolutely in this class, since \(A\ll_{S,b,D_0}
1+(1+\log A)^{H-1}\). Hence \(D\) is bounded.

Otherwise take a sequence with unbounded \(a\) at a
fixed \(D\). The binary simple forest has one distinguished
path, with at most \(b\) vertices outside it. Diagonalise
membership in the path and its complement at each simple
prime. Along the path adjacent primes grow by a factor
of at least two after subtracting one. The log abundance
above \(X\) is \(O((b+1)/X)\), by the geometric bound
for the path and the count off the path. Hence the limiting
simple forest has abundance \(D/2^{\lfloor\log_2D\rfloor}\),
by the binary group identity. A finite set of odd primes
has abundance of nonnegative 2-adic valuation, whereas
this ratio has negative 2-adic valuation.

The limiting path is therefore infinite, since its
complement has at most \(b\) vertices. Its consecutive
primes are eventually consecutive along the paths of the
sequence: there are only finitely many primes between any
two fixed primes. Each limiting path prime is uncharged
and has at most its predecessor below it on the path.
Any further simple child, being smaller than its parent,
must stabilise in the finite complement after diagonalisation.
Each such child belongs to at most one supplier; hence
only finitely many vertices of the limiting path have
these additional children. The infinite tail therefore
satisfies \(q_{i+1}=2^{u_i}q_i-1\).
Its abundance is
[irrational](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance),
while dividing the limiting forest abundance by the finitely
many remaining factors gives a rational number. This bounds
\(a\). Each bounded \(a\) has finitely many possible binary
forests because successors decrease strictly, and each
fixed \(D\) has finitely many
[residual configurations](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).

## Dividing out the shortest path to a first transfer site

The path division also applies when transfer sites lie in
different binary trees. Let \(L\) now be the minimum cost of
a path from a binary root to its first simple transfer site,
including the cost of that site. Put \(b=B-L\), \(A=a-L\)
and \(D_*=D/D_0\) as before. If \(D_*>1\), then the
same estimate (2) holds with these definitions, with no
restriction on the number of binary roots.

To see this, formally replace each transfer multiplier
\(A_v>1\) by a variable \(X_v\). Retain exactly the ancestors
of these sites and the sites themselves. Fold all other pure
subtrees into their parent's multiplier or the origin. At
each retained vertex the formal expansion is
\[
 F_v=K_v X_v\prod_c F_c-1,
\]
where \(X_v=1\) at an uncharged vertex and \(K_v\ge2\)
is its dyadic multiplier times its pure child roots.
Every retained leaf is a transfer site. With
\(N_v=1+\lVert F_v\rVert_1\) for coefficient norm
\(\lVert\cdot\rVert_1\), at a nonleaf
\(N_v\le K_v\prod_c N_c\), since the extra products in
\(\prod_c(1+\lVert F_c\rVert_1)\) have sum at least one.
At a leaf \(N_v\le 2K_v\). The product of the \(K_v\) and
the folded pure origin roots is at most \(2^B\), by
pure-subtree cancellation. Thus the whole expansion before
the factor \(D_0\) has norm at most \(2^{B+\ell}\), where
\(\ell\) counts the terminal transfer sites.

Each nonconstant monomial chooses the dyadic multipliers on
the path to at least one first transfer site, so its
coefficient is divisible by \(2^L\). The shortest such
path contains only one transfer site, so
\(\ell\le m\le b+1\). If its formal constant term is
\(c_{\varnothing}\), divide the seed identity by \(2^L\):
\[
 2^A=D_0\sum_{M>1} c_M M + C,\qquad
 C=(D_0c_{\varnothing}-1)/2^L\in\mathbb Z .
\]
Here \(M\mid D_*\) ranges over grouped positive odd values
of the nonconstant monomials. The norm bound gives
\(\sum_{M>1}|c_M|+|C|/D_0\le 2^{O(b+1)}\).
There are at most \(H-1\) such monomials because the
formal constant is included in the chain count of \(H\).

For \(D_0>1\), compare partial sums of the nonconstant
terms with the target \(2^A/D_0\). Every error is nonzero
by divisibility. For the final comparison use \(M=1\)
as the next monomial to bound the correction. The height
and tail estimates in (2) apply unchanged, using the
complementary divisors of \(D_*\), and the last bound is
for \(R=\log D_*\). For \(D_0=1\), include the
constant at monomial 1 and take a minimal vanishing
subcollection with \(-2^A\). The selected monomials have
gcd 1 and the same bounds apply. Both cases use at most
\(H-1\) recurrence steps and prove (2).

## Counting disjoint subtrees at terminal transfer sites

Let \(\ell>0\) again count the simple vertices with \(A_v>1\)
and no proper descendant with that property, and put \(s=|S|\).
Their subtrees are disjoint. At each of these vertices write
\(p_i+1=c_i d_i\), with \(d_i=A_i\) and
\(c_i=2^{b_i}\prod_{u\text{ child of }i}p_u\).
Each child subtree has no repeated transfer, so a child
root \(p_u\) is less than two to the power of that subtree's
dyadic cost. This follows by multiplying its successors
and cancelling all simple primes except \(p_u\). Consequently
\[
  \sum_i\log c_i\le B\log 2,\qquad
  \sum_i\log d_i\le\log D.
\]
The pairs \((c_i,d_i)\) are distinct because so are the primes
\(p_i\). For \(0<\tau\le1\), summing over all positive
integers in the first coordinate and \(S\)-smooth integers
in the second gives
\[
 \sum_i c_i^{-2}d_i^{-\tau}
 \le \zeta(2)\prod_{q\in S}(1-q^{-\tau})^{-1}
 \ll_s \tau^{-s}.
\]
The last comparison uses \(q\ge3\) and is uniform in \(S\) of
the given cardinality. The arithmetic-geometric mean inequality
bounds the left side below by
\(\ell\exp(-(2B\log2+\tau\log D)/\ell)\). Taking
\(\tau=\min(1,\ell/\max(1,\log D))\) shows that
\[
 2B\log 2\ \ge\
 \ell\left(\log\ell-s\log(1+\log D/\ell)-O_s(1)\right).
\]
For the binary origin \(\log D=O(a)\), and \(\ell\le B\le a+1\).
For any fixed \(\varepsilon>0\), either
\(\ell<a^{s/(s+1)+\varepsilon}\) or the bracket is
\(\gg_{s,\varepsilon}\log a\) for large \(a\).
It follows that
\(\ell\ll_{s,\varepsilon}a^{s/(s+1)+\varepsilon}+B/\log a\).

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

### Concentrated transfer into fixed primes

In a repeated group at a fixed base \(p\), choose factors
of the simple multipliers at at most \(k\) sites. Suppose
these chosen factors are supported on a fixed set \(S\).
Let \(D_*\) be their product and \(M=D/D_*\) the product of
all other transfer factors, including direct factors.
If \(H\) is the corresponding chain product, then
\[
 e\ll_{p,S}(B+1+\log M)
       \bigl(K_{p,S}(1+\log e)\bigr)^H,\qquad H\le2^k.
\]
The primes in \(M\) can vary. For bounded \(k\), writing
\(b=B+1+\log M\) gives \(e\ll_{p,S,k} b(1+\log b)^{2^k}\).

Indeed, expand the successor product and group by the
chosen monomials only. An ungrouped coefficient is a
power of two times a divisor of \(M\), of absolute value
at most \(2^B M\). There are at most \(2^B\) raw terms.
Thus the sum of absolute grouped coefficients, after
including the subtracted constant, has logarithm \(O(b)\).
All raw expansion terms are even. A minimal zero sum
containing \(-p^e\) includes the only other odd term \(-1\),
so the coefficient at monomial 1 is odd and survives.
If \(e=O_p(b)\) the assertion is immediate. Otherwise
\(\log D_* \asymp_p e\), using the group's abundance
between 1 and 2, and \(\log D_*\le e\log p+\log 2\).
The complementary-divisor recurrence above starts at
\(R_1=O(b)\) and now has variable height \(O(b+|S|R_i)\),
with all logarithmic coefficients \(O_p(e)\).
It takes at most \(H\) steps to reach the monomial 1.
The explicit bound in \(b\) follows by inverting
\(e/(1+\log e)^{2^k}\ll_{p,S,k}b\), an eventually
increasing function of \(e\).

### Keeping the height in the coefficient bound

The weighted coefficient parameter of
[Matveev's Corollary 2.3](https://www.mathnet.ru/links/11696330cc866d273c92c771a63da235/im314_eng.pdf#page=3)
improves the fixed-support bounds. Use the fixed bases
first and the variable base \(U_i\) last, with coefficient
one. Its height can be taken of order \(b+R_i\).
All fixed-base coefficients are \(O(E)\), with \(E=e\)
for the repeated origin or \(E=a\) for the binary origin.
Here \(b=B+1+\log M\) in the preceding result, and
\(b=B+1\) if the support of the entire transfer is fixed.
The parameter \(B\) of (1.3) in Matveev's paper is therefore
\(O(1+E/(b+R_i))\). Comparing with the same tail bound gives
\[
 R_{i+1}\ll_{p,S}(b+R_i)\left(1+\log^+\frac{E}{b+R_i}\right).
\]
If \(U_i=1\), apply the fixed-base bound directly.
It is \(O_{p,S}(1+\log E)\), which fits the displayed
estimate since \(x(1+\log^+(E/x))\) is nondecreasing
for \(x\ge1\). If the tail error exceeds the threshold
needed for the logarithmic comparison, the original
bound \(R_{i+1}=O(b)\) suffices.

Start with \(R_1=O(b)\) and take a nondecreasing upper
envelope for \(b+R_i\). Each step multiplies it by at
most \(C_{p,S}(1+\log^+(E/b))\). As before either
\(E=O_{p,S}(b)\) or the last gap is \(\gg_{p,S}E\).
With at most \(H\) steps this yields
\(E/b\ll_{p,S}[C_{p,S}(1+\log^+(E/b))]^H\).
For \(y=\log^+(E/b)\), divide the logarithmic inequality
by \(H+1\) and use
\(\log(1+y)\le\log(H+1)+\log(1+y/(H+1))\).
Absorbing the last logarithm gives
\[
 E\le b\exp\!\bigl(O_{p,S}((H+1)\log(H+2))\bigr).
\]
In particular \(E=O_{p,S,H}(b)\) at bounded \(H\).
For a repeated group with at most \(k\) marked sites
and arbitrary unmarked transfer product \(M\), this is
the linear bound \(e=O_{p,S,k}(B+1+\log M)\).
For the binary group with fixed support and bounded
number of transfer sites, it gives \(a=O_{S,H}(B+1)\).
