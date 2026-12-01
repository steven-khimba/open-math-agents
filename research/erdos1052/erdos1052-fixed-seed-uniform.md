# A uniform Fermat certificate for two pure roots

Fix an odd positive integer \(D\) and fixed odd prime anchors \(x,y\).
Consider prime paths from \(x,y\) with all edges \(p\mapsto 2^u p-1\),
where \(u\ge1\) is integral, and with endpoints \(P,Q\) satisfying
\[
D P Q=2^a+1.
\]
There are only finitely many solutions. This includes the anchor
\(3\), empty paths and repeated prime anchors.

The [fixed-seed reduction](erdos1052-moving-root-fixed-seed.md)
shows that for \(D>1\) an infinite family would have
\(D=2^b+1\), where \(b\) is a power of two, and \(a=bm\) with
\(m\) an unbounded odd prime. Both roots would tend to infinity
and have order \(2bm\) for the base \(2\). The previous
certificates cover \(b=2,4,8,16,32\), and the elementary
\(D=3\) argument covers \(b=1\). The
[unit seed argument](erdos1052-moving-root-unit-seed.md) covers
\(D=1\). The finite-state certificate below covers all powers
of two \(b\ge64\) at once.

## Forced unit prefix

From now on fix \(b\ge64\) and suppose such an infinite family
exists. Write \(P=2^S x-V\) and \(Q=2^T y-W\), with shifts
whose one-bits are the proper reverse cumulative costs
including zero. Both total costs \(S,T\) tend to infinity.
Since \(P,Q\equiv1\bmod2b\), both shifts have at least
\(\log_2(2b)\) initial one-bits. Also \(VW\equiv1\bmod2^b\),
since \(S,T\) eventually exceed \(b\).

We claim both shifts have at least \(h=b-3\) initial
one-bits. Otherwise let \(L\le b-4\) be the earliest zero
in the two low-bit words. Both first zeros must occur at \(L\),
since exactly one would give \(VW-1\) valuation \(L\).
The next bits at \(L+1\) must differ: if they agree, the
two shifts are congruent modulo \(2^{L+2}\), and squaring
their common residue gives \(VW-1\) valuation \(L+1\).
Thus exactly one path has a cost-two edge at this nearest
nonunit position. That edge is not at the bottom, since
a bottom edge of cost two would have total cost \(L+1<b\).

Reduction modulo \(3\) shows that the only nonbottom
cost-two edge is the second edge starting from anchor \(3\).
Indeed a vertex \(1\bmod3\) must use an odd cost and remains
\(1\bmod3\), whereas a vertex \(2\bmod3\) must use an even
cost and moves to \(1\bmod3\). A first edge from \(3\) gives
a vertex \(2\bmod3\). Therefore the shift on the arm
with cost two is exactly \(3\cdot2^L-1\). Modulo \(2^{L+3}\)
its inverse is \(-1+5\cdot2^L\), so the other arm has cost
three at the nearest nonunit position.

That cost-three edge is followed by \(L-1\ge3\) unit edges.
The prime immediately after the cost-three edge must be
\(1\bmod5\), since every other nonzero residue reaches
zero in at most three unit steps, and these vertices all
exceed \(5\). The prime immediately before that edge is
therefore \(4\bmod5\). It cannot be the fixed anchor in
the unbounded family: in that case the unit suffix would
start at a fixed prime \(p\), and by \(\operatorname{ord}_p(2)\)
unit steps a composite appears. Otherwise the predecessor
of the prime \(4\bmod5\) must be \(5\), as any pure edge
reaching \(4\bmod5\) starts at a multiple of \(5\).

Reroot that arm at \(5\). Its new shift is \(5\cdot2^L-1\)
and the rerooted total cost still tends to infinity. The
congruence \(VW\equiv1\bmod2^b\) still applies, but
\[
(3\cdot2^L-1)(5\cdot2^L-1)-1
=15\cdot2^{2L}-8\cdot2^L
\]
has valuation \(L+3<b\). This contradicts the congruence
and proves the forced \(h\) one-bits.

## A bounded prefix, one constant block and a bounded suffix

