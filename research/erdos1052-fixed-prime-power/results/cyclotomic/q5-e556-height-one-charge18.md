# The remaining height-one case at binary charge 18

Suppose an H2 witness has repeated part \(5^{556}\), binary
charge 18, and \(a=2m\) for odd \(m\). For any prime divisor
\(\ell\ge1523\) of \(m\), the first two inherited Aurifeuillean
packets must have adjusted charges 8 and 10. The packet
with charge 8 contains ordinary 3 and its supplier 11.
The packet with charge 10 contains ordinary leaf 7.
The core contains ordinary 19 and 31, and \(m=\ell\) is prime.
These are necessary binary restrictions in either sign order.
The later exact core cut excludes the branch entirely.
[Complete core exclusion](q5-e556-anchor-core.md)
[Source](check_q5_e556_height_one_charge18.py) · [Output](q5-e556-height-one-charge18.out)

The [height-one factor screen](q5-t1-prime-factors.md)
provides the large prime divisor \(\ell\). The
[positive-core calculation](q5-e556-positive-low-lanes.md)
shows that the core cannot contain ordinary 3 and must
contain 19 and 31. The pooled path cap, after paying the
fixed core subtree and removing its sole leaf 79, is
too small for a witness in which all ordinary vertices
are positive modulo 3. Thus ordinary 3 is in the
binary forest. If it were outside both first inherited
packets, their gains and the separate contribution
\(4/3\) of ordinary 3 would exceed the total binary
gain for every admissible pair of positive adjusted
charges.
[Aurifeuillean gain bounds](q5-e556-aurifeuillean-lanes.md)

The exact check then leaves the ordered adjusted pairs
\[
 (1,17),\ (16,2),\ (4,14),\ (13,5),\ (7,11),\ (10,8),
\]
where the second coordinate lies in the packet containing
ordinary 3. The first coordinate's packet is positive
modulo 3 and must contain 7, because its gain is too
large for the path cap with leaves \(7,19,31,79\)
forbidden. The cases with first coordinate 13 and 16
require gain below \(8/7\), contradicting leaf 7.

For first coordinates 1, 4 and 7, enumerate the complete
ordinary cut through \(2^{14}\), with leaf 7 required
and 19, 31 and 79 forbidden. Check separately the two
possible local shift-charge caps for the divided and
untouched factor. The cut subtrees have disjoint leaf
masks and exact gains. Bound the omitted gain by paths
from the chosen frontier and fresh leaves, using an
outer sieve through \(2^{16}\). All six cases are rejected.
[Compatible path cap](q5-frontier-paths.md)

Let \(s\) be the unique supplier of ordinary 3 in the
remaining packet of adjusted charge 8. Its gain is
bounded above by
\[
 \frac43\left(1+\frac1s\right)
 \left(1+\frac{2}{4s-2}\right)L,
\]
where \(L\) is the pooled positive path cap with
\(7,19,31,79\) forbidden. The first positive parent of
\(s\), when present, is at least \(4s-1\), because its
shift multiplier on \(s\equiv2\pmod3\) is even and is
\(1\bmod3\). Doubling minus one bounds the rest of the
path. Every vertex off the path from ordinary 3 is
covered by a path from another leaf. Thus the product
still bounds the gain when upward paths meet. The
displayed bound decreases with \(s\) and is already
below the required gain at \(s=17\). The smallest
possible ordinary supplier is 11, and the next possible
prime is 17. Hence \(s=11\).

## The odd part must be prime

The two adjusted charges sum to exactly 18, and
\(R_8R_{10}=R_{18}\). Thus the first two inherited packets
use all binary shift charges and have combined gain
\(R_{18}/(1+4^{-\ell})\). Every other binary packet
combined would have gain
\[
  \frac{1+4^{-\ell}}{1+4^{-m}}<1+4^{-\ell}
\]
and charge zero. A second prime divisor at least 1523
would give a disjoint untouched first packet whose
neutrality is already excluded. The only possible
smaller prime factors are 3 and 11. They would force
13 and 397 respectively into a disjoint binary packet,
each with gain above the displayed bound. The disjointness
in these arguments follows from
\(\gcd(4^u+1,4^v+1)=4^{\gcd(u,v)}+1\) for odd
\(u,v\), and from uniqueness of ordinary suppliers.

If instead \(\ell^2\mid m\), consider the inherited signed
quotient from \(H_-(\ell)\) to the factor of matching inherited
sign at exponent \(\ell^2\). It is a divisor of
\((4^{\ell^2}+1)/(4^\ell+1)\), hence is disjoint from the
first two packets in a witness and is 5-free. Its normalized
seed relative to \(2^{\ell^2-\ell}\) is strictly above one:
the denominator relative to \(2^\ell\) is below one and the
numerator is either above one or closer to one from below.
The quotient's seed ratio is also at most
\((1+2^{-760})/(1-2^{-760})\). Being neutral, it would therefore
require gain near 2, above the allowed remaining gain.
This excludes \(\ell^2\) and leaves \(m=\ell\).
[Signed quotient divisibility](q3-t1-aurifeuille.md)
