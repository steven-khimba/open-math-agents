# Forward limits at a fixed pure anchor

Fix an odd prime anchor \(x\). A pure prime path has successive
edges \(p\mapsto 2^u p-1\), where \(u\ge1\) is the edge cost.
For a path of total cost \(S\) and endpoint \(P\), write
\[
A=\frac{P}{2^S}=x-\frac V{2^S}.
\]
The binary fraction \(V/2^S\) has a one at each forward cumulative
edge cost. An empty path has \(A=x\) and shift zero.

Every rational subsequential limit of \(A\) is \(p/2^s\), where
\(p\) is the prime vertex reached by a fixed forward prefix of
total cost \(s\). Along the corresponding subsequence either the
path ends at that prefix or the cost of the next edge tends to
infinity.

To prove this, if the total costs are bounded on an infinite
subsequence, one may take the whole path fixed, because there
are only finitely many ordered compositions of a bounded cost.
Otherwise pass to \(S\to\infty\). For a limit \(A_*\), put
\(z=x-A_*\in[0,1]\).

If \(z\) is nondyadic rational, its binary expansion is eventually
periodic and has infinitely many ones. At any fixed depth the
prefix digits of the shifts agree with those of \(z\) for all
sufficiently large members of the sequence, since \(z\) is not
a dyadic boundary. Thus the gaps between the ones give an infinite
pure prime path from \(x\) with eventually periodic costs. Choose a
prime vertex \(p\) once the cost sequence is periodic. One period
composes to an affine map of slope a power of \(2\), which is a
permutation modulo \(p\). Some positive iterate returns residue
zero to zero, giving a vertex strictly larger than and divisible
by \(p\). This contradicts primality.

If \(z\) is dyadic, equality \(V/2^S=z\) occurs only finitely
often, since \(V\) is odd on nonempty paths and \(S\to\infty\).
Approaching \(z>0\) from below forces the nonterminating binary
representation of \(z\) on arbitrarily long prefixes. That
representation has a fixed finite prefix followed by all ones.
The fixed path determined by the prefix ends at a prime vertex
\(p\), and the subsequent ones give arbitrarily many unit edges.
After \(\operatorname{ord}_p(2)\) unit edges the vertex
\(2^{\operatorname{ord}_p(2)}(p-1)+1\) is a larger multiple of \(p\).
Thus the approach from below is impossible. This also covers
\(z=1\), whose representation from below is all ones.

It follows that in the dyadic case the shifts approach \(z\)
from above. Their first \(s\) digits agree with the terminating
expansion of \(z\), with \(s\) the position of its final one
(or \(s=0\) if \(z=0\)). The next one escapes to unbounded
position. The fixed prefix up to \(s\) therefore gives the prime
vertex \(p=2^s(x-z)\), and \(A_*=p/2^s\), as claimed.

## Consequence for an exact seed

Fix an odd positive integer \(D\) and at least two fixed odd
prime anchors, with one prime path from each. Suppose there is
an unbounded family of solutions
\[
D\prod_{i=1}^k P_i=2^a+1 .
\]
Pass to a subsequence on which the bounded normalised endpoints
\(P_i/2^{S_i}\) converge to \(A_i\). The identity at each stage
gives
\[
D\prod_i(P_i/2^{S_i})=2^{a-\sum_i S_i}+2^{-\sum_i S_i}.
\]
The integer \(a-\sum_i S_i\) is bounded because each normalised
endpoint stays between \(x_i-1\) and \(x_i\). The total cost tends
to infinity as \(a\to\infty\). Holding this integer constant at
\(c\) on a further subsequence yields
\[
\prod_i A_i=\frac{2^c}{D}.
\]

At least two of the \(A_i\) must be irrational. Otherwise, after
selecting the at most one potential irrational limit, all other
limits are odd primes divided by powers of \(2\), by the
classification above. Solving the product identity for the
selected limit gives a rational with an odd denominator greater
than one. This too violates the classification. The same
argument applies if all limits were rational, by selecting any
one of them.

In particular, at least two paths converge forward to genuine
infinite prime paths on this subsequence. An irrational limit
has a nonterminating binary expansion with infinitely many
ones, and every fixed prefix occurs in the corresponding finite
paths for all sufficiently large members of the subsequence.
The conclusion allows bounded endpoints on the other paths and
does not require equal total costs.
