# Fixed-support abundance gaps without a terminal cap

Let \(T\) be odd transfer from the binary group and let
\(W=T/2^{\lfloor\log_2T\rfloor}\). The table gives gaps \([L,U)\) in the
simple forest abundance. The listed primes form the exact support of \(T\).
Their exponents and the number of simple rows, forks and terminals are
arbitrary. The [exact replay](erdos1052-uncapped-terminal-tail.py) checks
all 13 gaps.

| Prime support | \(L\) | \(U\) |
| --- | ---: | ---: |
| 7 | 1.186 | 1.331 |
| 17 | 1.091 | 1.141 |
| 47 | 1.066 | 1.141 |
| 97 | 1.071 | 1.141 |
| 257 or 641 | 1.061 | 1.141 |
| 7, 641 | 1.211 | 1.331 |
| 17, 641 | 1.101 | 1.141 |
| 47, 97 | 1.096 | 1.141 |
| 257, 641 | 1.061 | 1.141 |
| 17, 257, 641 | 1.101 | 1.141 |
| 97, 257, 641 | 1.096 | 1.141 |
| 7, 17, 257, 641 | 1.281 | 1.331 |

For every row, \(T>65\) excludes \(L+0.011\le W\le U\).
Indeed \(1+2^{-a}\) converts simple abundance to \(W\), and the
[transfer bound](erdos1052-unbounded-five-unary-gaps.md#from-an-abundance-gap-to-nonexistence)
gives \(T\le2^a+1\). The gap then forces \(2^a<L/(W-L)<128\).
For \(T=7^e\), this window lies inside the obstruction \(W\le4/3\)
already forced by the binary seed. The
[seed-normalized gaps](erdos1052-seed-normalized-gaps.md) use the
terminal tail after removing forced seed components to obtain a
new upper window \(9453/5000\le W<2\).

## The unseen terminal tail

At a prefix with simple abundance \(A<L\), the
[chain partition for forks](erdos1052-unbounded-return-forests.md#the-horizon-with-forks)
gives at most one future chain attached to each visible root, and one
chain for each unseen terminal. If every future row lies above
\(H=2^J-2\), the chain deficit of a chain starting at \(w\) is at
most \(2/(w+1)\). Visible roots contribute at most \(2r/2^J\) in
total. An unseen terminal has a successor \(w+1=2^uM\) with \(u\ge1\)
and \(M\) supported on the \(k\) designated primes. In a block
\([2^j,2^{j+1})\), their exponent vectors have sum at most \(j\),
and for each such vector at most one \(u\) lands in the block. The
number of possible successors is therefore at most \(\binom{j+k}{k}\).

The replay enumerates possible terminal primes up to a higher dyadic
cutoff and adds the bound
\[
\sum_{j\ge N}\frac{2\binom{j+k}{k}}{2^j}
  =\frac{4}{2^N}\sum_{i=0}^k\binom{N+k}{i}
\]
for the remaining tail. The identity follows by Vandermonde's identity
and \(\sum_{t\ge0}\binom{t}{i}2^{-t}=2\). The total deficit tends to
zero as \(J\) increases. Once it is below \(1-A/L\), the first future
row must be at most \(H\) in any continuation reaching \(L\). The
replay prunes each child subset whose product already exceeds the
horizon divided by two. Every remaining smooth part and dyadic
factor below the horizon is considered. The search exhausts each
listed interval using exact rational arithmetic.

## Extra large receiving primes with small reciprocal mass

The result at 7 extends to any transfer supported on \(\{7\}\cup R\)
where 7 divides \(T\), the primes in \(R\) exceed 4,096 and
\(\prod_{q\in R}q/(q-1)\le1001/1000\). In this case no unitary
perfect number has \(121/100\le W\le1331/1000\) and \(T>65\).

Delete each supplier of a prime in \(R\) and its simple ancestors.
Start the deleted paths at the lowest suppliers. They are incomparable,
so each can be assigned a distinct descendant terminal. The path
starting at \(p\) has deficit at most \(2/(p+1)\), bounded both by
\(1/4096\) and by \(2/(w+1)\) for its assigned terminal \(w\).
The product of the retained factors of these bounds is at least
one minus their sum, including when paths overlap.

For assigned terminals with successor supported only on 2 and 7,
use \(1/4096\) for the eight possible terminals below the cutoff
and the certified terminal tail for successors at least \(2^{12}\).
For the other terminals, sum \(2/(w+1)\) over all smooth successors
with a factor in \(R\). The geometric series contributes at most
\(2(7/6)(1001/1000-1)=7/3000\). The replay verifies that the sum of
these three bounds gives retained abundance strictly greater than
1.186 whenever the original abundance is at least 1.2. The retained
forest uses only transfer to 7, giving an enlarged abundance gap
\([1.2,1.331)\). The same conversion gives the claimed window.
