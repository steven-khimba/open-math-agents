# Two moving pure roots at a fixed odd seed

Fix an odd positive integer \(D\) and odd prime anchors \(x,y\).
Consider solutions
\[
D P Q=2^a+1,\qquad a\ge1,
\]
in which \(P,Q\) are the endpoints of prime paths from \(x,y\),
respectively. A path is pure if each edge is \(p\mapsto 2^u p-1\)
for some integer \(u\ge1\). Empty paths are allowed.

For \(D>1\), only finitely many solutions exist unless
\(D=2^b+1\) for a power of two \(b\). Even in that case, all but
finitely many solutions have \(a=bm\) with \(m\) an odd prime, and
both \(P,Q\) have order \(2bm\) for the base \(2\). These conclusions
also allow the anchor \(3\). The binary-prefix arguments below, together
with the [uniform finite-state certificate](erdos1052-fixed-seed-uniform.md),
prove finiteness for every exceptional Fermat factor \(D=2^b+1\),
including composite values of \(D\). The unit factor \(D=1\) is treated in the
[two moving pure roots at a unit odd seed](erdos1052-moving-root-unit-seed.md)
note.

## A bounded factor forces a finite family

For a fixed odd \(E\ge1\) and a fixed odd prime anchor \(x\), there
are only finitely many pure path endpoints \(P\) satisfying
\(EP=2^h+1\) for an integer \(h\ge1\).

For a nonempty path, put \(S=\sum_j u_j\) and write
\(P=2^S x-V\), where \(0<V<2^S\). Its shift \(V\) has ones at the
proper cumulative edge costs read backwards from the root, starting
at bit zero. Thus the binary fraction \(V/2^S\) has ones at
positions given by the forward cumulative edge costs, including
position \(S\). Since \(x-1<P/2^S<x\), the integer \(c=h-S\)
ranges over a fixed finite set:
\[
2^c=E(P/2^S)-2^{-S}\ \in\ (E(x-1)-1,Ex).
\]
Fix a choice of \(c\).

If \(E>1\), the nondyadic rational \(z=x-2^c/E\) satisfies
\(2^S z=V+1/E\), so its first \(S\) binary digits determine the
path uniquely. Unbounded \(S\) would give an infinite prime path
whose edge costs are the gaps between consecutive ones of the
binary expansion. A nondyadic rational has an eventually periodic
binary expansion with infinitely many ones, so the costs would
be eventually periodic. Take a vertex \(p\) once the cost sequence
is periodic. A period of edges composes to an affine map with a
power of \(2\) as its slope. The map is a permutation modulo \(p\).
Some positive number of periods returns the residue \(0\) to \(0\)
and produces a vertex strictly larger than and divisible by \(p\).
This contradicts primality.

If \(E=1\), then \(2^c>x-1-2^{-S}>1\), so \(2^c\) is an integer.
The identity \(P/2^S=2^c+2^{-S}\) gives \(2^c=x-1\).
Consequently \(V=2^S-1\), and every edge is unit. The vertex at
depth \(j\) is \(2^j(x-1)+1\). For
\(j=\operatorname{ord}_x(2)\), it is a multiple of \(x\) exceeding
\(x\), so \(S\) is bounded. An empty path has \(P=x\) and
contributes at most one exponent. This proves the assertion.

In particular, for fixed \(D,x,y\), if either \(P\) or \(Q\)
ranges over a bounded set, the other root and \(a\) have only
finitely many possibilities. Apply the assertion with \(E\)
equal to \(D\) times the bounded prime.

## The odd part of the exponent

Assume \(D>1\). For any prime divisor \(r\) of \(D\), the order
\(t=\operatorname{ord}_r(2)\) is even and \(a\equiv t/2\bmod t\).
Thus \(b=2^{v_2(a)}=2^{v_2(t)-1}\) is fixed. Write \(a=bm\)
with \(m\) odd. If \(d>1\) is a proper divisor of \(m\), then
\[
2^{bd}+1 \mid 2^{bm}+1.
\]
Both this divisor and its cofactor exceed \(D\) once \(d\) is
large enough, since \(m/d\ge3\) and the cofactor is at least
\(2^{2bd}-2^{bd}+1\). Each factor must therefore take exactly
one of the two prime factors \(P,Q\) beyond \(D\), counting
multiplicity. Formally, first allocate prime multiplicities
from \(D\) and then allocate the two remaining prime copies
to the two factors. Since each exceeds \(D\), both require
one of those two copies. Hence \(2^{bd}+1=E P\) or \(E Q\)
for some \(E\mid D\). The one-root assertion shows that such
\(d\) are bounded uniformly. A composite odd \(m\) has a proper
divisor at least \(\sqrt m\), so only finitely many composite
\(m\) can occur.

