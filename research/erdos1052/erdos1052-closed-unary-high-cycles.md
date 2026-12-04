
## One externally funded base is impossible

If just one receiving base \(p\) has any exterior
input, write \(p^e\) for the full row and \(p^h\)
for its incoming power from the cycle. All other
incoming powers are their full rows. Propagating
\(x+1=2y\) from \(p^e\) until the last row pays
\(p^h\) gives
\[
p^e-1=2^z(p^h-1),\qquad 1\le h<e.
\]
Thus \(p^h-1\mid p^e-1\) and \(h\mid e\), by the
standard gcd identity for differences of powers.
The ratio is a geometric sum at base \(p^h\) and
is a pure power of 2. An odd factor greater than
one in \(e/h\) would give a nontrivial odd geometric
factor. If \(4\mid e/h\), the factor \(p^{2h}+1\)
is 2 modulo 8 and larger than 2. Hence \(e/h=2\)
and \(p^h+1=2^z\). This forces \(h=1\) by the same
odd-factor and modulo-8 arguments. But then
\(p=2^z-1\) is 3 modulo 4, contrary to its being high.

## Exactly one output prime to the first power

Without any high-base hypothesis, suppose distinct odd
prime bases form a cycle with \(p_i^{e_i}+1=2p_{i+1}\).
The only possibility is \(3^2\longrightarrow5\longrightarrow3\).
Indeed \(p_{i+1}-1=(p_i-1)G_i/2\), where
\(G_i=(p_i^{e_i}-1)/(p_i-1)\), so \(\prod_iG_i=2^z\).
The geometric-factor argument above now says every
nontrivial row is the square of a Mersenne prime.
The odd part of \(p_i-1\) is invariant along the cycle.
For a Mersenne prime \(p=2^J-1\), this odd part is
\(2^{J-1}-1\), so there can be only one repeated base.
It must occur, since a cycle of simple rows would
strictly decrease.

From the square of \(p\) the next prime is
\(1+2^{J-1}(p-1)\), followed by halving of the offset
from one at every simple row. The prospective cycle
consists of \(1+2^k(p-1)\) for \(0\le k<J\).
For \(J\ge3\) this is exactly the range excluded by
the [Lean prime-chain obstruction](erdos1052-pure-half-chain.lean).
The argument uses a finite check for small \(J\).
For \(J\ge11\), the order of 2 modulo 11 forces
\(10\mid J-1\): otherwise one of the first ten rows
is a proper multiple of 11. The penultimate vertex
is then \(\Phi_6(2^{J-1})\), divisible by the smaller
\(\Phi_6(2^{(J-1)/5})\).
The remaining Mersenne exponent \(J=2\) gives the
stated two-cycle directly.

In any unitary perfect number containing this pair,
replacing the rows \(9,5\) by the single row \(3\)
preserves abundance, since \((1+1/9)(1+1/5)=1+1/3\).
It yields the smaller unitary perfect number \(N/15\)
at the same binary exponent. Thus a least solution
at any binary exponent has no such cycle.
If every odd row has cost one and its entire odd
output is a single prime to the first power, every
prime has at most one possible odd supplier, with
full value \(2p-1\). The odd graph is then a disjoint
union of cycles, so the pair \(9,5\) is the entire
odd part and \(N=90\).
