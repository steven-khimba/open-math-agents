# Synchronized periodic approximations and rational ray gain

Let \(k\ge2\), and write the irrational mantissas of \(k\) pure prime rays as \(\lambda_i=p_{i,0}-x_i\), where \(x_i\) has as binary digits the marks at later ordinary vertices. This note uses only the individual irrationality of \(\lambda_i\). The rays may have different starts, unrelated prefixes, unbounded gaps, and isolated tails as in the actual prime setting.

Suppose there is a sequence of the following simultaneous repetitions. In ray \(i\), after a binary prefix of length \(u_i\), the next \(L_i\) bits agree with infinite repetitions of a nonempty binary word \(V_i\). Let \(D_i\) be the reduced denominator of the purely periodic fraction \(0.\overline{V_i}\), an odd integer. Set \(M=\min_i(u_i+L_i)\). Assume
\[
 M-\sum_i u_i-\sum_i\log_2D_i\longrightarrow+\infty.
\]
If the reduced odd denominators \(D_i\) in each tuple have the same prime support, then \(\prod_i\lambda_i\) is irrational. In particular this applies when all rays repeat the same block \(V\) of length \(v\), including cyclic rotations of a common block. A sufficient condition in this case is
\[
 \min_i(u_i+L_i)-\sum_i u_i-kv\longrightarrow+\infty.
\]
No recurrence of an entire infinite word is assumed. The long repeated blocks may start at positions escaping to infinity in every ray.

More generally, rationality under the displayed approximation hypothesis requires the following product to tend to infinity:
\[
 U=\prod_{i=1}^k\prod_{r\mid D_i,\ r\nmid D_j\text{ for some }j}r^{v_r(D_i)}.
\]
It counts powers of those odd denominator primes that are absent from at least one other denominator and therefore could cancel against that other numerator. The criterion above is the special case \(U=1\).

## Proof

Replace the fractional part of each mark value after its prefix by \(0.\overline{V_i}\) to obtain the rational mantissa \(\lambda_i^*\). It has reduced odd denominator exactly \(D_i\), since concatenating a finite binary prefix only introduces a power of 2 in the denominator and an integer addition. Its full denominator divides \(2^{u_i}D_i\). Moreover \(|\lambda_i-\lambda_i^*|\le2^{-u_i-L_i}\). All approximants stay in fixed bounded positive intervals for sufficiently large tuples. Consequently their product differs from \(\prod_i\lambda_i\) by at most \(C2^{-M}\) for a fixed \(C\).

If \(\prod_i\lambda_i=R\in\mathbb Q\), any unequal rational product of the approximants differs from \(R\) by at least
\[
 \bigl(\operatorname{den}(R)\,2^{\sum_i u_i}\prod_iD_i\bigr)^{-1}.
\]
The approximation hypothesis eventually makes the upper error strictly smaller. Hence the approximant products equal \(R\) exactly.

Every odd prime that divides all \(D_i\) is coprime to every reduced numerator. Its full multiplicity in \(\prod_iD_i\) therefore survives in the reduced denominator of \(R\). If \(U\) were bounded on an infinite subsequence, all \(D_i\) would be bounded there, since \(\prod_iD_i\le U\operatorname{den}(R)\). Pass to a subsequence so each \(D_i\) is fixed. Write
\[
 \lambda_i^*=\frac{a_i 2^{z_i}}{D_i},\qquad a_i\text{ positive and odd},\quad z_i\in\mathbb Z.
\]
Exact product equality fixes \(\prod_i a_i\) as the odd part of \(R\prod_i D_i\). Thus the positive integers \(a_i\) have finitely many possibilities. Each approximant is bounded above and away from zero, so the \(z_i\) have finitely many possibilities as well. This gives a finite set of rational approximants to every \(\lambda_i\), contradicting their convergence to irrational limits. It follows that \(U\to\infty\), proving all claims. A cyclic rotation of a binary periodic word multiplies its fraction modulo 1 by a power of 2, which leaves its reduced odd denominator unchanged.

For common blocks the exact product equality also gives an immediate obstruction even for one sufficiently accurate tuple: the reduced odd denominator of \(R\) would have to be \(D^k\). If \(D\) is the common denominator and \(R=2^s/B\) with \(B\) an odd prime, as in the [primitive endpoint models](infinite-sieve-ray-model.md), this is impossible for every \(k\ge2\).
