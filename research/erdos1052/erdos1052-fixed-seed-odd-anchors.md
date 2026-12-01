# Fixed seed products with arbitrary odd anchors

Fix a positive odd integer \(D_0\) and two positive odd anchors \(x,y\).
A path from an anchor is a sequence of positive steps
\(w\mapsto2^u w-1\), with integral \(u\ge1\), such that every vertex
after the anchor is an odd prime. The anchor need not itself be
prime. An empty path is allowed only at a prime anchor, so that
its endpoint is prime. In particular a path from 1 starts with
cost at least two. Then there are finitely many solutions of
\[
 D_0P Q=2^a+1
\]
with \(a\ge1\) and prime endpoints \(P,Q\) of two such paths.
The [uniform certificate for prime anchors](erdos1052-fixed-seed-uniform.md)
applies after the following adjustments.

## One bounded root

For any fixed odd multiplier \(E\ge1\) and odd anchor \(x\), there
are only finitely many solutions of \(EP=2^a+1\) on one path. For a
nonempty path of total cost \(S\), write \(P=2^Sx-V\). The reverse
shift \(V\) has one-bits precisely at the proper reverse cumulative
costs. Its normalisation \(V/2^S\) has one-bits at the positive forward
cumulative costs, including \(S\). Thus \(0<V<2^S\), and when
\(x=1\) the first bit is zero, so \(V/2^S<1/2\). In either case the
positive ratio \(P/2^S\) stays in a fixed bounded interval away from
zero. For unbounded \(S\), the equation
\[
 2^{a-S}=E(P/2^S)-2^{-S}
\]
therefore restricts the integer \(a-S\) to finitely many values.

Fix \(a-S=c\). If \(E>1\), the rational \(x-2^c/E\) is nondyadic and
satisfies \(2^S(x-2^c/E)=V+1/E\). Its first \(S\) binary digits hence
fix the path. Unbounded costs would give an infinite prime tail with
an eventually periodic list of step costs, from the eventually
periodic binary word. Once in the period, take an actual prime vertex
\(p\). A period acts by an affine permutation modulo \(p\). Some
positive number of periods returns its residue zero to zero, producing
a larger vertex divisible by \(p\). This is impossible.

If \(E=1\) and \(x\ge3\), then \(2^c=x-(V+1)/2^S\ge x-1\ge2\),
so \((V+1)/2^S\) is an integer in \((0,1]\). Thus \(V=2^S-1\)
and all steps are unit. If the anchor is composite, start this unit
run at the fixed first prime \(2x-1\). A unit run starting at any
prime \(p\) is bounded: the vertex at distance \(\operatorname{ord}_p(2)\)
is a larger multiple of \(p\). If instead \(x=1\), then
\(2^c=1-(V+1)/2^S\) lies in \([1/2,1)\). Hence \(c=-1\) and
\(V=2^{S-1}-1\), giving costs \((2,1,\ldots,1)\). Its first prime
is 3 and the remaining unit run is bounded. An empty path contributes
at most one exponent. This proves the one-root assertion for all
odd anchors.

Consequently a bounded endpoint in the two-root problem gives a
finite family, by applying the one-root assertion to the other path
with multiplier \(D_0\) times the bounded prime. In an unbounded family
both endpoint sizes and both path costs can be taken to tend to
infinity.

## Unit seed and the exponent reduction

For \(D_0\equiv1\pmod3\), the
[unit-seed argument](erdos1052-moving-root-unit-seed.md)
extends directly. If \(a\) is odd, one prime endpoint is 3. If \(a\)
is even, some endpoint is \(2\pmod3\). Every prime divisor of
\(2^a+1\) has order for base two with 2-adic valuation
\(v_2(a)+1\ge2\), so this endpoint is \(1\pmod4\). It is either an
empty endpoint or its final step has cost one and its predecessor is
\(0\pmod3\). An actual prime predecessor is necessarily 3, giving
endpoint 5. If the predecessor is the initial anchor \(d\), the
endpoint is the fixed integer \(2d-1\). In all cases a root is bounded.
This includes \(D_0=1\) and does not assume the initial anchor is
prime.

