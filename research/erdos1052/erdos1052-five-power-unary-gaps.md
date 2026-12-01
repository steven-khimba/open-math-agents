# Fixed powers of five with up to three charged unary arms

For every \(e=2,\ldots,100\), there are only finitely many unitary
perfect numbers with total binary transfer \(T=5^e\) and at most
three unary seed arms. Repeated transfer may occur at any simple
row of these arms. The [earlier replay](erdos1052-seed-five-odd-charge.md)
covers \(e=2,3,4\). The [capped unary replay](erdos1052-five-power-unary-gaps.py)
handles the rest.

## The direct part and visible charges

Write \(D_0\) for the repeated part of the binary seed itself.
All path anchors can be taken to be 1, with total odd multiplier
budget \(T/D_0\). If any two roots are bounded, the charged
single-root theorem leaves finitely many possibilities. Otherwise
the [charged layer count](erdos1052-charged-layer-count.md)
restricts the possibilities by the Fermat value at the fixed
part of the seed.

If \(D_0>1\), a prime 5 dividing it has order four for 2, so the
only possible Fermat value is 5. Thus an infinite family has
\(D_0=5\) and no bounded root. It has at least two growing arms.
The exact pure two- and three-root replays at seed 5 reject
the case where all the prefixes are pure (at 27 and 200 bits,
respectively). So there is at least one visible multiplier 5.
Delete the corresponding charged rows and their simple ancestors.
Every such row grows with its seed root, since the transfer and
the reverse cost of the row are bounded, and the deleted paths
have abundance tending to one. The retained forest has at most
\(e-2\) units of return at 5. One unit was direct and at least
one has been deleted.

If \(D_0=1\) and \(a\) is even, a root \(2\bmod3\) with last cost
one gives a fixed root \(R=6\cdot5^j-1\). This follows because its
predecessor must be divisible by 3. It cannot be the initial
anchor 1, so it is 3. The case \(j=0\) gives 5, which is repeated
rather than a simple root. If \(j>0\), the layer count forces
the fixed root to be a Fermat value \(2^b+1\). Then
\(2^{b-1}\equiv-1\pmod5\), impossible for \(b\) a power of two.
The power-of-two exponent case cannot escape the layer count here:
the fixed root \(R\) would have order \(2a\), bounding \(a\).

If \(D_0=1\) and \(a\) is odd, the simple terminal 3 is a fixed
seed root and the remaining two growing paths have seed factor 3.
The [weighted pair replay](erdos1052-seed-five-odd-charge.md) rejects
seed factor 3 with odd multiplier budget \(5^3\) through 110 bits.
Thus in the remaining cases at least four units of return at 5
are visible in those two paths. Delete these charged vertices and
their ancestors as before. The retained forest now has at most
\(e-4\) returns, covered by the same upper budget \(e-2\).

In both cases the retained forest is still unary with at most
three terminals, because deletion of a vertex also deletes its
simple ancestors. In particular every retained node retains its
simple children. The retained abundance tends from below to
\(W=T/2^{\lfloor\log_2T\rfloor}\). A one-sided gap for that
unary forest with return budget \(e-2\) contradicts the family.

## The exact capped search

Enumerate the simple rows in increasing order with their set of
visible roots and remaining return budget. A new row has either
no simple child or a single child among the visible roots. A row
with no simple child spends a terminal slot. For a tentative gap
\([L,W)\), suppose a prefix has abundance \(A<L\), has \(r\)
visible roots and has used \(t\) of its three terminal slots.
Any continuation has at most \(r+3-t\) future paths: one can
continue above each visible root, and the unseen terminals
account for the others. If all future nodes exceed \(H\), the
[chain bound](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds)
makes their abundance at most
\((1-2(r+3-t)/H)^{-1}\), by multiplying the chain deficits.
Taking \(H>2(r+3-t)/(1-A/L)\) therefore bounds the first unseen
row in every continuation whose final abundance reaches \(L\).
The verifier enumerates that finite next interval and uses exact
rational products throughout. All 96 mantissas in the stated
range have a nonempty one-sided gap.
