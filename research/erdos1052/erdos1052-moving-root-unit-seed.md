# A bounded root at a unit odd seed

Fix any number of odd prime anchors. A pure path from an anchor
consists of prime vertices with edges \(p\mapsto 2^u p-1\) for
integers \(u\ge1\). Empty paths are allowed. Suppose the endpoints
\(P_i\) satisfy
\[
 D\prod_i P_i=2^a+1,\qquad a\ge1,
\]
with a fixed odd \(D\equiv1\bmod3\). Then at least one endpoint
is either its own anchor or the prime \(5\).

If \(a\) is odd, the right side is divisible by \(3\) and \(D\)
is coprime to \(3\). One endpoint is therefore \(3\), which
must be its own anchor because each nonempty pure path increases
strictly.

If \(a\) is even, the endpoint product is \(2\bmod3\), so some
endpoint \(R\) is \(2\bmod3\). Every prime divisor of \(2^a+1\)
has order for the base two with the same power of two as \(2a\).
Indeed if the order is \(t\), then \(a\equiv t/2\bmod t\).
It follows that \(R\equiv1\bmod4\). If its path is nonempty,
the last edge must have cost one, because every higher cost
gives \(3\bmod4\). Thus \(R=2p-1\) for a prime \(p\), and
\(R\equiv2\bmod3\) forces \(p=3\) and \(R=5\).

In particular, given two fixed anchors and \(D\equiv1\bmod3\),
one root ranges over a finite set. For each value \(R\) of this
root, apply the
[one-root lemma](erdos1052-moving-root-fixed-seed.md#a-bounded-factor-forces-a-finite-family)
with fixed multiplier \(DR\). It gives only finitely many
possibilities for the other root and \(a\). This proves the
two-root unit seed case, including paths anchored at \(3\).

For a unit seed with more paths and a power-of-two exponent
\(a\ge4\), the same bounded root actually bounds the exponent:
every prime divisor has order exactly \(2a\). For other exponents
and more paths, the
[fixed-path factorisation bound](erdos1052-three-moving-pure-roots.md#factoring-the-exponent)
restricts the odd part of \(a\).
