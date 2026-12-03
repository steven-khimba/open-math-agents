# A quantitative path obstruction for exact binomial packets

Let an ordinary supplier forest have root product
\((2^E+1)/M\), with \(M\) odd. For a root-to-leaf
path, let \(H\) be the product of \(M\), all other
seed roots, all odd side-child labels along the path,
and every core-prime factor in the path's shift
multipliers, including the leaf's shift. Then
\[
                         E<4H^2+2\log_2 H+2 .
\tag{1}
\]
There is no bound on the number, depth, or arity
of the side subtrees. In particular every path
in a prime-root packet pays roughly \(\sqrt E\)
in odd multiplier product, including the fixed
packet denominator and core charge. The argument
does not assume that any denominator prime is
non-Wieferich.

## Exact quotient states

At a path vertex \(p\), let \(d\) be the sum of
the shift valuations of its strict ancestors, and
let \(O\) count the same odd factors as \(H\),
but only through the strict ancestors. In particular
\(O\mid H\). Composing the upward affine maps
gives \(2^E+1=2^dOp-T\), where \(0\le T<2^dO\).
Since \(p\ge3\), this gives \(2^E+1>2^{d+1}\)
and \(d<E\). Writing \(n=E-d\), the equality
becomes
\[
             p=\frac{2^n+a}{O},\qquad 0<a\le O.
\]
Indeed \(a=(1+T)/2^d\) is a positive integer.
If \(O>1\), then \(a<O\) and \(p=\lceil 2^n/O\rceil\).
If \(O=1\), then \(p=2^n+1\).
The shift valuation of \(p+1\) is
\(v_2(a+O)\le\log_2(2O)\), since \(p\ge3\) implies
\(2^n>2O\) in the \(O>1\) case, and the same
shift bound is immediate for \(O=1,n\ge2\).
The only exception is \(O=n=1,p=3\), which is
a leaf and has no outgoing edge.

At a wholly neutral unary step the odd denominator
is unchanged and the next prime is the odd part
of \(p+1\). For \(O>1\), the identity
\(\lceil\lceil x\rceil/2\rceil=\lceil x/2\rceil\)
shows that the stationary path visits exactly
the odd values of \(\lceil2^n/O\rceil\) in its
range of exponents \(n\), in descending order.
The even intermediate quotients merely use up
extra bits in the shift.

## A small Mersenne quotient for every denominator

Fix \(O>1\) and put \(G=\operatorname{ord}_O(2)\)
and \(L=\lceil\log_2 O\rceil\). Write \(c=2O-2^L\),
so \(2\le c<O\). Let \(j\ge1\) be the least
integer with \(2^jc\ge O\); it satisfies
\(j\le L-1\). At \(n_0=L+j\) the exact quotient is
\[
 p_0=\left\lceil\frac{2^{L+j}}O\right\rceil
     = 2^{j+1}-\left\lfloor\frac{2^jc}O\right\rfloor
     = 2^{j+1}-1 .
\]
Take any prime \(\lambda\mid p_0\).
The exponent progression \(n=n_0+iG\) has
the same odd correction \(a_0\) as at \(n_0\).
Its quotients are therefore all odd and evolve
by the affine map
\[
                       x\longmapsto
           2^Gx-\frac{(2^G-1)a_0}{O}.
\]
This map is an invertible permutation modulo
\(\lambda\). If \(k\) is the cycle length of
the residue zero, then \(1\le k\le\lambda\).
Every exponent \(n_0+ikG\), \(i\ge1\), consequently
gives a composite quotient: it is divisible
by \(\lambda\) and strictly larger than \(p_0\).
Any stationary stretch must miss all these
exponents, because every odd quotient in its
range is an actual path vertex. Its length
in dyadic bits is thus strictly below
\[
      n_0+\lambda G
       \ \le\ 2L-1+(2^{j+1}-1)G <3O^2 .
\tag{2}
\]
This also gives the more precise first bound in
terms of the distance \(O-2^{L-1}\) and the
least prime factor of \(2^{j+1}-1\).
For \(O=1\), the odd quotients \(2^n+1\) are
composite at every odd \(n\ge3\). A stationary
stretch then has length at most one.

