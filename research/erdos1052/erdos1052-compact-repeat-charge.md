# A compulsory repeated-column charge in the abundance limit

Fix \(B\ge1\). Consider a sequence of unitary perfect numbers with
\(a=v_2(n)\to\infty\) and bounded
\(M_{V_B}(a^{1/(2(B+4))})\), where \(V_B\) consists of odd primes
with exponent greater than \(q^B\). Along the diagonal subsequence
of exponents, the limiting odd abundance is 2 and the
[discounted valuation matrix](erdos1052-exponent-capacity-sieve.md#compactness-of-the-discounted-valuation-matrix)
converges in \(\ell^1\).

Write \(e_q^*\in\{0,1,2,\ldots,\infty\}\) for the limiting odd
prime exponent. Let
\[
 A_R=\prod_{2\le e_q^*<\infty}(1+q^{-e_q^*}),
 \qquad
 C=\sum_{\substack{e_w^*=1\\ e_q^*\ge2}}
          \frac{v_q(w+1)}{w+1},
\]
where \(w\) and \(q\) range over odd primes and \(e_q^*\ge2\)
includes \(e_q^*=\infty\). Thus \(C\) counts the discounted odd
valuation sent by retained simple rows into repeated columns,
including bases whose prime-power components escape. This is the
limit of the same statistic on the finite solutions. The row and
column indicator functions stabilise on each finite set of
entries, and the \(\ell^1\) convergence bounds the omitted sum.

Let \(\eta=1/20000000000\) be the
[pure-forest abundance gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).
Then
\[
  2\ \le\ (2-\eta)A_R\exp\!\left(6\log(3/2)\,C\right).
\]
In particular, if every repeated prime-power component escapes
every fixed size cutoff, then \(A_R=1\) and
\[
 C\ \ge\ \frac{\log(2/(2-\eta))}{6\log(3/2)}\ >0.
\]
There must be a fixed simple prime \(w\) in the limit that supplies
a fixed odd prime \(q\) whose exponent tends to infinity. This
excludes an abundance-2 limit comprised only of simple factors
whose odd successors remain among those factors, even with
arbitrarily many infinite ancestor paths.

## Removing the charged rows

An odd prime dividing a retained simple successor \(w+1\)
has positive limiting exponent. If that exponent is one, its
valuation in the successor is one and no other retained row can
supply it. These properties follow from the finite valuation
balance and eventual membership of the finitely many relevant
rows. The simple edges thus define a forest, possibly with
infinite upward paths.

Remove each simple row whose successor hits a repeated column,
and all its ancestors along the unique upward simple path.
A surviving simple row supplies no repeated column. Its simple
children survive, since supplying a removed child would put it
on a removed ancestor path. The surviving forest is pure.
Its abundance is at most \(2-\eta\). In the finite case its
abundance is below 2 because the full limit is 2, unless the
whole limit is a finite pure forest of abundance 2. That
equality is impossible: the 2-adic valuation of a finite
product of the simple abundance factors is at least the number
of factors, while a single odd factor has abundance below 2.
In the infinite case the pure-forest gap applies directly.

For each removed charged row \(w\), its upward simple path
has abundance at most \((w+1)/(w-1)\) by the unary path bound,
which also holds if a parent has other children. Since 3 has
no odd successor divisor, the starting prime satisfies \(w\ge5\).
For \(t>0\), the function \((t+2)\log(1+2/t)\) decreases,
as its derivative is \(\log(1+2/t)-2/t<0\). Consequently
\[
  \log\frac{w+1}{w-1}\le\frac{6\log(3/2)}{w+1}.
\]
Summing over the removed paths can overcount their intersections.
Every starting row contributes at least \(1/(w+1)\) to \(C\).
The removed simple abundance therefore has logarithm at most
\(6\log(3/2)\,C\), which proves the inequality.
