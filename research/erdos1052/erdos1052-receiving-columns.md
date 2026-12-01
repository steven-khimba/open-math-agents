# Many small receiving primes with large valuations

For an odd prime row \(x\), put \(X=x+1\) and
\[
 Y(X)=\exp\!\left(\frac{\log X}{(\log\log X)^2}\right).
\]
We work at sufficiently large \(X\), where \(Y\) is increasing.
The charge of a set of rows is \(\sum_x 1/(x+1)\). A set has
vanishing tail uniformly if the supremum of its charge over
\(x>H\), taken over all solutions when the set depends on a
solution, tends to zero as \(H\) grows.

## Two bounds for shifted primes

The following two exceptional sets have vanishing charge tails
even among all primes \(x\).

1. The odd part of \(x+1\) supported on primes up to \(Y(X)\)
   has logarithm at least \(\log X/\sqrt{\log\log X}\).
2. The number of distinct primes above \(Y(X)\) dividing
   \(x+1\) is at least \(c\log\log X\), for any fixed \(c>0\).

To prove the first bound, work in a dyadic block \(Z\le x<2Z\)
and use the cutoff \(y=Y(2Z+1)\). Sum
\(\sum_{3\le p\le y}v_p(x+1)\log p\) over primes in the block.
For \(p^j\le\sqrt Z\), the
[Montgomery–Vaughan Brun–Titchmarsh bound](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)
bounds each prime count by \(O(Z/(\varphi(p^j)\log Z))\).
Summing \(1/\varphi(p^j)\ll1/p\) over \(j\) and then
using \(\sum_{p\le y}\log p/p\ll\log(2y)\) gives
\(O(Z\log(2y)/\log Z)\).
For \(p^j>\sqrt Z\) with \(p^j\le2Z+1\), counting all
integers in the progression gives a total for each \(p\) of
\(O(\sqrt Z+\log Z/\log p)\). Summing with weights \(\log p\)
costs \(O(y\sqrt Z)\).
Divide the combined estimate by \(Z\) and by the threshold
\(\asymp\log Z/\sqrt{\log\log Z}\). The charge in this block is
\[
 O\!\left(\frac{1}{\log Z(\log\log Z)^{3/2}}+Z^{-1/4}\right),
\]
since \(y\le Z^{1/4}\) for sufficiently large \(Z\).
The sum over dyadic blocks converges.

For the second bound, work in the same block with \(y=Y(Z)\).
If \(x+1\) has at least \(K=\lfloor c\log\log Z\rfloor\)
distinct prime factors above \(y\), then the product of the
\(j=\lfloor K/2\rfloor\) smallest among any \(K\) of them is
at most \((2Z+1)^{1/2}\). Indeed, its logarithm is at most
half the logarithm of the product of the \(K\) factors.
For each such product \(b\) apply Brun–Titchmarsh to the
progression \(-1\bmod b\). Summing the upper bounds and then
allowing all products of \(j\) distinct primes in
\((y,2Z+1]\) gives a block charge at most
\[
 \frac{C}{\log Z}\frac{1}{j!}
 \left(\sum_{y<p\le2Z+1}\frac{1}{p-1}\right)^j .
\]
By the Chebyshev bound and partial summation, the prime sum
is \(O(1+\log(\log(2Z+1)/\log y))=O(1+\log\log\log Z)\).
Since \(j\asymp_c\log\log Z\), Stirling's lower bound
\(j!\ge(j/\mathrm e)^j\) shows that the block charge is
\(O_{c,A}((\log Z)^{-A})\) for any fixed \(A>0\).
Taking \(A>1\) gives convergence over the dyadic blocks.

## Application to the repeated-column localisation

Let \(d\) be the odd part of \(x+1\) and \(q\) its largest
prime factor. Consider the class of rows described by
[Nuxy1's supplier-row localisation](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt)
where \(X\le d^2\) and there are at least \(c\log\log q\)
distinct repeated nonseed primes in \(d\) with \(p^2\le d\)
for some fixed \(c>0\). Only these two restrictions from the
localisation enter the argument below.

If \(q\le Y(X)\), the entire \(d\) would count towards
the small-prime log weight, and \(\log d\ge\tfrac12\log X\).
So this case is exceptional by the first bound. Otherwise
\(\log\log q\ge\log\log X-2\log\log\log X\), and outside
the second exceptional set at least \(\tfrac c4\log\log X\)
of the specified repeated primes lie below \(Y(X)\).

For those small receiving primes, use the
[normalised valuation ledger](erdos1052-donor-height.md#uniform-small-column-consequence).
For any fixed \(\delta>0\), and arbitrarily small \(t>0\),
the rows where any column fails
\[
 V_p>\frac{tX}{p(1+\log p)^\delta}
\]
have total charge at most
\(t\sum_{p\ \mathrm{odd}}1/[p(1+\log p)^\delta]\), uniformly
in the solution. For any \(\varepsilon>0\), the displayed
lower bound exceeds \(X^{1-\varepsilon}\) once \(X\) is
large enough, uniformly for \(p\le Y(X)\).

Consequently, outside a set of uniformly vanishing tail
charge, rows in this class have at least
\(\tfrac c4\log\log X\) small repeated receiving primes with
seed-subtracted valuations \(V_p>X^{1-\varepsilon}\).
All factors below \(Y(X)\) together nevertheless account for
a vanishing fraction of \(\log X\). This localises the
many-column obstruction to unusually large valuations
at small prime bases. It leaves open a uniform charge
bound for the resulting rows.
