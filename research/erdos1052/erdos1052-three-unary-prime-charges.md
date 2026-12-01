# Three unary seed arms at fixed prime transfer

Fix a prime binary transfer \(q>3\). Allow repeated output at any
row of a binary forest with at most three seed roots, each heading
a unary path. The [charged two-arm theorem](erdos1052-charged-root-factorization.md#consequences-at-fixed-binary-transfer)
already handles at most two arms. For exactly three, any infinite
family reduces to one of the following two configurations, with
\(\ell\) a growing odd prime:

- \(a=\ell\), one fixed simple seed root 3, and two growing roots
  satisfying \(3PQ=2^\ell+1\). Necessarily \(q\equiv2\pmod3\).
  The unique charge is at the final step of one growing arm:
  \(P=4q x-1\). The other arm and the path up to \(x\) are pure.
- \(a=2\ell\), one fixed seed arm \(5\to3\), and two growing
  roots satisfying \(5PQ=2^{2\ell}+1\). The charge \(q\) is
  internal to one of these two arms.

In both cases no repeated transfer is direct at the binary seed.

If the seed does transfer \(q\) directly, no odd multiplier remains
on any arm. The [three-pure-root theorem](erdos1052-three-moving-pure-roots.md)
makes that family finite. Otherwise the three seed roots have
product \(2^a+1\), and exactly one step across the three paths from
anchor 1 has odd multiplier \(q\). If any two roots are bounded, the
[charged single-root theorem](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
makes the family finite after absorbing both into the fixed seed
factor.

For odd \(a\), one root is the simple terminal 3, and the remaining
two are growing. The fixed seed factor 3 and the charged-layer
reduction give \(a=\ell\) eventually. Neither moving arm can contain
the prime 3, as it is already a simple root. Any step on these paths
starts at a prime other than 3 or at anchor 1, and its odd multiplier
is coprime to 3. Its prime output, when greater than 3, must be
\(1\bmod3\). Thus all vertices on the two paths are \(1\bmod3\),
including the anchor. The pair product is \(3\bmod4\), so exactly
one of its roots is \(3\bmod4\). That root has final cost at least
two. A cost of three or more gives \(7\bmod8\), impossible for a
divisor of \(2^a+1\) because 2 has odd order there. The final cost
is therefore two. To go from residue one to residue one modulo 3
at cost two the multiplier must be \(2\bmod3\), so it must be \(q\),
giving the indicated last step.

For even \(a\), all seed roots are \(1\bmod4\). At least one is
\(2\bmod3\) since their product is \(2\bmod3\). Its final cost is
one, and in \(R=2m p-1\) the predecessor is divisible by 3 since
\(m\) is coprime to 3. Thus \(p=3\) and \(R=5\) or \(6q-1\).
If \(R=6q-1\) then this bounded arm already spends the unique
charge; the two remaining paths are pure and the
[two-root theorem](erdos1052-fixed-seed-odd-anchors.md) applies
with fixed multiplier \(R\). Hence only \(R=5\) remains, and the
charged-layer reduction for fixed seed factor 5 gives \(a=2\ell\).
If \(q\) were spent at a terminal, its terminal odd part could
be absorbed into a fixed odd anchor and the remaining two paths
would again be covered by the pure theorem. Thus the charge is
internal. These deductions leave only the two stated configurations.
