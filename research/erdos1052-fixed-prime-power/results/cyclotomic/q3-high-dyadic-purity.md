# Purity of the high binary exponents for \(3^{11},3^{13},3^{19}\)

Let \(a=2^t m\), with \(m\) odd. For each of the fixed
repeated parts \(3^{11},3^{13},3^{19}\), every solution
with \(t\ge7\) has \(m=1\). This result has no restriction
on the number of ordinary leaves.

The [positive charge partitions](q3-charge-bounds.md)
give the possible binary-side charge splits. Every binary
packet charges at these heights by the
[neutral packet exclusion](neutral-packet-residue-bounds.md),
using \(X=2^{2^t}\ge3^{19}\). Thus if \(m>1\), it must be
an odd prime and there are exactly two packets. In the
order Fermat packet, other packet, the splits still
allowed before the present replay are \((4,4),(6,2)\) for
\(3^{11}\), \((7,2)\) for \(3^{13}\), and \((7,7)\) for
\(3^{19}\). In every case the gain of each packet is
within \(2^{-126}\) of its own dyadic lane.

## A uniform terminal reserve

A Fermat packet has a charged terminal since its seed
is 2 modulo 3. Every Fermat terminal prime is 1 modulo
\(2^{t+2}\), by the order of 2 and its quadratic character.
Enumerate this residue class through \(2\cdot10^9\),
restricting to residues 2 modulo 3 and checking the
Fermat congruence by modular exponentiation. Only heights
\(9,10,11,12,18,23\) yield candidates. For each such
height, exact trial division and downward closure certify
a Fermat prime factor that creates a repeated ordinary
demand, either inside its closure or with the fixed core.
Consequently these heights are impossible for all three
cores, even for pure packets. For \(t\ge29\) the root
congruence alone puts the terminal above the cutoff.

The charged terminal cannot be a leaf, since its shift
would then equal \(2\cdot3^j\) with \(j\le7\).
Reserve one unit of the Fermat packet's charge above the
cutoff. In the initial search, all future leaf starts
and the already spent charge together respect this
reduced cap. The exact continuation may allocate the
reserved unit to the gain tail above the cutoff.
[Exact terminal scan](q3-early-terminal-reserve.out)

The same closure replay also excludes heights \(4,5,6\)
for all three cores, height 1 for \(3^{13},3^{19}\),
height 2 for \(3^{11},3^{13}\), and height 3 for \(3^{19}\).

## Disjointness replay

The [prefix and continuation bounds](q3-e19-two-packet-exclusion.md)
apply to each split with the appropriate lane and fixed core.
The initial prime cutoff is 32768 for \(3^{11}\) and \(3^{13}\),
and \(2^{21}\) for \(3^{19}\). All continuations use
\(2\cdot10^9\). Surviving prefixes on the two sides are compared
exactly for disjointness. A cap, if reached, counts the affected
prefix as surviving. None was reached in these replays.

| Repeated part | Charges | Compatible initial prefixes | Final survivor counts | Disjoint final pairs |
| --- | --- | ---: | ---: | ---: |
| \(3^{11}\) | \(4,4\) | \(34,871\) | \(0,54\) | 0 |
| \(3^{11}\) | \(6,2\) | \(2251,10\) | \(103,0\) | 0 |
| \(3^{13}\) | \(7,2\) | \(418,2\) | \(16,0\) | 0 |
| \(3^{19}\) | \(7,7\) | \(1798,1265\) | \(63,47\) | 0 |

For \(3^{19}\), all 2961 comparisons intersect at a verified
ordinary prime, so the two packets cannot coexist.
[Replay \(3^{11},(4,4)\)](q3-11-two-packet-4-4-replay.out),
[replay \(3^{11},(6,2)\)](q3-11-two-packet-6-2-replay.out),
[replay \(3^{13}\)](q3-13-two-packet-7-2-replay.out),
[replay \(3^{19}\)](q3-19-two-packet-7-7-replay.out)

## Replay commands

Run from this directory. Use core, fc and qc from each row
above, and set start to the corresponding initial cutoff.

    replay=$(mktemp -d)
    python3 check_q3_early_terminal_reserve.py
    python3 check_q3_two_packet_prefixes.py build "$core" "$start" "$replay" "$fc" "$qc"
    gmp_dir=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$gmp_dir/include" -L"$gmp_dir/lib" check_q3_two_packet_continue.cpp -lgmpxx -lgmp -o "$replay/continue"
    nf=$(wc -l < "$replay/F.prefixes")
    nq=$(wc -l < "$replay/Q.prefixes")
    "$replay/continue" "$replay/F.prefixes" "$start" 2000000000 1 25000 0 "$nf" "$core" "$fc" > "$replay/F.continuation"
    "$replay/continue" "$replay/Q.prefixes" "$start" 2000000000 0 25000 0 "$nq" "$core" "$qc" > "$replay/Q.continuation"
    python3 check_q3_two_packet_prefixes.py verify "$replay"
