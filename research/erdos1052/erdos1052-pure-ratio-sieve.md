# Exact exclusions for rational ratios of pure prime-path limits

Let \(\alpha,\beta\) be the normalized limits of two
infinite pure prime paths. The limits cannot have ratio
\(2^jA/B\) for any integer \(j\) and any coprime odd
\(1\le B<A\le127\) with \(B\le31\), even after exchanging
the paths. The [exact carry-graph verifier](erdos1052-pure-ratio-sieve.py)
excludes all 737 such pairs. The
[direct arguments for 3 and 5](erdos1052-pure-ratio-three.md)
give small examples without graph enumeration.

## Carry states and marked residues

Shifting one dyadic time coordinate absorbs \(2^j\).
In that common coordinate let \(p_s=\lceil 2^s\alpha\rceil\),
\(q_s=\lceil 2^s\beta\rceil\), after choosing
\(\beta/\alpha=A/B\). Beyond any fixed initial segment
the identity
\(p_{s+1}=2p_s-\epsilon_s\) has \(\epsilon_s\in\{0,1\}\);
the one bits are exactly the steps where \(p_{s+1}\) is
a marked prime of the path. Write \(\eta_s\) for the
other bits. The carry \(k_s=Ap_s-Bq_s\) is an integer
in \((-B,A)\), since the normalizations are irrational
and \(A\alpha=B\beta\). It updates by
\[
 k_{s+1}=2k_s-A\epsilon_s+B\eta_s .
\]

At sufficiently late marks, the prime residues modulo
15 and the successive costs settle into one of two
[classes](erdos1052-one-terminal-chain.md#restrictions-on-the-infinite-chains).
The marked residues are 1 for costs \(1\bmod4\) and
13 for costs \(3\bmod4\). For any fixed extra odd
prime \(r\), a late marked row avoids \(0,-1\bmod r\).
Primality forbids 0, and the sole odd factor of its
successor is its predecessor, another prime larger than
\(r\). The verifier applies this extra sieve with primes
7, 11 and 13 as needed. The carry gives additional
conditions at primes dividing \(A\) or \(B\).
If \(r\mid A\), a mark on the second path requires
\(k\not\equiv0,B\bmod r\). If \(r\mid B\), a mark on
the first path requires \(k\not\equiv0,-A\bmod r\).

For each assignment of the two cost classes, build the
finite directed graph tracking \(k_s\), both elapsed
times since the last mark modulo four, and \(p_s,q_s\)
modulo the small-prime sieve modulus. Start at any
possible mark of the first path, allowing arbitrary
phase and consistent residue on the second. Its phase
can be zero even at an unmarked time. Subsequent
edges enforce the carry bound, the mark phases and the
residue restrictions. These are necessary conditions
for an infinite pair of prime paths.

Any infinite word with infinitely many marks on both
paths has a final strongly connected component supporting
both types of marks. If such a component has as many
internal edges as vertices, every vertex has exactly
one outgoing edge there. The word is then eventually
periodic. In one path, a full period acts by an affine
map with leading coefficient a power of two. It is
invertible modulo a late marked prime, so some later
marked prime would be divisible by that earlier one.
Thus any component supporting a pair of prime paths
must carry both types of marks and have branching.

Of the 737 ratios, 45 still have such a component
after the mod-15 and carry restrictions. Adding 7
leaves 13, adding 11 leaves seven, and adding 13
excludes the last seven. The calculation does not
decide rational ratios outside the indicated range.

## Injectivity for paths with a small odd multiplier budget

Fix a simple prime head, a finite repeated support \(R\),
and an odd integer \(D\le127\) supported on \(R\).
Consider finite or infinite unary prime paths from that
head, with all vertices outside \(R\) and total odd
multiplier product dividing \(D\). Normalize by the
product of all multipliers. Distinct paths have distinct
normalized values or limits.

In fact, a finite endpoint has normalized denominator
exactly \(2^s d\), where \(s\) is its dyadic cost and \(d\)
its odd multiplier product, because the numerator is a
simple prime outside \(R\). Equal finite normalizations
therefore have the same endpoint. An infinite path has
irrational normalization by
[unary-chain irrationality](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance),
so its value does not coincide with a finite one.

Once an infinite path spends its last odd multiplier,
its tail is pure. Equality of two full normalizations
would give a ratio \(2^j d_1/d_2\) of the intrinsic
pure limits. If the two odd factors are distinct,
the reduced odd numerator and denominator divide \(D\)
and are coprime, so the smaller is at most \(\sqrt D\).
The ratio exclusion applies. If the factors agree, both
pure tails share the same limiting dyadic normalization
at the original absolute cost indices. The ceiling
representation then gives the same eventual marked
primes. An endpoint determines its predecessors:
its successor has exactly one odd prime factor outside
\(R\) when the path continues downwards. Starting from a
common vertex, both paths therefore agree back to the
fixed head.
