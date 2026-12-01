# Omitted prime mass and the simple-3 seed constraint

When most small odd primes divide the binary transfer, the
residual group may lack sufficient reciprocal prime mass to
reach its required abundance. The bound below gives a general
necessary condition. Omitting the Fermat divisors that could
prevent the seed from supplying simple 3 then gives a different
infinite family of transfer exclusions. The
[exact replay](erdos1052-residual-omitted-prime-mass.py) checks
the factorisations, rational bounds and finite mantissa gaps.

## The necessary condition

Let \(T>1\) be odd binary transfer, \(W\) its dyadic mantissa,
and \(b=1+\lfloor\log_2T\rfloor\) the residual dyadic cost.
Let \(\mathcal B\) be any set of primes known to be simple in
the binary forest. For an integer \(x\ge3\), define
\[
 M_x=\sum_{\substack{3\le p\le x\\p\nmid T,\ p\notin\mathcal B}}\frac1p,
 \qquad
 R_x=\sum_{\substack{p\le x\\p\mid T}}p^{-\max(2,v_p(T))},
\]
where both sums are over primes. For every integer \(K\ge0\),
a solution must satisfy
\[
 \log(2/W)\le M_x+R_x+\frac{2K}{\log_2 x}+\frac{b}{2^Kx}.
\]
Here \(\log\) denotes the natural logarithm. A residual base
dividing \(T\) has exponent at least \(\max(2,v_p(T))\), and
each other residual base contributes at most \(\log(1+1/p)\le1/p\).
The bases are distinct, and those in \(\mathcal B\) cannot
contribute. The binomial coefficient bound for primes in
\((y,2y]\) gives at most \(2/\log_2 y\) reciprocal mass in
that interval. Use \(K\) such intervals above \(x\), followed
by at most \(b\) bases beyond \(2^Kx\).

In particular, at \(x=b\ge3\), taking
\(K=\lceil\log_2\log_2 b\rceil\) gives
\[
 M_b\ge \log(2/W)-R_b-\frac{2K+1}{\log_2 b}.
\]
Along a sequence where \(W\le w<2\) and the positive valuations
at each fixed prime tend to infinity,
\(R_b=o(1)\) by comparison with \(\sum p^{-2}\). Such a
sequence needs at least \(\log(2/w)-o(1)\) reciprocal mass
from small omitted primes outside the binary forest.

## Omitting Fermat factors that could absorb the supply of 3

Write \(F_s=2^{2^s}+1\) and let \(\mathcal F_-\) consist of
the prime divisors \(q\equiv2\pmod3\) of all \(F_s\) with
\(s\ge1\). Suppose the transfer omits both 3 and every prime
in \(\mathcal F_-\). If the binary exponent is odd, the seed
supplies simple 3. If it is even with dyadic part \(2^s\), the
seed is divisible by \(F_s\equiv2\pmod3\). Some prime divisor
of that factor is in \(\mathcal F_-\), so it must be simple
and its successor supplies simple 3. If either supply were to
a repeated base, 3 or the omitted Fermat divisor would occur
in the transfer. Hence simple 3 belongs to the binary group
in every phase and cannot contribute to residual abundance.
The seed condition already excludes \(W\le4/3\).

We bound the abundance product over the remaining omitted
small bases by bounding it over all of \(\mathcal F_-\).
Through level 5, the only such primes are
\(5,17,257,65537,641\). For \(s\ge6\), the order of 2 modulo
a prime divisor of \(F_s\) is \(2^{s+1}\). Such a prime is
\(1\pmod8\), so 2 is a quadratic residue and its order divides
\((q-1)/2\), giving \(q\equiv1\pmod{2^{s+2}}\).
If \(r\) such primes have residue \(2\pmod3\), their product
divides \(F_s\), so \(r(s+2)\le2^s\). The primes have form
\(1+2^{s+2}t\), with the positive integers \(t\) all in one
nonzero residue class modulo 3. Summing over the first \(r\)
possible values of \(t\) and comparing with an integral gives
\[
 \sum_{\substack{q\mid F_s\\q\equiv2\bmod3}}\frac1q
 \le \frac{1+(\log(3r))/3}{2^{s+2}}
 \le \frac{1+s/4}{2^{s+2}}
\]
when \(r>0\). The last inequality uses \(3r\le2^s\) and
\(\log2<3/4\). Summing levels \(s\ge6\) gives \(11/512\).
Consequently their full abundance product is bounded by the
rational number
\[
 B=\frac{\prod_{q\in\{5,17,257,65537,641\}}(1+q^{-1})}{1-11/512}
 <\frac{200}{153}.
\]

## Transfer families with the remaining small bases present

Let the integer \(x\) grow and suppose every odd prime through
\(x\) outside \(\{3\}\cup\mathcal F_-\) divides \(T_x\), while
\(T_x\) omits \(\{3\}\cup\mathcal F_-\) and
\(\log T_x\le x^{1+o(1)}\). The same dyadic estimate as in the
[primorial bound](erdos1052-residual-primorial-bound.md#the-asymptotic-cap-across-a-larger-family)
makes the total contribution from bases greater than \(x\)
at most \(1+o(1)\). The small mandatory bases all have exponent
at least two. Their abundance is at most
\[
 C=\frac{\prod_{7\le p\le101,\ p\ne17}(1+p^{-2})}
 {1-103^{-2}-1/206},
\]
where the product uses primes. The numerator covers every
eligible mandatory base through 101, and the denominator
bounds the reciprocal-square sum over all odd integers beyond
101 by its first term plus an integral. The exact inequality
\(BC<40/29\) therefore excludes \(W\le29/20\) for sufficiently
large \(x\). If every fixed eligible prime has transfer
valuation tending to infinity, the mandatory product is
\(1+o(1)\), so \(B<200/153\) excludes \(W\le153/100\).

At dyadic part 2, the seed also supplies simple 5, since
5 is omitted from the transfer. Removing its factor \(6/5\)
from the residual bound increases the two excluded upper
mantissas to \(87/50\) and \(459/250\), respectively. These
are phase-specific conclusions; the earlier windows apply
in every binary phase.

Let \(Q_x\) be the product of the eligible odd primes through
\(x\). Taking \(T=Q_x7^j\) or
\(T=Q_x^{\lceil\log x\rceil}7^j\), with \(0\le j\le x\),
gives examples of both families. The phase shift
\(j\log_2 7\) is uniformly equidistributed as the block length
grows, including when its starting phase varies. Thus the new
windows above \(4/3\) occupy limiting fractions
\(\log_2(87/80)\) and \(\log_2(459/400)\) of these respective
blocks. The fractions refer to the displayed blocks of
transfers.

For a finite rule, take any prime \(x\equiv1\pmod3\) with
\(x\ge2^{576}\). Among \(Q_x7^j\) for \(0\le j\le25\),
some mantissa lies in \((4/3,7/5]\): the successive mantissas
of \(7^j\), including the wrap, have ratio less than \(21/20\),
and multiplying by \(Q_x\) preserves those cyclic gaps. Here
\(b\le2x+71\) by the elementary Chebyshev bound
\(\vartheta(x)\le2x\log2\). Nine dyadic intervals through
\(512x\), followed by the remaining bases, give reciprocal
mass at most \(19/512\) above \(x\). The replay verifies
\(BC/(1-19/512)<10/7\), so that chosen transfer is impossible
in every phase. The supports are distinct for distinct prime
\(x\equiv1\pmod3\), of which there are infinitely many.
