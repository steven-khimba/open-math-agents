# A finite two-arm cut for the charged \(3^{11}\) Fermat root

Assume a pure Fermat exponent \(a=2^t\) for the \(3^{11}\) core with
\(t\ge137\). At \(t\ge94\) exactly one Fermat root \(r\) is charged and its
charge is one. Suppose this root has two ordinary children \(p,q\)
above \(71\cdot2^{137}\). Let \(D\) denote the product of its other
ordinary children. If \(D\le3{,}000{,}000\) and these other children
are all \(1\bmod3\), the two high children cannot both descend
through 138 visible bits by pure uncharged steps.

A pure step has a single ordinary child and shift
\(p+1=2^k p'\), or has no child and \(p+1=2^k\). In the latter
case we can continue with the formal value 1 indefinitely.
The size conditions ensure all actual primes visited by the check
are greater than 71, since the total exponent divided out is
at most 137. The proof permits a mixed vertex below the visible
portion and does not screen its unobserved shift.

Indeed \(r+1=6D p q\) and \(r\equiv1\bmod2^{t+2}\), so
\[
  (-p)(-q)\equiv (3D)^{-1}\pmod{2^{t+1}}.
\]
Use \(t\ge137\) to supply all 138 bits. The signed pure-shift
expansions, parity of the gaps and exact bit lift are described in
[the two-child proof](../cyclotomic/fermat-two-children.md).
The replay propagates ordered pairs of tail residues modulo 5 and
7. These exclude 0 by primality and \(-1\) by the existing suppliers
of 5 and 7. It also checks that the reconstructed root \(6D p q-1\)
is nonzero modulo both primes.

For each additional small prime through 71, the replay checks
whether the visible pure steps can start with some nonzero residue
and keep every visited vertex nonzero. It allows a terminal residue
of \(-1\) when the next shift is unseen. It again removes a pair if
every combination of surviving start residues makes \(6D p q-1\)
zero modulo that prime. A separate compatible pair is allowed for
each modulus, making this a necessary-condition check.

The [script](fermat-e11-two-arms.py) checks all 15,595 admissible
products in this range. These are enumerated by disjoint ordinary
closures avoiding the fixed core and spending at most seven
units of charge away from \(r\), as in the
[single-path replay](fermat-e11-high-spine.md). The root product
\(D=87211\) needs the full 138 bits. The check leaves the cases of
larger side products, early mixed descendants, and other placements
of the first high fork open.
