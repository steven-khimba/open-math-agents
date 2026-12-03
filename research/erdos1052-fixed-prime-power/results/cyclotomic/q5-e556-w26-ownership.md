# Necessary ownership at binary charge 26 and e = 556

At binary charge \(w=26\), a witness with repeated part
\(5^{556}\) must have \(a=2\ell\) for a prime \(\ell\ge1523\).
Its binary packet contains ordinary leaves 7 and 19.
The core contains ordinary 3 with supplier 11. Exactly
one of the following necessary core cases applies.

- Ordinary 31 is present, and 43 and 109 are absent.
- Ordinary 31 is absent, and 43 is present.

The possible adjusted binary packet charges are
\((4,22),(7,19),(10,16)\), up to exchange. At
\((10,16)\), the charge-10 packet has leaf 7.
The exact core continuation excludes both cases.
[Verifier](check_q5_e556_w26_ownership.py) · [Output](q5-e556-w26-ownership.out)

The full binary gain is below \(4/3\), so the binary
forest does not contain ordinary 3. This forces binary
height one. The positive core path cap, with the fixed
subtree of gain \(320/313\) paid, is below the required
core gain, so the core contains ordinary 3. A prime
divisor \(\ell\ge1523\) of the odd part is guaranteed
by the factor screen. The exact Aurifeuillean
comparison leaves the four claimed pairs and
\((1,25)\). All sum to 26 without a dyadic carry.
The same charge-saturation argument as at charge 18
then forces the odd part to be exactly \(\ell\).
[Prime factor screen](q5-t1-prime-factors.md) · [Charge saturation](q5-e556-height-one-charge18.md#the-odd-part-must-be-prime)

At \((1,25)\), the charge-1 packet must contain 7.
The exact regular-packet cuts from charge 23 exclude
a divided charge-1 packet and force 19 and 31 if
the charge-1 packet is untouched. Its companion's
gain then exceeds the positive path cap without
\(7,19,31,79\), excluding the pair.

At \((4,22)\), the charge-4 packet must contain 7.
The charge-22 packet must contain 19 or 31, since its
gain is above the cap without \(7,19,31,79\). If it
contains 31 and neither packet contains 19, the
charge-4 cut would use 7 while forbidding
\(19,31,79\). The exact replay rejects that possibility
for either local charge. Thus the binary forest
contains 19. At \((7,19)\), the modified charge-7
packet forces 7 and the other then forces 19.
For \((10,16)\) and \((13,13)\), if both lacked 7
they would each require 19. Once one packet owns
7, the other needs 19.
[Earlier exact regular-packet cuts](q5-e556-w23-ownership.md)

The regular-packet cuts also remove \((13,13)\).
Its packet without 7 would need both 19 and 31,
leaving the other no gain-compatible cut. The
same comparison excludes the orientation of
\((10,16)\) with 7 in the charge-16 packet.


The gain cap using the path from the supplier \(s\)
of 3 and the remaining positive paths is too small
for \(s\ge29\), even allowing the other positive
paths all leaves except \(7,19,79\). For \(s=23\) the
first possible positive parent is at least 229:
the multiplier on \(s\) is \(4\bmod6\), and the
candidate 91 is composite. Using that larger first
parent makes the cap too small also at \(s=23\).
The possible smaller suppliers are 11 and 17,
and 17 gives \(3^2\) in its shift. Thus \(s=11\).

If 31 is in the core, adjoining either 43 or 109 to
the already required labels overshoots its exact gain.
If the core omits both 31 and 43, the first possible
parent of 11 is 109 or a label of size at least 241.
Use the refined positive path cap at 109 and the
doubling bound at 241. Even with the whole available
positive path cap without \(7,19,31,79\), the combined
gain is below the target. Thus if 31 is absent, 43
must occur.

## The core case containing 31 is excluded

If the core contains 31, the adjusted pair must be \((10,16)\).
For \((4,22)\) and \((7,19)\), the first packet must
contain 7 and the second must contain 19. The exact
cut rejects the first packet when 19, 31 and 79
are all unavailable. For \((13,13)\), the packet
without 7 needs 31 because its gain is above the
positive path cap without \(7,31,79\). At \((10,16)\)
the same cap forces 7 in the charge-10 packet, so
the charge-16 packet owns 19.

Enumerate the two regular packets through \(2^{14}\),
with the appropriate local charge caps for their
division order. Retain the used ordinary leaf mask of
each relaxed cut. Across the two division orders,
there are 138 and 130 disjoint combined leaf masks.
All contain both 127 and 199, so the core omits them.
The masks minimal under inclusion form a list of six.
A complete relaxed core cut must avoid at least one
of the six. This further rule reduces 15,086 relaxed
core cuts to 2,462.
[Exact regular-packet cuts](check_q5_e556_w26_ownership.py)

The compiled exact continuation exhausts these 2,462
cuts in 1,522,053 states with zero completions. It
implements the same exact next-label recurrence and
positive reciprocal cap as the earlier Python verifier.
When there is no open ordinary 3, every omitted
vertex is positive modulo 3. Thus
\(2^b5^jV-1\equiv1\pmod3\) fixes the parity of the
tested charge \(j\) for known span \(b\) and child
product \(V\). The code retains the safe relaxed search
when the positive residue condition is unavailable.
The large-label cutoff on the reciprocal sieve is
also a relaxation: beyond it the path bound is
skipped. A complete run under these tests excludes
the branch with core 31. The other branch is covered below.
[Replay command and cut generator](check_q5_e556_w26_core.py) · [Compiled verifier](check_q5_e556_fixed_tail.cpp) · [Exact output](q5-e556-w26-core31.out)

## The core case containing 43 is excluded

Here the core has 43 and its forced descendants
11 and 3. It omits 31 in addition to the known
omissions 7, 19 and 79. Require the complete
cut subtree containing 3 to contain 43, which
lies below the numerical cutoff. The same
exact cut finds 34,933 cut states and 6,656
relaxed cuts. The compiled continuation visits
25,800,601 states with zero completions.

Run `python3 check_q5_e556_w26_core.py 43` from
this directory to replay this case. The option
`31` replays the preceding case. Thus neither
of the two core possibilities occurs at charge 26.
Together with the [earlier core exclusions](q5-e556-anchor-core.md),
this gives the global necessary condition \(w\ge27\)
for repeated part \(5^{556}\).
[Exact output at core 43](q5-e556-w26-core43.out)