For \(D_0>1\), the
[fixed-seed factorisation reduction](erdos1052-moving-root-fixed-seed.md#a-bounded-factor-forces-a-finite-family)
then goes through unchanged, since it uses only the one-root assertion
and the primality of the endpoints. Briefly, a prime factor of \(D_0\)
fixes \(b=2^{v_2(a)}\). Write \(a=bm\) with \(m\) odd. If \(m\) is
large and composite, choose a proper divisor \(d\ge\sqrt m\). The
factor \(2^{bd}+1\) and its cofactor both exceed \(D_0\), so each takes
one of the two prime factors beyond \(D_0\), counting multiplicity.
This produces a one-root equation with a multiplier dividing \(D_0\),
contrary to unbounded \(d\). For unbounded prime \(m\), both growing
endpoints have order \(2bm\) for base two, since order \(2b\) would
bound them by \(2^b+1\). Hence \(P,Q\equiv1\pmod m\), and Fermat's
little theorem gives \(D_0\equiv2^b+1\pmod m\). Thus the remaining
case is \(D_0=2^b+1\), with fixed power-of-two \(b\) and both
endpoint orders \(2bm\).

## The Fermat cases

For any path whose first actual prime is 3, reroot at 3. The only
nonempty way to reach 3 is the step of cost two from 1. This
rerooting loses at most two units of total cost and preserves the
property that the cost tends to infinity. Now the only possible
nonbottom even cost is the second edge above an anchor divisible
by 3, which may be composite. In fact an actual prime \(1\pmod3\)
can continue only with an odd cost and stays in that class, while an
actual prime \(2\pmod3\) must use an even cost and moves to class one.
After the rerooting, a prime of residue zero can occur only as the
anchor 3. Starting from a composite anchor divisible by 3 similarly
gives residue two at the first prime and residue one at the second.

For \(b=1\), the [original low-bit argument](erdos1052-moving-root-fixed-seed.md#the-case-d3)
uses precisely this even-cost rule. In a growing pair exactly one
root is \(3\pmod4\), and since a prime \(7\pmod8\) cannot divide
\(2^a+1\), its final cost is two. This must be nonbottom, so its
shift is \(5\), coming from a path with two edges. The other shift
is then \(15^{-1}\equiv239\pmod{256}\). Its markers at
\(0,1,2,3,5,6,7\) force a cost-two edge after the second edge
from its anchor, a contradiction.

For \(b=2,4,8,16,32\) the previous finite prefix certificates apply
without change. In each, a fixed number of reverse bits is inspected,
and the actual prime vertices there exceed the auxiliary primes as
the endpoints grow. The inspection never reaches the initial anchor
in a sufficiently large pair.

For \(b\ge64\), the
[forced unit prefix and periodic certificate](erdos1052-fixed-seed-uniform.md)
likewise require just one adjustment. The endpoint orders force at
least \(\log_2(2b)\ge7\) low one-bits in both shifts. If the first zero
is at \(L\le b-4\), the product congruence forces a shared first zero
and exactly one nearest nonunit cost of two. It is the second edge
above its anchor, giving shift \(3\cdot2^L-1\) as before. The other
path has nearest nonunit cost three, with the preceding vertex
\(w\equiv4\pmod5\) forced by the terminal unit run. The marker at
\(L+2\) identifies \(w\) as an actual prime vertex, not the initial
anchor.

If \(w\) has a prime predecessor, that predecessor must be 5,
since \(2^u p-1\equiv4\pmod5\) forces \(p\equiv0\pmod5\). Reroot
at 5 to obtain shift \(5\cdot2^L-1\), losing only the bounded cost of
the path up to 5. If \(w\) is the first prime above the original
anchor, the marker at \(L+2\) is already the last reverse marker, so
the original shift is exactly \(5\cdot2^L-1\). This second case
allows a composite initial anchor divisible by 5. In both cases the
product of the two shifts minus one has 2-adic valuation \(L+3<b\),
a contradiction. Both shifts therefore have at least \(b-3\) low
one-bits, and the same finite-state certificate applies. No change
to the masks, carry calculation or periodicity check is required.

## Application to fixed-transfer binary forests

Let the total binary transfer \(D_{2^a}\) be bounded. In the
[compressed supplier decomposition](erdos1052-compressed-suppliers.md),
suppose the binary group's simple forest has at most two seed roots.
Suppose each arm is unary and **only its terminal can send repeated
odd transfer**. More precisely, every nonterminal simple row has
exactly its simple child as the odd part of its successor. At a terminal
\(v\), write \(v+1=2^c d\) with \(d\) odd. The arm is a pure prime
path from anchor \(d\), whose first edge goes to \(v\). Since
\(d\mid D_{2^a}\), these anchors range over a finite set and are
allowed to equal one or to be composite.

The direct repeated part \(D_0\) of the binary seed also divides
\(D_{2^a}\), and the seed factorisation is
\[
 2^a+1=D_0\prod_{\text{simple seed roots }P}P.
\]
There are finitely many possibilities for \(D_0\) and the anchors.
With no simple root the seed is bounded. With one root use the
one-root assertion, and with two use the theorem above. This bounds
\(a\), and the [bounded-transfer residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
then leaves only finitely many full solutions. In particular this
applies to a fixed repeated core, since \(D_{2^a}\) divides the odd
product of its repeated prime powers.

The conclusion also allows repeated output at nonterminal simple
rows if their prime values range over a fixed finite set. On an arm
with internal repeated output, reroot the remaining pure segment at
its highest nonterminal row that carries such output. This gives a
prime anchor in that finite set. Arms with no internal repeated
output still use the odd terminal anchor \(d\). An unrestricted
unary shape alone does not ensure the hypothesis: internal transfers
can introduce moving anchors outside the argument.
