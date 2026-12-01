# Infinite transfer exclusions from the residual abundance cap

Write \(P_x=\prod_{3\le p\le x}p\), over odd primes, and
\(W(T)=T/2^{\lfloor\log_2T\rfloor}\). For each prime
\(x\ge2^{40}\), at least one of the seven transfers
\(T_x=3^jP_x^4\), \(0\le j\le6\), has \(W(T_x)\le9/8\).
Every such choice is **impossible as a binary transfer in every
phase**. Transfers for distinct prime \(x\) have distinct supports.
The proof has no bound on binary exponents, forks, or terminals.
The [exact replay](erdos1052-residual-primorial-bound.py)
checks the finite inequalities used below.

## The cost cap on powers of three

The [residual cost cap](erdos1052-residual-transfer-nine.md#maximizing-abundance-under-the-dyadic-cost-bound)
excludes precisely the exponents 2 and 7 among \(T=3^u\).
The eleven optional simple bases
\[
 5,7,11,13,17,19,29,37,41,53,61
\]
have combined dyadic cost 15 and abundance
\(699795210240/345759596039>2\). Add a repeated even power of
3 of exponent at least \(u\) at cost one. For every \(u\ge10\),
the cost budget \(1+\lfloor u\log_2 3\rfloor\) is at least 16.
The relaxation therefore allows abundance above 2, whereas
the required residual abundance \(2/W(3^u)\) is below 2. At
\(1\le u\le9\), the finite cap verifies exactly the two
exclusions. This identifies the full range of that particular
relaxation on powers of 3.

## An effective family with all small bases present

Let \(T=3^jP_x^4\) with \(0\le j\le6\). Every odd prime at most \(x\)
is a mandatory repeated residual base of exponent at least
four. The product of its abundance factors is at most
\(54/53\), since
\[
 \sum_{p\text{ odd}}p^{-4}
 \le \sum_{n\ge1}(2n+1)^{-4}
 \le 3^{-4}+\int_1^\infty(2t+1)^{-4}\,dt=1/54.
\]
Here and below, a total reciprocal mass \(s<1\) bounds the
product of the corresponding abundance factors by \(1/(1-s)\),
using \(1+t\le(1-t)^{-1}\) and
\(\prod_i(1-t_i)\ge1-\sum_i t_i\).

The elementary estimate \(\vartheta(x)\le2x\log 2\) follows
by induction on the integer argument. For \(2m\), the primes
in \((m,2m]\) divide \(\binom{2m}{m}\le2^{2m}\).
For \(2m+1\), the primes in \((m+1,2m+1]\) divide
\(\binom{2m+1}{m}\le2^{2m}\), since the two equal middle
coefficients sum to at most \(2^{2m+1}\). Applying induction
at \(m\) and \(m+1\), respectively, gives the estimate.
Thus \(\log_2 T<8x+10\) and the residual cost budget is at most
\(8x+10\).

For any integer \(y\ge x\), the number of primes in
\((y,2y]\) is at most \(2y\log 2/\log y\), by the same
binomial bound. The sum of their reciprocals is therefore
at most \(2/\log_2 y\). The seven dyadic intervals from
\(x\) through \(128x\) contribute at most \(7/20\) when
\(x\ge2^{40}\). Beyond \(128x\), there are at most \(8x+10\)
residual bases, giving a reciprocal sum of at most
\(69/1024\). The product of all residual abundance factors
is consequently at most
\[
 \frac{54/53}{1-7/20-69/1024}<\frac{16}{9}.
\]
In the sorted list of mantissas of \(3^0,\ldots,3^6\), the
ratio of successive entries, including the wrap from the last
entry to two, is at most \(9/8\). Multiplying by \(P_x^4\)
rotates the logarithms modulo one and preserves the gaps.
The smallest resulting mantissa is therefore at most \(9/8\).
This choice of \(T_x\) requires residual abundance at least
\(16/9\), a contradiction.

## The asymptotic cap across a larger family

More generally, let integer \(x\) tend to infinity, suppose all
odd primes through \(x\) divide
\(T_x\) and \(\log T_x\le x^{1+o(1)}\). Then the residual
abundance is at most \(12/\pi^2+o(1)\). If the valuation at
each fixed odd prime tends to infinity, the upper bound is
\(1+o(1)\).

Indeed, let \(b=1+\lfloor\log_2 T_x\rfloor\) and choose
\(y=\max(x,b\log x)\). The dyadic intervals between \(x\)
and the first dyadic endpoint at least \(y\) number
\(o(\log x)+1\). Their reciprocal sum is \(o(1)\), by the
same estimate \(2/\log_2 x\) per interval. Above that endpoint,
the at most \(b\) residual bases contribute at most
\(b/y\le1/\log x\). Thus every base greater than \(x\),
mandatory or optional, contributes a combined factor \(1+o(1)\).
The mandatory bases at most \(x\) contribute at most
\[
 \prod_{p\text{ odd}}(1+p^{-2})
 =\frac{\zeta(2)}{(1+2^{-2})\zeta(4)}=\frac{12}{\pi^2}.
\]
If their valuations at fixed primes grow, their excess over
one tends to zero by domination by \(\sum p^{-2}\).

For example, let \(x\) run through the primes and consider
the blocks of transfers
\[
 T_{x,j}=P_x^{\lceil\log x\rceil}3^j,
 \qquad 0\le j\le\lfloor x\rfloor.
\]
Here \(\log T_{x,j}=O(x\log x)\) and the valuations at every
fixed odd prime tend to infinity, uniformly in \(j\).
For any fixed \(1<w<2\), all sufficiently large blocks have
no possible transfer with \(W(T_{x,j})\le w\), since that would
require residual abundance at least \(2/w>1\). The proportion
of such indices \(j\) tends to \(\log_2 w\): the fractional
parts of \(\log_2 T_{x,j}\) are a rotation by the irrational
\(\log_2 3\). The geometric-sum bound for each nonzero Fourier
mode is uniform in the starting phase, so the equidistribution
holds even as \(P_x\) varies. Letting \(w\) tend to two shows
that the proportion excluded **within these blocks** tends
to one.
