# Necessary ownership at binary charge 23 and e = 556

At binary charge \(w=23\), a witness with repeated part
\(5^{556}\) must have \(a=2\ell\) for a prime \(\ell\ge1523\).
Its binary forest contains ordinary leaves 7, 19 and 31.
The core contains ordinary 3 with supplier 11 and cannot
contain 43. The surviving adjusted binary packet charges
are \((4,19),(7,16),(10,13)\), up to exchange.
[Verifier](check_q5_e556_w23_ownership.py) · [Output](q5-e556-w23-ownership.out)
The exact core continuation excludes this case.
[Complete core exclusion](q5-e556-anchor-core.md#charge-23)

The exact core gain is about \(1.511157274518\).
The refined path bound for a positive core, including
the mandatory subtree of gain \(320/313\), is about
\(1.506385617178\). Therefore the core contains ordinary
3. The binary seed would supply ordinary 3 at odd
or higher even height, so \(a=2m\) with \(m\) odd.
The [prime factor screen](q5-t1-prime-factors.md)
provides a prime divisor \(\ell\ge1523\) of \(m\).
[Positive-residue path bound](q5-e556-positive-low-lanes.md)

The [Aurifeuillean gain comparison](q5-e556-aurifeuillean-lanes.md)
leaves the adjusted pairs
\((1,22),(4,19),(7,16),(10,13)\). All sum to 23 without
a dyadic carry. The two packets therefore spend all the
available binary charge and have combined gain
\(R_{23}/(1+4^{-\ell})\). Exactly as at charge 18, a second
large prime index would supply a disjoint charged untouched
packet, the only smaller prime indices 3 and 11 would force
a disjoint low ordinary vertex, and \(\ell^2\) would force
an impossible positive-normalized neutral signed quotient.
Thus \(m=\ell\).
[Charge saturation proof](q5-e556-height-one-charge18.md#the-odd-part-must-be-prime)

For \((1,22)\), the charge-1 packet must contain 7 by the
positive path cap. The exact cut through \(2^{14}\) rejects
a divided charge-1 packet outright, since it would have
ordinary charge zero. The same cut at ordinary charge one
rejects the omission of either 19 or 31, with 79 unavailable
in both tests. Thus all three leaves belong to the first
packet. The other packet's gain is too large for the cap
without \(7,19,31,79\), excluding this pair.

At \((4,19)\) and \((7,16)\), the packet of lower charge
must contain 7 by the path cap without 7 or 79.
The other packet then requires 19 by its cap without
\(7,19,79\). For the packet that contains 7, the already
verified charge-4 and charge-7 cuts exclude the omission
of 31 when 19 and 79 are unavailable. At \((10,13)\),
if neither packet contained 7 then both would require 19,
which is impossible. The other packet must contain both
19 and 31, since its gain exceeds the caps without
\(7,19,79\) and without \(7,31,79\), whichever packet
contains 7.
[Exact regular-packet cuts](q5-e556-height-one-charge18.md)

The core's ordinary 3 has a negative-residue supplier
\(s\). The gain bound from its upward path and the
remaining positive paths is
\[
 \frac{320}{313}\frac43\left(1+\frac1s\right)
 \left(1+\frac{2}{4s-2}\right)L,
\]
where \(L\) is the cap with leaves \(7,19,31,79\)
forbidden. The expression decreases with \(s\) and
is already too small for \(s=23\). The possible smaller
ordinary suppliers are 11 and 17, and 17 would supply
\(3^2\). Hence \(s=11\). If 43 were also present, the fixed
subtree and \(\{3,11,43\}\) would exceed the core gain.
