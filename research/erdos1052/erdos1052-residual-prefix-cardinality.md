# Residual cardinality and dyadic cost concentration

Let \(T>1\) be odd binary transfer and let \(b=1+\lfloor\log_2T\rfloor\),
\(s=\omega(T)\), and \(k\) be the number of residual components.
The ordered residual abundance identity and a lower bound for
linear forms in logarithms give the necessary condition
\[
 k\ge
 \frac{\log(1+\log T)}{\log M_T},
 \qquad
 M_T=2^{6s+33}(1+\log b)\prod_{p\mid T}\log p.
 \tag{1}
\]
Here \(\log\) denotes the natural logarithm. In particular:

- For a fixed finite transfer support \(S\),
  \(k\ge \log b/(\log\log b+O_S(1))\) as \(T\) grows.
  This applies to all powers of any fixed odd prime without
  a restriction on mantissa, binary exponent or forest shape.
- Uniformly over transfers whose greatest prime factor is at
  most \(\exp((\log b)^A)\) for a fixed \(A>0\),
  \(k\gg_A\sqrt{\log b/\log\log b}\).

Separate elementary inequalities below quantify the odd supply
needed when a small set of repeated rows carries the dyadic cost.

## The prefix argument with logarithmic heights

Sort the residual prime powers \(w_1<\cdots<w_k\), define
\(A_i=\prod_{j\le i}(1+1/w_j)\), and put
\(S_i=1+\sum_{j\le i}\log(w_j+1)\). The rational logarithmic
height of \(A_i\) is at most \(S_i-1\). By the
[residual abundance identity](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite),
for \(i<k\) the nonzero linear form
\[
 \Lambda_i=b\log 2-\sum_{p\mid T}v_p(T)\log p-\log A_i
           =\sum_{j>i}\log(1+1/w_j)
\]
satisfies \(0<\Lambda_i\le(k-i)/w_{i+1}\). Apply
[Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314)
over \(\mathbb Q\) and use its constant bound \(2^{6n+20}\),
where \(n\le s+2\) is the number of logarithms. The
coefficient bound \(B^*\) is at most \(b\). The respective
height bounds are 1 for 2, \(\log p\) for the fixed primes
in the expression, and \(S_i\) for \(A_i\). If \(A_i=1\),
omit its logarithm. The corollary allows dependencies between
the remaining logarithms. It gives
\[
 -\log\Lambda_i\le
 2^{6s+32}(1+\log b)\left(\prod_{p\mid T}\log p\right)S_i
 =\frac{M_T}{2}S_i.
\]
Since \(k\le b\), we have
\(w_{i+1}\le b\exp(M_TS_i/2)\), and therefore
\[
 S_{i+1}\le S_i+\log(2b)+(M_T/2)S_i\le M_TS_i.
\]
Induct from \(S_0=1\). Each mandatory base \(p\mid T\)
appears to exponent at least \(v_p(T)\), so \(T\) divides
the product of all residual row values. Consequently
\(1+\log T\le S_k\le M_T^k\), proving (1).

For fixed support, \(\log M_T=\log\log b+O_S(1)\) and
\(\log(1+\log T)=\log b+O(1)\). Under the displayed smoothness
condition, use \(s\le k\) and
\(\sum_{p\mid T}\log\log p\le A s\log\log b\) to get
\(\log M_T\ll_A k\log\log b\). More generally, (1) implies
that with \(k\) bounded and \(T\) growing, the largest prime
factor of \(T\) must satisfy
\[
 \log P^+(T)\gg_k \frac{b^{1/k^2}}{(\log b)^{1/k}}.
\]
Indeed \(M_T\ll_k (1+\log b)(\log P^+(T))^k\), and (1)
requires \(M_T\ge(1+\log T)^{1/k}\).

## Unpaid odd mass when one or two repeated rows carry the cost

