# Odd-phase supply to high-capacity receivers congruent to 7 modulo 8

For an odd prime base \(p\) of a unitary perfect number, write
\(e_p=v_p(n)\) and \(H_p=e_p\log p\). A donor's phase is
\(v_2(e_p)\). We use the [donor-base baseline bound](erdos1052-donor-height.md#a-cut-by-donor-base-and-its-exponent-contribution)
and the [receiver progression sieve](erdos1052-group-charge.md#prescribed-residue-classes-of-receivers).

## A phase-restricted incoming cut

Let \(S\) be any set of odd bases \(q\equiv7\pmod8\), all with
\(q\ge Q\ge3\) and \(e_q>q^B\) for \(B\ge5\). Set
\[
 W=\sum_{q\in S}e_q\log q,
 \qquad X_q=\tfrac1{100}e_q\log e_q,
 \qquad X_*=\tfrac1{100}Q^B\log(Q^B).
\]
For sufficiently large \(Q\), uniformly in \(B\),
\[
 \sum_{\substack{p>X_*\\ e_p\text{ odd}}}H_p
 +\frac{\log Q}{Q\log3}\sum_{\substack{e_p\ge Q\\ e_p\text{ odd}}}H_p
 \ge \tfrac34 W.
 \tag{1}
\]
The sums use odd bases of \(n\). The first term can be replaced
by the actual baseline log valuation sent to each \(q\in S\)
from odd donor bases above its individual cutoff \(X_q\).

To see why only odd-phase sources appear, first note that
\((2/q)=1\) and \(v_2(q-1)=1\) for \(q\equiv7\pmod8\). The
order of \(2\) modulo \(q\) is therefore odd, so the binary
origin cannot contribute to this column. If an odd source
\(p\) contributes, then \(p^{e_p}\equiv-1\pmod q\). As \(-1\)
is a quadratic nonresidue modulo \(q\), \(p\) is a nonresidue
and \(e_p\) is odd. The exact odd incoming valuation is thus
\(e_q\), all from odd-exponent bases.

For a contributing edge, lifting the exponent gives
\[
 v_q(p^{e_p}+1)=b_q(p)+v_q(e_p),
 \qquad b_q(p)=v_q(p^{q-1}-1).
\]
In fact \(d=\operatorname{ord}_q(p)/2\) is odd, \(e_p/d\) is
odd, and \(p^d\equiv-1\pmod q\). Also \((q-1)/(2d)\) is
prime to \(q\), so \(v_q(p^{q-1}-1)=v_q(p^d+1)\). The
baseline sum over all prime bases at most \(X_q\) is at most
\(7X_q/\log X_q\), since \(q\le X_q^{1/4}\) for sufficiently
large \(Q\) when \(B\ge5\). This is at most \(e_q/4\): for
large \(e_q\), \(\log X_q\ge\tfrac12\log e_q\). The remaining
baseline for that receiving column uses bases above \(X_q\),
which is at least \(X_*\). Aggregated across the columns, that
baseline is at most the outgoing log weight of the odd donor
rows above \(X_*\), hence at most their sum of \(H_p\).

At each donor \(p\), the exponent correction to all columns in
\(S\) is at most \(\sum_{q\in S}v_q(e_p)\log q\le\log e_p\).
It vanishes if \(e_p<Q\). For \(e_p\ge Q\), it is at most
\((\log Q)/(Q\log3)\cdot H_p\), by monotonicity of
\((\log t)/t\) for \(t\ge Q\) and \(\log p\ge\log3\). This
proves (1). In particular, either odd-exponent bases above
\(X_*\) carry log weight at least \(3W/8\), or odd exponents
at least \(Q\) carry log weight at least
\((3\log3/8)(Q/\log Q)W\). If every odd repeated base is at
most \(X_*\) and every odd repeated exponent is less than \(Q\),
the entire lower bound in (1) must come from large simple donors.

The same cut can be taken inside a strongly connected component
\(C\) of the [graph on repeated origins](erdos1052-compressed-suppliers.md#large-components-require-cycles-upstream).
If \(S\) lies in \(C\), count only physical donors in origin
groups of \(C\) in the two terms on the left of (1). If the
component's external incoming log weight is \(F_C\), its
external contribution to these columns is at most \(F_C\).
The resulting lower bound is \(3W/4-F_C\). In particular the
cut remains informative even for a component supplied from
several outside origins, provided their aggregate weight is
small compared with \(W\).

## The cut in an unbounded-least-repeat family

Take \(h=0\), modulus \(8\) and residue \(7\) in the progression
sieve. Its compatibility condition holds and it gives an actual
set of even-exponent receivers \(q\equiv7\pmod8\) with
\(e_q>q^B\) and reciprocal mass \(\gg\log r\), where \(r\) is
the least repeated odd prime. The result holds for integers
\(B\) up to a fixed positive power of \(r\). Fix a sufficiently
small absolute \(\eta>0\) and put \(Q=\exp(r^\eta)\).
Mertens' estimate for all primes through \(Q\) gives at most
\(\eta\log r+O(1)\) reciprocal mass there. After removing those
primes, the remaining set \(S\) still has reciprocal mass
\(\gg\log r\). Thus
\[
 W\ge Q^{B+1}\log Q\sum_{q\in S}1/q
    \gg Q^{B+1}\log Q\log r.
\]
Choosing \(B\) to grow as an allowed positive power of \(r\),
(1) is an unconditional odd-phase supply alternative on every
large-\(r\) solution. Both terms concern the full incoming
valuations into the actual receivers, including contributions
from rows outside the low-phase incidence sieve's block range.

There is a complementary return requirement from the odd-phase
donor set. Let \(\mathcal O=\{p:e_p\text{ odd}\}\). Sum the
incoming and outgoing raw odd log weights over \(\mathcal O\).
Internal weights cancel, and each odd row sends strictly less
than its own \(H_p\). If every receiver in \(S\) has even
exponent, then \(W\) is among the outgoing weights from
\(\mathcal O\) to the even-exponent rows. Thus the incoming
weight into \(\mathcal O\) from the binary origin and even
origins must exceed \(W\). An even-exponent donor can only send
to an odd base \(p\equiv1\pmod4\), by the order condition.
Consequently
\[
 \sum_{\substack{e_p\text{ odd}\\p\equiv1\bmod4}}H_p
 > W-\log(2^a+1).
\]
More generally, for any \(j\ge1\), subtracting the total log
weight of the even sources with \(1\le v_2(e_p)<j\) gives
\[
 \sum_{\substack{e_p\text{ odd}\\p\equiv1\bmod 2^{j+1}}}H_p
 > W-\log(2^a+1)-\sum_{1\le v_2(e_p)<j}H_p.
\]
Indeed a source of phase at least \(j\) sends only to primes
congruent to one modulo \(2^{j+1}\). These bounds require a
large compensating odd-phase receiver mass whenever the seed
and lower even phases cannot carry most of the return. They
leave open solutions in which the large odd-source budgets in
(1) and the compensating return budgets both grow.