Now consider arbitrarily large prime \(m\). By the bounded-root
assertion, only finitely many solutions have either root dividing
\(2^b+1\). For any other root \(R\in\{P,Q\}\),
\(2^{bm}\equiv-1\bmod R\) shows that the order of \(2\) has
2-part \(2b\) and odd part dividing \(m\). The order cannot
equal \(2b\), since that would imply \(R\mid 2^b+1\). Thus
\(\operatorname{ord}_R(2)=2bm\), and \(P,Q\equiv1\bmod m\).
Fermat's little theorem gives
\[
D\equiv 2^{bm}+1\equiv 2^b+1\pmod m.
\]
For unbounded prime \(m\), this forces \(D=2^b+1\).

## Binary-prefix obstructions

Suppose an infinite family exists. By the one-root result, pass
to a sequence on which both roots tend to infinity. The total
costs \(S_1,S_2\) of their paths also tend to infinity, since the
anchors are fixed. Write \(P=2^{S_1}x-V_1\) and
\(Q=2^{S_2}y-V_2\) as above. Both roots exceed the corresponding
powers \(2^{S_i}\), so \(a\ge S_1+S_2\) and
\[
D V_1V_2\equiv1\pmod{2^{\min(S_1,S_2)}}.
\]

A prime \(7\bmod8\) cannot divide \(2^a+1\), since \(2\) has odd
order at any such prime. Thus either final edge has cost one or
two. Reducing the edges modulo \(3\), an anchor greater than \(3\)
permits cost two only on its first edge. An anchor \(3\) produces
residue \(2\bmod3\) after its first edge, then \(1\bmod3\) after
its second edge. From state \(1\bmod3\), all subsequent edges have
odd cost and preserve that state. Therefore, for either anchor,
a cost-two edge cannot occur after the second edge. Paths with
only one edge give bounded roots because the final cost is at
most two, and can be discarded in the infinite-family argument.

### The case \(D=3\)

In \(3PQ\equiv1\bmod4\), exactly one root is \(3\bmod4\), so
exactly one final edge has cost two. That path must start at
\(3\) and have precisely two edges, costs \(u,2\). Its shift is
\(V_1=1+2^2=5\). For all sufficiently large costs, the shift
congruence forces
\[
V_2\equiv 15^{-1}\equiv239\pmod{256}.
\]
The low eight bits of \(239\) have markers at
\(0,1,2,3,5,6,7\). The gap of two from bit \(3\) to bit \(5\)
has at least two edges below it, since markers at \(6\) and \(7\)
follow it in reverse order. Thus the gap is a cost-two edge
after the second edge from its anchor, which is impossible.

### Finite certificates for larger factors

For a fixed power of two \(b\ge2\) and \(D=2^b+1\), the exponent
reduction gives \(a=bm\) with \(m\) an odd prime and both roots of order
\(2bm\), after finitely many exceptions. Both roots are therefore
\(1\bmod2b\). Put \(h=v_2(2b)\). For sufficiently large members of an
infinite family, the total costs exceed any fixed precision \(N\ge h\).
The corresponding shifts \(V_i\equiv-P_i\bmod 2^{S_i}\) consequently
have an initial block of \(h\) ones, with a marker at every position
from zero through \(h-1\).

At a marker at position \(k\), track the possible residues modulo each
odd auxiliary prime \(\ell\) of the vertex at reverse cumulative
cost \(k\). The marker at position zero corresponds to the root.
If the next marker is at \(j>k\), move each residue \(r\) to
\[
(r+1)2^{-(j-k)}\pmod\ell .
\]
Remove residue zero. In a sufficiently large member of the family,
every prime at reverse cumulative cost less than the chosen \(N\)
exceeds all the auxiliary primes, since the root after a segment
of cost \(k\) is at most \(2^k\) times the vertex starting the
segment. Therefore the true residue remains among the possibilities.
Tracking possible residues independently for each \(\ell\) suffices:
any actual path satisfies the restrictions at every prime.

After taking the initial block of unit edges from all nonzero root
residues, extend each shift pair one bit at a time. At each position
\(j\), retain the pairs satisfying the reverse residue conditions
and \(D V_1V_2\equiv1\bmod2^{j+1}\). The
[runnable certificate](erdos1052-fixed-seed-prefix.py) implements this
recursion with auxiliary primes \(3,5,7,\dots,97\). Since both
shifts and \(D\) are odd, the product condition at the next bit
fixes the exclusive-or of the two new bits. The certificate checks
both assignments consistent with it.

The certificate gives zero surviving pairs at the following precisions.

| \(b\) | Bits |
| ---: | ---: |
| 2 | 27 |
| 4 | 72 |
| 8 | 41 |
| 16 | 61 |
| 32 | 84 |
| 64 | 142 |
| 128 | 262 |
| 256 | 532 |
| 512 | 1100 |
| 1024 | 2150 |
| 2048 | 4196 |
| 4096 | 8292 |

Any sufficiently large member of an infinite family would contribute
a surviving pair at the indicated precision, which proves finiteness
for these fixed factors. This finite computation leaves the larger
Fermat factors outside the stated list open.