## Summing along the path

The denominator increases by a factor at least
3 on each nonstationary edge. Its successive
distinct values \(O_i\) therefore satisfy
\(\sum_i O_i^2\le 9H^2/8\).
In addition to each stationary stretch, attribute
the shift valuation of an outgoing nonstationary
edge to its old denominator \(O_i\). This costs
at most \(\log_2(2O_i)\). The sharper expression
in (2) plus this outgoing shift is at most
\(3O_i^2\) for \(O_i\ge3\). For example use
\(\lambda<2O_i,\ G\le O_i-1,\ n_0\le2L-1\),
and \(3L-1\le O_i^2+2O_i\).
The same estimate holds for \(O_i=1\).
Thus the sum \(d\) before the leaf is at most
\(27H^2/8\).
In fact, at every vertex the same argument
on its truncated path gives \(d\le27O^2/8\)
for its own odd denominator \(O\). Thus the
odd side product required to reach a given
depth can be read from the strict ancestors
alone.

At the leaf, \(p+1=2^b Q\) where \(Q\) is its odd
core charge and \(OQ\le H\). Since \(2^b\le2O\)
apart from the leaf exception, the remaining
exponent satisfies \(2^n< O(p+1)\le2O^2Q\le2H^2\).
The exception has \(2^n=2\le2H^2\).
Combining \(E=d+n\) with the bounds on \(d\)
and \(n\) gives (1).

## A growing fork below a sole seed root

Fix \(M,q,e\) and a real \(0<\alpha<1/\sqrt8\). Suppose
the packet has just one seed root and ordinary
primes occur at most once in its supplier forest.
For all sufficiently large \(E\) there is a vertex
with at least two ordinary children exceeding
\[
 Y=\left\lfloor 2^{\,\alpha\sqrt{(\log_2 E)(\log_2\log_2 E)}}\right\rfloor .
\]
One such vertex has cumulative dyadic depth in
its strict ancestors at most \(E^{8\alpha^2+o(1)}\)
and label at least \(2^{E-E^{8\alpha^2+o(1)}}\).

Follow a largest child until such a fork or a
leaf. Every side label removed before the
stopping vertex is at most \(Y\). The side
subtrees are disjoint, and each contains a
distinct leaf at most \(Y\). A charged leaf
costs at least one of the \(e\) core charge
units. A neutral leaf is \(2^k-1\) for a prime
exponent \(k\le L=\log_2(Y+1)\). Consequently
there are at most \(e+\pi(L)\) side labels.
Their product is at most \(Y^{e+\pi(L)}\).

For the required elementary count, when \(N=2m\),
the primes \(m<p\le N\) divide
\(\binom{2m}{m}\le2^{2m}\). When \(N=2m+1\),
the primes \(m+1<p\le N\) divide
\(\binom{2m+1}{m}\le2^{2m}\), since two equal
central coefficients occur in its row.
Induction gives \(\prod_{p\le N}p\le2^{2N}\).
The primes up to \(L/(\log_2 L)^2\) number at most
\(L/(\log_2 L)^2\), and every larger prime up to
\(L\) uses \(\log_2 L-O(\log_2\log_2 L)\) bits
in the primorial. Thus \(\pi(L)\le(2+o(1))L/\log_2 L\).
In particular \(Mq^eY^{e+\pi(L)}\le E^{4\alpha^2+o(1)}\).

If the stopping vertex were a leaf, then
\(H\le Mq^eY^{e+\pi(L)}\), and (1) would give
\(E\le E^{8\alpha^2+o(1)}\), a contradiction.
At the stopping fork, its denominator is at most
the same bound on \(H\). The path calculation
up to that vertex gives \(d\le27H^2/8\), without
any leaf assumption, and the exact quotient
gives \(p\ge2^{E-d}/H\). This proves the claimed
depth and size bounds. In particular this
applies when the pure Fermat seed is itself
prime, and when the prime-index quotient
\((16^\ell+1)/17\) is itself prime.

