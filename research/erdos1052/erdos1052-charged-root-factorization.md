# Fixed product of odd multipliers in the seed factorisation

Fix a positive odd integer \(x\). Allow paths whose first point is \(x\)
and whose subsequent points are prime, with each step of the form
\(p\mapsto2^u m p-1\), where \(u\ge1\) and \(m\) is positive and odd.
Fix a bound on the product of the \(m\)'s. This models an arm with one
simple child at each interior row and a bounded product of repeated
outputs, even when those outputs occur in the interior.

## A single root at fixed multiplier

Fix an odd \(E\ge1\). There are only finitely many endpoints \(P\) of
such paths with \(EP=2^a+1\). To prove this, choose a sequence with
unbounded endpoints if one exists. Pass to a subsequence on which the
product \(M\) of the odd step factors is fixed. Write \(S\) for the sum
of step costs. One has \(1/2\le P/2^S\le xM\). For the lower bound,
write the first prime \(r=2^{u_1}m_1x-1\); then
\((r-1)/2^{u_1}\ge1/2\) since \(r\ge3\). Every later step increases
\(p-1\) by a factor at least \(2^u\). The upper bound follows by
discarding the subtraction in each step. Hence \(S\to\infty\) and we
can fix the bounded integer \(a-S\) along a further subsequence. The
normalised endpoints approach the rational \(L=2^{a-S}/E\) strictly
from above.

Consider any fixed forward prefix at a vertex \(y\), with cost \(C\)
and remaining odd product \(J\). Neither stopping at this prefix nor
an unbounded next cost can occur along a subsequence. Stopping would
give a bounded root. With next cost \(u\to\infty\), the expansion in
reverse contributions gives
\[
 \frac{P}{2^S}=2^{-C}(Jy-\epsilon),\qquad
 0<\epsilon\le J2^{1-u}.
\]
Indeed, every subtraction contributes its forward dyadic place value
times the product of the odd step factors after it, at most \(J\).
The limit would be \(2^{-C}Jy\), approached strictly from below,
contradicting the exact equation. Thus one can keep extending the
prefix by subsequences with fixed next cost and fixed odd multiplier.
This builds an infinite prime path. It has only finitely many odd
multipliers greater than one, because every fixed prefix has odd
product dividing \(M\).

Take a fixed prefix ending at a prime \(y\) beyond the last nonunit odd
multiplier of the infinite path and again write \(C\) and \(J\) for the
prefix cost and the remaining odd product in the finite paths. The
actual finite paths still have product \(J\) after that prefix, even if
the charged steps move arbitrarily far along them. Let \(C_i\) be the
forward cumulative costs in the infinite path starting from \(y\).
After fixing its first \(k\) pure steps, their subtractions all have
coefficient \(J\) and the remaining contributions are bounded by
\(J2^{-k}\). Taking the limit and then increasing \(k\) yields
\[
 L=2^{-C}J\left(y-\sum_{i\ge1}2^{-C_i}\right).
\]
Thus \(\sum_i2^{-C_i}\) is rational. Its binary expansion with ones at
the \(C_i\) is eventually periodic. This holds also for the expansion
of a dyadic rational ending in ones. So the gaps between consecutive
ones, which are the pure step costs, are eventually periodic. Begin a
period at a prime vertex \(q\). The affine map for a period has slope
a power of two and is a bijection modulo \(q\). Some positive iterate
returns the starting residue zero to zero, producing a larger multiple
of \(q\) in the prime path. This contradiction proves the claim.

This gives a terminating enumeration for any fixed anchor and multiplier
bound. Fix \(c=a-S\) from the bounded list and an allowed total odd
product \(M\). At a prefix of cost \(C\), endpoint \(y\), and remaining
product \(J\), first test whether it already solves the equation. For a
nonempty continuation put \(\eta=Jy-2^{c+C}/E\). The exact equation and
the expansion for a continuation of first cost \(u\) give
\[
 0<\eta=\epsilon+2^{C-S}/E\le(2J+1/E)2^{-u}.
\]
So \(\eta\le0\) rules out any extension, and otherwise only finitely
many next costs and odd divisors of \(J\) are possible. The retained
prefix tree has no infinite branch: the bounds on \(2^{-C}\eta\) force
\(2^{-C}Jy\to2^c/E\) along such a branch. Its odd multipliers eventually
equal one, so this is again the rational limit that forces a periodic
pure suffix. A finitely branching tree with no infinite branch is
finite, so the enumeration certifies exhaustion without a closed-form
bound on \(a\).

## Two roots and a fixed odd seed factor

