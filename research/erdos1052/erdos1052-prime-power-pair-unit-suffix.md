# Long unit suffixes in a two-root prime-power layer

Fix two odd prime anchors. A pure prime path has edges
\(p\mapsto2^u p-1\) with integer \(u\ge1\). Suppose pure
endpoints \(P,Q\) satisfy
\[
 P Q=\frac{2^{BM}+1}{2^B+1}
\]
in a family with \(B\to\infty\), \(M>1\) odd, and both
\(P,Q\to\infty\). Write \(S_P,S_Q\) for the total path costs.
Then
\[
\min(S_P,S_Q)-B\longrightarrow\infty.
\]
Eventually both shifts have at least \(B-3\) consecutive
low one-bits, so both paths end with at least \(B-4\)
unit edges.

In particular, suppose a cyclotomic prime-power layer
\(\Phi_{2\ell^j}(2^b)\), with \(b\) a fixed power of two,
\(j\ge2\) and \(\ell\) a growing odd prime, has exactly
two pure endpoints and no fixed odd factor. Then \(B=b\ell^{j-1}\)
and \(M=\ell\) give the quotient above. For every fixed
auxiliary prime \(q\) where \(2\) has order \(q-1\), this forces
\(\ell\equiv1\) modulo the odd part of \(q-1\), eventually.
The auxiliary primes through \(97\) force
\[
\ell\equiv1\pmod{53558505}.
\]

## Dyadic cancellation and terminal costs

Write \(P=2^{S_P}x-V_P\) and \(Q=2^{S_Q}y-V_Q\).
Each shift has markers at the proper reverse cumulative
costs, including position zero. At precision
\(T=\min(B,S_P,S_Q)\), the quotient gives
\[
P Q\equiv V_PV_Q\equiv1\pmod{2^T}.
\]
All three terms in the minimum grow. Any prime
\(7\bmod8\) has odd order for base \(2\) and therefore
cannot divide the numerator \(2^{BM}+1\). Thus a final edge
has cost one or two. Since \(P Q\equiv1\bmod4\), the two final
costs are both one or both two. A growing path ending with
cost two must start at \(3\) and have precisely two edges,
costs \((u,2)\). Indeed a path starting above \(3\) can
have even cost only at its first edge, and one starting
at \(3\) can have even costs only at its first two edges.
These rules follow from reduction modulo \(3\), where all
vertices after the second edge are \(1\bmod3\). A one-edge
path of fixed cost two gives a bounded root. Both paths
ending with cost two would therefore give
\(V_PV_Q=5^2\not\equiv1\bmod16\). Hence eventually both
end at cost one.

An all-unit path from a fixed prime \(p\) has bounded
length: after \(\operatorname{ord}_p(2)\) steps its vertex
\(2^{\operatorname{ord}_p(2)}(p-1)+1\) is a larger multiple
of \(p\). We can therefore assume that each shift has a
first zero within its \(S_i\)-bit expansion. Let \(L\) be
the smaller position of the first zeros, numbering from
zero. We show \(L>T-5\) for large members of the family.

Suppose \(L\le T-5\). Both first zeros must occur at \(L\),
since exactly one first zero would give
\(V_PV_Q\not\equiv1\bmod2^{L+1}\). The next bit at \(L+1\)
is one exactly when the corresponding closest nonunit edge
costs two and has an edge below it. A cost-two bottom edge
at this position would have \(S_i=L+1<T\), impossible.
If the two next bits agree, the shifts are congruent to each
other modulo \(2^{L+2}\), and their product is
\(1+2^{L+1}\bmod2^{L+2}\) because \(L\ge2\). Thus exactly
one of them has a cost-two edge. This must be second from
anchor \(3\), followed by \(L-1\) terminal unit edges. Its
entire shift is \(3\cdot2^L-1\).

If \(L=2\), the other shift is congruent to \(11^{-1}\)
at precision \(T\). The inverse has markers at
\(0,1,5,7,8\) through those first nine bits, forcing a
cost-four edge with at least two earlier forward edges.
If \(L=3\), the inverse of \(23\) has markers at
\(0,1,2,5,7,8,9\) through the first ten bits, forcing a
cost-two edge with at least two earlier forward edges.
Both violate the even-cost rule. Since \(T\to\infty\),
these two fixed positions are excluded.

For \(L\ge4\), reduce the inverse of \(3\cdot2^L-1\)
modulo \(2^{L+3}\). It is \(-1+5\cdot2^L\bmod2^{L+3}\).
Thus the other shift has zeros at \(L,L+1\) and a marker
at \(L+2\), so its closest nonunit edge has cost three.
It is followed by at least three unit edges. The vertex
after that cost-three edge must be \(1\bmod5\), since
unit transitions \(2\mapsto3\mapsto0\) and
\(4\mapsto2\mapsto3\mapsto0\) would otherwise reach a
multiple of \(5\) above \(5\). That vertex is already
above \(5\), so residue zero is also excluded.
The vertex before the cost-three edge is \(4\bmod5\).
If it is the fixed anchor, the unit suffix starts at a
fixed prime and has bounded length, contrary to a growing
root along that path. Otherwise its predecessor is the
prime \(5\), because a pure edge into residue \(4\bmod5\)
starts at a multiple of \(5\).