If a witness has at most \(R\ge2\) leaves, the
same argument instead gives two children greater
than \(E^\gamma\) for any \(\gamma<1/(2(R-1))\).
The largest-child walk then has at most \(R-1\)
side subtrees, so \(H\le Mq^eY^{R-1}\) and one
can take \(Y=E^\gamma\).

The earlier [denominator-walk bound](../scouting/fermat-fork-effective.md)
starts from a local dyadic congruence, which need
not identify the exact quotient states. The proof
here uses the exact binomial to identify the orbit,
including its artificially small Mersenne member.

## Extension to any fixed positive rational coefficient

Let \(A/M>0\) be reduced, with \(M\) odd. For
\(M>1\) set \(u_n=\lceil A2^n/M\rceil\).
There is a positive integer \(N\) and a positive
integer \(T\) so that \(u_{N+jT}\) is odd and
composite for every \(j\ge0\). One may take
\[
 T\le (\max(4A_{\mathrm{odd}},8M)+1)\operatorname{ord}_M(2).
\]
For \(M=1\) use \(u_n=A2^n+1\), and the same
claim holds with \(T\le2A_{\mathrm{odd}}+1\).

Absorbing the power of two in \(A\) into the
exponent merely shifts the progression. It
therefore suffices to prove these bounds for
odd \(A\).

For \(M>1\), take the first \(n_*\ge1\) with
\(A2^{n_*}>2M\), and then the first \(n_0\ge n_*\)
at which \(u_{n_0}\) is odd. Such a point occurs
within \(L=\lceil\log_2 M\rceil\) bits. Indeed the
positive correction \(a_n=Mu_n-A2^n\) lies in
\([1,M-1]\). If \(2a_n<M\) then \(u_{n+1}=2u_n\)
and \(a_{n+1}=2a_n\). If \(2a_n>M\), then
\(u_{n+1}=2u_n-1\) is odd. Repeated doubling
without an odd output cannot last \(L\) steps.
Hence \(3\le u_{n_0}\le\max(4A,8M)+1\),
using \(A2^{n_*}\le\max(2A,4M)\) and \(2^L<2M\).
The same affine modulo a prime divisor of
\(u_{n_0}\) gives the period bound as before.
For \(M=1\) the odd value \(u_1=2A+1\) plays
the same role under the map \(x\mapsto2x-1\).

This rules out arbitrarily long intervals of
pure prime shifts whose endpoints are these
rounded quotients. The intervals may start
anywhere at sufficiently large exponents.
Indeed a pure shift \(u_{n+b}=2^b u_n-1\)
cannot skip an odd quotient between \(n\)
and \(n+b\), by repeated rounded halving.

As an application, the [one-ended fresh-leaf bound](one-ended-fresh-leaf-barrier.md)
holds for every rational limiting gain in that
theorem's setup, without the condition on the
odd denominator. Write its limiting mantissa
as \(A/(2^rM)\). At a sufficiently late sparse
endpoint the positive integer deficit lies in
\([1,M]\), and the next step stays pure with
deficit in the same interval. Therefore the
labels in a successive sparse stretch are
the quotients just considered with
\(n=B_n-r\), using \(A2^n+1\) for \(M=1\).
Let \(K_M=128M^2\) be the fresh-leaf threshold
in that argument. If the smallest pending
leaf were at least \(K_M2^T p\) at a
sufficiently late spine prime \(p\), then
every pure step up to the next forbidden
exponent would preserve the freshness
condition: after \(s\) bits the endpoint is
at most \(2^s p\) and no leaf has attached.
The next step at each endpoint remains
pure with bounded deficit, so it cannot
skip the forbidden odd quotient. Thus the
smallest pending leaf is less than
\(128M^2\,2^T p\) at every sufficiently
late endpoint.

The [Lean lemmas](ExactSeedQuotient.lean) check the
rounded-halving identity and the exact Mersenne
quotient at the first crossing. The [Python replay](check_exact_seed_denominator_walk.py)
checks 499 odd denominators, 87 paths obtained
from exact binomial seeds, and 665 reduced
rational quotient orbits.