Let \(D>1\) be fixed and odd. Suppose that
\(DPQ=2^a+1\), with \(P,Q\) reached from fixed odd anchors by two paths
as above. The single-root result handles every bounded choice of either
root, by absorbing that root into \(E\). The
[two-root factorisation argument](erdos1052-moving-root-fixed-seed.md#the-odd-part-of-the-exponent)
therefore applies with the same conclusion as in the pure case:
an infinite family requires \(D=2^b+1\), where \(b\) is a power of two,
and \(a=b\ell\) with \(\ell\) an unbounded odd prime. Both roots then
have order \(2b\ell\) for base two.

Specifically, any prime factor of \(D\) fixes the two-part \(b\) of
\(a\). For a proper divisor \(d>1\) of its odd part,
\(2^{bd}+1\) and the complementary quotient are both larger than \(D\)
when \(d\) is large. They must use one of the two remaining prime
copies apiece. Thus \(2^{bd}+1=E'P\) or \(E'Q\) for \(E'\mid D\), and
the single-root result bounds \(d\). This bounds all composite odd
parts. With unbounded prime odd part \(\ell\), the large roots are
primitive, so they are both \(1\bmod\ell\). Reduction of the original
identity modulo \(\ell\) gives \(D\equiv2^b+1\bmod\ell\), hence equality.

## At least one charge stays close to a root

For every fixed \(D\), an infinite family cannot have the total cost of
the final pure segment tending to infinity on both paths. Here the
final pure segment is the consecutive run of steps with odd multiplier
one ending at the root. The segment may start at a prime that varies
with the solution.

With \(D=1\), odd \(a\) would force a root equal to 3. For even \(a\)
one root is \(2\bmod3\) and \(1\bmod4\), as in the
[unit-seed argument](erdos1052-moving-root-unit-seed.md). When the final
pure segment grows, its last edge has cost one and its predecessor is
a prime. That prime must be 3, giving root 5. If the segment has only
one edge and starts at the fixed initial anchor, the root after a
unit edge is bounded as well. Both conclusions contradict growth.

With \(D>1\), the preceding factorisation reduces to fixed \(b\) and
growing primitive roots. For any fixed reverse precision, the needed
portion of each shift now lies entirely in the pure segment. For
\(b=2,4,8,16,32\) the finite prefix sieve applies directly. For
\(b=1\), the final cost-two edge is above the start of its pure
segment, since the total pure cost grows. Its predecessor is reached
from prime 3 by a pure edge, by the modulo 3 argument, so the path can
be rerooted at 3 and the original \(D=3\) proof applies.

For \(b\ge64\), the same rerooting justifies the cost-two step in the
[forced unit prefix](erdos1052-fixed-seed-uniform.md#forced-unit-prefix).
The nearest cost-three step on the other arm is also strictly above
the start of the pure segment. Its predecessor \(w\equiv4\bmod5\) has an
earlier pure predecessor, necessarily prime 5, so rerooting at 5 gives
the same shift as in that proof. If an earlier predecessor in these
arguments is the original fixed composite anchor, it is the first
edge and its reverse markers give the same entire shift. Rerooting at
3 or 5 loses only bounded cost: their values bound the cost before
them since the vertices increase and each step at least doubles the
preceding vertex minus one. Thus the original fixed-precision
contradiction and the finite-state sieve still apply. The branch with
interior multipliers now requires at least one to occur within bounded
reverse cost of an endpoint, along a subsequence of any infinite
family.

## Consequences at fixed binary transfer

Write \(T\) for the total odd binary transfer in a unitary perfect
number. Suppose the simple binary forest consists of at most two
unary seed arms, allowing repeated outputs anywhere along an arm.
Read each arm from its terminal to its seed root, using initial
anchor 1. Each odd step factor is exactly the product of repeated
outputs at that row. Thus the product of odd step factors on both
arms is \(T/D\), where \(D\mid T\) is the direct repeated output of
the seed, and \(DPQ=2^a+1\) when both arms exist. No arms, or just
one arm, give finiteness at fixed \(T\) by the single-root result.

For two arms and \(D=1\), an infinite family would have even \(a\),
since odd \(a\) forces an endpoint equal to 3. As before a root
\(P\equiv2\pmod3\) is also \(1\pmod4\), and its final dyadic cost
is one. In the last step \(P=2m p-1\), this implies \(3\mid mp\).
If \(3\nmid m\), then \(p=3\) or \(p\) is the fixed initial anchor,
and the bounded factor \(m\) makes \(P\) bounded. Therefore an infinite
family with \(D=1\) requires \(3\mid T\), and at least one root
itself transfers a factor of 3 to the repeated part.

For \(D>1\), the factorisation above forces \(D=2^b+1\) with \(b\) a
power of two. If \(D=T\), no odd multiplier remains on the two arms,
and the [uniform fixed-seed theorem for arbitrary odd anchors](erdos1052-fixed-seed-odd-anchors.md)
makes the family finite. Consequently two unary arms have only
finitely many solutions at every fixed \(T\) coprime to 3 with no
proper Fermat divisor \(D>1\). This includes every fixed prime
\(T>3\), even with unrestricted interiors, and every power of a
non-Fermat prime \(T_0>3\). For the latter, a Fermat value cannot be a
proper prime power: if \(r^k-1=2^b\) and \(k\) has an odd factor
greater than one, the corresponding geometric sum is odd and greater
than one. If \(k\) is even, \(r^{k/2}-1\) and \(r^{k/2}+1\) must be
the adjacent powers of two 2 and 4, giving \(r^k=9\), which is not a
Fermat value.

In each finite case the seed argument bounds \(a\). The
[bounded-transfer residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
then bounds the remaining groups. The result holds for any finite
set of transfer values satisfying the same conditions.