Reroot this path at \(5\). The part of the old path below
\(5\) is either empty or the single unit edge from \(3\),
so this loses at most one unit of precision. The new
shift is \(5\cdot2^L-1\), from an initial edge followed
by cost three and \(L-1\) units. But
\[
(3\cdot2^L-1)(5\cdot2^L-1)-1
  =15\cdot2^{2L}-8\cdot2^L
\]
has valuation \(L+3<T-1\). This contradicts the seed
congruence for the rerooted shifts. This proves \(L>T-5\).

Both terminal unit runs therefore have length at least
\(T-5\). If the shorter total cost were at most \(B+C\)
for some fixed \(C\) along a subsequence, its prefix
before the terminal unit run would have bounded cost:
at most \(5\) if \(T\) is that shorter total, and at most
\(C+5\) otherwise. Its unit run would start at one of
finitely many fixed primes, which bounds its length.
This contradiction proves \(\min(S_P,S_Q)-B\to\infty\).
Now the rerooting step loses no precision up to \(B\).
Repeating the argument at precision \(B\) excludes
\(L\le B-4\), proving the \(B-3\) low one-bits.

## Consequence for the growing odd prime

When \(B=b\ell^{j-1}\), \(M=\ell\), and \(q\) is a fixed
prime of full order for base \(2\), the long unit suffixes
give \(P,Q\equiv1\bmod q\). Indeed the unit map doubles
the vertex minus one. For any residue other than one
this would hit zero within \(q-1\) steps, whereas all
vertices at that bounded distance along each path grow.

If the odd part of \(q-1\) exceeds one, \(2^B\not\equiv-1\bmod q\)
for large \(\ell\): otherwise that odd part would divide
\(B\), which has only the odd prime \(\ell\) as a divisor.
Thus the quotient identity modulo \(q\) gives
\(2^{B\ell}\equiv2^B\bmod q\), so \(q-1\mid B(\ell-1)\).
As \(\ell\) eventually exceeds \(q\), the odd part of
\(q-1\) divides \(\ell-1\). An odd part of one is trivial.
The least common multiple of the nontrivial odd parts
from \(q=11,13,19,29,37,53,59,61,67,83\) is \(53558505\).
These full-order tests can be checked directly by taking
the first \(q-1\) powers of \(2\bmod q\).

This rules out fixed nonunit residue classes of \(\ell\)
for a growing pair layer. It does not bound \(\ell\) in
the common residue class \(1\bmod53558505\).

## A short arm in a prime-power pair

In the prime-power layer case, one of the two total costs
eventually satisfies
\[
  \min(S_P,S_Q)<2B+C,
\]
where \(C=38\) suffices for arbitrary odd prime anchors, and
\(C=34\) suffices if both original anchors exceed \(41\).

For masks at a reverse precision that grows with \(B\), reroot
each path at its last prime at most \(41\) if its original
anchor is at most \(41\). All later vertices exceed \(41\).
This loses at most four units of total cost: a nonempty
prefix of cost \(s\) from \(x\ge3\) has endpoint greater
than \(2^s(x-1)\), and a prefix ending at most \(41\) thus
has \(s\le4\). Leave paths with larger anchors alone. At a
precision at most the rerooted total cost, every shift marker
corresponds to a vertex strictly above its anchor, so all
markers used by the masks have primes above \(41\).

If both rerooted path costs were at least \(2B+34\)
along an unbounded subsequence, the product identity would
give the shift congruence with multiplier \(2^B+1\) through
that precision. The preceding unit-suffix result gives
\(B-3\) initial ones on each arm. The
[uniform residue certificate](erdos1052-fixed-seed-uniform.md#residue-coverage-for-a-variable-binary-exponent)
would then require \(B\equiv0,178,179\bmod180\), so
\(B\bmod45\) would be \(0,43\) or \(44\). But the full-order
primes \(11\) and \(19\) give \(\ell\equiv1\bmod45\),
hence \(B=b\ell^{j-1}\equiv b\bmod45\). No power of two
has residue \(0,43\) or \(44\bmod45\), as the period
divides \(12\). This contradiction proves the short-arm bound.

In fact the constant can be taken as \(34\) for the rerooted
paths. Either way, \(\log_2 P+\log_2 Q=B(\ell-1)+o(1)\)
and \(\log_2 P_i=S_i+O(1)\) for fixed anchors. Thus the
two costs are asymptotically unbalanced in such a family:
the shorter exceeds \(B\) by a quantity tending to infinity
yet is less than \(2B+O(1)\), whereas the longer is
\(B(\ell-1)-S_{\min}+O(1)\). The shorter-arm interval remains open.
