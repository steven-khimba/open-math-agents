# Cyclotomic factor counts for a perfect-power fork kernel

Consider a single-tree binary forest with one fork of degree \(r\).
Its child arms are unary, with repeated output allowed along them.
Use the [fork kernel](erdos1052-fork-and-layer-bounds.md#a-short-trunk-with-two-terminal-primes)
\(dY=2^n+k\), where \(Y\) is the product of the \(r\) child primes.
Fix the total binary transfer, and fix positive odd \(u,t\) with
\(t>1\). Suppose \(k=u^t\) and \(t\mid n\). Then an unbounded family
requires
\[
 r\;\ge\;\tau(t)+\#\{s\mid t:\mu(\operatorname{rad}(s))=1\}.
 \tag{1}
\]
It requires the stronger \(r\ge2\tau(t)\) if \(u=1\) or an odd prime
divisor of \(u\) has even multiplicative order for 2. These bounds
count the divisors \(s\) indexing all cyclotomic layers, rather than
just the divisors on one chain.

## The leading sign in each layer

Fix \(d\) on a subsequence and set \(X=2^{n/t}\). Bounded \(n\) bounds
all child primes, so the [charged single-root result](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
bounds the upper path and hence the binary exponent. We can thus
assume \(X\to\infty\). The algebraic factorisation is
\[
 X^t+u^t=\prod_{s\mid t}\Phi_{2s}(X,u),
\]
using the homogeneous cyclotomic polynomials. To expand the factor
at \(s\), write \(s_0=\operatorname{rad}(s)\), \(d_0=s/s_0\),
\(Z=X^{d_0}=2^B\), and \(v=u^{d_0}\). Möbius inversion gives
\[
 \Phi_{2s}(X,u)=Z^{\varphi(s_0)}
   \prod_{j\mid s_0}(1+(v/Z)^j)^{\mu(s_0/j)}.
\]
As \(s_0\) is odd, the first correction is \(\mu(s_0)v/Z\), and
the factors with \(j>1\) only affect terms of order \(Z^{-3}\) or
smaller. Every layer is positive and grows. Therefore each must
take at least one child copy after allocation of the bounded
factor \(d\) in the kernel. A layer with positive correction cannot
take exactly one copy: it would be \(EP\), for fixed \(E\mid d\) and
a unary endpoint, approaching the power of two \(Z^{\varphi(s_0)}\)
from above. The
[charged single-layer limit argument](erdos1052-charged-layer-count.md#a-single-root-cannot-absorb-a-growing-layer)
rules out this side of the limit. Summing proves (1).

## The negative layers also need two endpoints in the stated cases

For \(\mu(s_0)=-1\), put \(J=B\varphi(s_0)\). If there were a
single-child factor, the same limit argument leaves only the case
\(E=1\) and an entirely pure path from anchor 1 with cost \(J\).
Its normalised reverse shift would be
\[
 \frac{V}{2^J}=v2^{-B}-v^2 2^{-2B}+O(2^{-3B}),
\]
by expanding the \(j=1\) factor. This is just below the terminating
dyadic value \(v2^{-B}\). Through at least the first
\(2B-O_v(1)\) places its digits equal the expansion of that dyadic
value approached from below. Indeed the deficit is positive and
smaller than the cell width \(2^{-L}\) at lengths
\(L\le2B-O_v(1)\), while that dyadic value is a cell boundary for
\(L\ge B\).

At forward cost \(B+1\) the marker prefix represents \(2v-1\), so
the corresponding vertex is \(2^{B+1}-(2v-1)\). The following bits
are ones for \(B-O_v(1)\) positions, forcing a long unit run. If
\(p\mid u\) is a prime at which 2 has even order, then it divides
\(v\), so the shifted value of this vertex is \(2^{B+1}\bmod p\).
Some unit iterate has shifted value \(-1\), giving a larger multiple
of \(p\) in the prime path. If \(u=1\), the vertex is the Mersenne
prime \(2^{B+1}-1\); the long unit run is impossible by the
[modulo-29 obstruction](erdos1052-charged-layer-count.md#a-single-root-cannot-absorb-a-growing-layer).
Thus in either case the negative layers also need at least two
child copies, proving the stronger bound.