Take any proper set of already accounted residual rows. For
these rows let \(P\) be the product of their prime powers and
\(Q\) the product of their odd successors, the latter obtained
by removing the full power of 2 from each successor. Put
\(g=\gcd(P,TQ)\), \(H=P/g\), and \(D=TQ/g\), and let \(h\) be
the remaining dyadic cost. The remaining abundance in lowest
terms is \(2^hH/D\). The prime power factors in \(H\) are exactly
the valuations at accounted bases still owed by the other rows.

If \(r\) rows remain and \(w\) is their smallest value, their
abundance is at most \((1+1/w)^r\). Bernoulli's inequality
on the reciprocal gives
\[
 w+1\le\frac{r\,2^hH}{2^hH-D}\le r\,2^hH.
 \tag{2}
\]
The first denominator is a positive integer. This is the
[ordered denominator bound](erdos1052-fermat-exponent-horizons.md#ordered-bounds-from-the-abundance-equation)
with any dyadic costs, and with the odd gcd removed. After
accounting for \(w=q^e\), the new odd numerator is at most
\(Hw/q^{v_q(T)}\): before adding that row, \(q\) is absent
from \(P\), and its transfer valuation is still in \(D\), so
it cancels when \(w\) moves to the numerator.

A repeated row of dyadic cost \(c\ge2\) has an odd exponent
\(e\ge3\) and \(q\ge2^c-1\). If just one such row is left,
with cost \(h\), its normalized numerator is its odd successor,
so
\[
 H=\frac{w+1}{2^h}\ge\frac{(2^h-1)^3}{2^h}.
\]
If two such rows \(w_1=q_1^{e_1}\le w_2\) are left with
costs \(c_1,c_2\), put \(E=\log_2 H\) and \(h=c_1+c_2\).
The first bound in (2) and
\(\log_2 w_j\ge3c_j-3\) give
\(3c_1-3\le h+E+1\). The last-row bound using the new odd
numerator gives
\(3c_2-3\le c_2+h+2E+1-v_{q_1}(T)\log_2 q_1\).
Adding the two resulting upper bounds on \(c_1,c_2\) yields
\[
 E\ge\frac{h-20+3v_{q_1}(T)\log_2 q_1}{8}.
\]
Thus a pair of costly repeated rows needs a comparably large
unpaid odd mass elsewhere. The argument allows the pair to
be anywhere among the residual rows, since the accounted
set may be their complement.

## A supply cut for optional high-cost bases

Take any subset \(J\) of residual rows, of dyadic cost \(C_J\).
Write \(T_J=\prod_{q\in J}q^{v_q(T)}\), using the bases of its
rows, and let \(I_J\) and \(O_J\) be the products of odd factors
sent across the cut into and out of \(J\), respectively.
Internal supply cancels from the subset's abundance \(A_J\):
\[
 A_J=\frac{2^{C_J}O_J}{T_J I_J}.
\]
For a nonempty subset, \(A_J<2\), giving an incoming-supply
bound
\[
 T_J I_J>2^{C_J-1}.
\]
In particular, when none of the bases in \(J\) divides \(T\),
the other residual rows have total logarithmic height greater
than \((C_J-1)\log 2\). The same argument applies when the
other rows have small total dyadic cost. If \(C_J\ge b-d\) with \(d\ge1\)
and \(T_J=1\), at least one other row exceeds
\(2^{(C_J-1)/d}\).

For example, consider an unbounded family with at most \(K\)
residual rows and \(P^+(T)=T^{o(1)}\). On a subsequence take
limits of all normalized costs \(c/b\). The rows with
positive limits carry \((1-o(1))b\) cost. Their bases are at
least \(2^c-1\), so they are absent from the transfer support.
The cut then forces a different row with dyadic cost \(o(b)\)
and logarithmic height \(\gg_K b\). If the transfer mantissas
stay below \(2-\delta\) for some \(\delta>0\), there must also
be a bounded row to supply the fixed abundance excess.
Thus concentration of dyadic cost at high rows still requires
substantial height among the low-cost rows.