Set \(K=40\), \(X=2^h\) and use precision \(N=2h+K\).
Both paths have total cost at least \(N\) in sufficiently
large members of the family, so
\((1+8X)VW\equiv1\bmod 2^N\). Write the prefixes of
\(V,W\) through \(h+K\) bits as \(V_0=-1+XA\) and
\(W_0=-1+XB\), with \(A-1,B-1\) their first \(K\)
post-unit bits. The exact product identity is
\[
(1+8X)V_0W_0-1
 = X(8-A-B)
   +X^2\bigl(AB-8(A+B)\bigr)+8X^3AB.
\]
Since \(h\ge K\), the congruence through \(h+K\) bits
is \(A+B\equiv8\bmod2^K\). Thus the first two \(K\)-bit
words \(A-1,B-1\) must sum to six modulo \(2^K\).
Let \(c\in\{0,1\}\) be the carry out of that addition,
so \(A+B=8+c2^K\).

At the cutoff, write \(V=V_0+2^{h+K}U\) and
\(W=W_0+2^{h+K}Z\). Since both prefixes are \(-1\)
modulo \(2^h\) and \(1+8X\equiv1\bmod2^h\), the
remaining product condition is the ordinary binary sum
\[
U+Z\equiv -c+
  2^{h-K}\bigl(AB-8(A+B)\bigr)\pmod{2^h}.
\]
Its target consists of \(h-K=b-43\) copies of the bit
\(c\), followed by \(K\) bits giving
\(AB-8(A+B)-c\bmod2^K\). Tags storing the constant bit
and the final suffix completely determine the target
after the first \(K\) post-unit bits.

## A finite-state certificate for all powers of two

At each marker retain the possible residues modulo each
of \(3,5,7,11,13,19,37,41\) of the prime vertex at that
position. A new marker at gap \(g\) maps a residue \(r\)
to \((r+1)2^{-g}\) and discards zero. This discards no
actual path in a sufficiently large family: all vertices
within the fixed reverse cost \(N\) exceed the auxiliary
primes, as each such vertex is at least the root divided
by \(2^N\). The initial masks at the root are all nonzero
residues. Their updates along the forced unit prefix reach
their stable masks within forty unit updates, checked
directly by the certificate. Every \(b\ge64\) has at
least that many forced unit edges.

At every next bit the path state stores its residue masks
and age, the gap to the last marker if that next bit is
one. The age can be reduced modulo \(180\), the least
common multiple of the orders of \(2\) for the auxiliary
primes. If one mask contains only residue \(-1\), the
path cannot take any further marker, so the state can
be replaced by a single frozen state. A pair of path
states also stores the carry for the current binary sum
and its target tags.

The [runnable certificate](erdos1052-fixed-seed-uniform.py)
enumerates the 40-bit prefix, yielding 26 pairs and 20
distinct tagged states. It then applies the same
deterministic reachable-set update for each bit of the
constant block. The reachable set after \(144\) updates
equals the reachable set after \(324\) updates. The equality
is of exact sets with the masks, reduced ages, carries and
target tags included, so the sets repeat with period \(180\)
from update \(144\) onward.

For \(b=64,128,256\) it tests the constant-block lengths
directly and no tagged state accepts its suffix. For
\(b=2^j\) with \(j\ge9\), the block length \(b-43\) is already
in the periodic range. The powers \(2^j\) repeat modulo
\(180=4\cdot45\) with period dividing \(12\) for \(j\ge2\),
since \(2^{12}\equiv1\bmod45\). The twelve values
\(j=9,\ldots,20\) therefore account for all remaining
powers. Their representative constant-block lengths
in the certificate are
\[
289,\ 261,\ 205,\ 273,\ 229,\ 321,\ 145,\ 153,\ 169,\ 201,\ 265,\ 213 .
\]
Each gives zero accepting tagged states after the
40-bit suffix. This contradicts the existence of the
shift pair and proves finiteness for every fixed \(D\).


## Residue coverage for a variable binary exponent

The same certificate tests all \(180\) positions in the cycle.
When the binary scaling parameter is an arbitrary integer \(B\)
and \(B-43\ge144\), the only classes admitting any shift prefix
through \(2B+34\) bits are
\[
B\equiv0,\ 178,\ 179\pmod{180}.
\]
This test requires the two shifts to begin with \(B-3\) ones
and the exact product congruence with odd multiplier \(2^B+1\)
through all \(2B+34\) bits. A rejected residue class therefore
gives an obstruction only when both path costs supply that
precision and all prime vertices used by the residue masks
exceed the auxiliary primes. See the
[two-root prime-power layer](erdos1052-prime-power-pair-unit-suffix.md#a-short-arm-in-a-prime-power-pair)
application, which reroots past finitely many small vertices
when applying these masks to growing \(B\).
