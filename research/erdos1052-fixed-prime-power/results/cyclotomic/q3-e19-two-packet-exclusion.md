# The \(3^{19}\) branch is pure for \(v_2(a)\ge38\)

The [uniform terminal replay](q3-high-dyadic-purity.md) strengthens this result to \(t\ge7\) and covers \(3^{11}\) and \(3^{13}\) as well.

Let \(a=2^t m\), with \(m\) odd. If the fixed repeated part is
\(3^{19}\), there is no nonpure packet for \(t\ge38\), regardless
of the number of ordinary leaves. In other words, \(m=1\) at
those heights.

The [charge partition](q3-charge-bounds.md) shows that for
\(t\ge7\), a nonpure solution has \(m=\ell\) for an odd prime
\(\ell\). The two disjoint ordinary forests are rooted at
\[
  X+1,\qquad \frac{X^\ell+1}{X+1},\qquad X=2^{2^t},
\]
and both spend seven units of 3-charge. Their gains are
\[
 \frac R{1+X^{-1}},\qquad R\frac{1+X^{-1}}{1+X^{-\ell}},
 \qquad R=\frac{2187}{2048}.
\]
Thus both gains lie strictly between \(R-2^{-126}\) and
\(R+2^{-126}\). The fixed core prevents using
\(5,7,11,13,23,31,131,389,2851,101917\) in either forest.

The Fermat packet has a charged terminal because \(X+1\)
is 2 modulo 3. Every Fermat terminal \(r\) is 1 modulo
\(2^{t+2}\): the order of 2 modulo \(r\) is \(2^{t+1}\) and
2 is a quadratic residue since \(r\equiv1\bmod8\). The charged
terminal is above \(10^{12}\) for \(t\ge38\) and cannot be a
leaf. Its shift has dyadic valuation one, so a charged leaf
would have label at most \(2\cdot3^7-1\).
Reserve one unit of charge at this terminal. In the Fermat
forest, charge through \(10^{12}\) is at most six. For a lower
cut, the charge already spent and the charge of all future
leaf starts together also use at most six. The other packet
uses the full cap seven.

## Prefix and continuation bounds

Enumerate every possible downward-closed prefix through
\(2^{21}\). The variables are prime labels outside the core
whose shifts are supported on 2, 3 and already admissible
smaller ordinary primes. Exclude an ordinary divisor of
multiplicity greater than one. At selection, all ordinary
children must be open, which enforces supplier uniqueness.

To bound gain after a prefix, cover the rest of the forest
by the upward paths from its open roots and all future
leaves. A path beginning at \(p\) has gain at most
\(C(p)=(p+1)/(p-1)\). For an open root, use \(C\) evaluated
at the smallest possible future supplier, allowing any
supplier above the cutoff. For a future leaf through the
cutoff, a charge-indexed knapsack computes a product
upper bound. Above the cutoff, each charged leaf uses
at least one charge and the uncharged leaves have distinct
odd Mersenne exponents. The geometric sum bounds the
product of their path caps. Fixed-point operations round
up, and the gain of the selected prefix is exact.

Reject prefixes with no disjoint compatible prefix from
the other forest. Continue every remaining prefix through
\(10^{12}\) with exact GMP rationals. A new vertex is
\(2^b3^j\prod_{p\in D}p-1\), with \(D\) a subset of the
open roots, including the empty subset for a leaf. Larger
primality tests reject only on compositeness witnesses.
An open root's first future supplier may also use a
future child, whose prime is at least the current lower
bound on the next insertion. The continuation allows
the reserved Fermat charge above the cutoff in its tail
gain bounds. Any node cap retains the prefix conservatively.
The replay uses no cap on the number of leaves.

## Exact result

| Stage | Fermat forest | Other forest |
| --- | ---: | ---: |
| Admissible prefixes through \(2^{21}\) | 2010 | 7699 |
| Prefixes with a disjoint partner | 1798 | 1265 |
| Continuation states through \(10^{12}\) | 7374 | 4323 |
| Surviving prefixes | 8 | 4 |
| Capped runs | 0 | 0 |

All 32 remaining comparisons intersect, 16 first at 17,
two first at 127 and 14 first at 383. This violates
supplier uniqueness across the binary factors.
[Exact replay output](q3-e19-two-packet-replay.out)

## Replay

Run from this directory. The roles F and Q refer to
the Fermat and other packets, respectively.

    replay=$(mktemp -d)
    python3 check_q3_two_packet_prefixes.py build 19 2097152 "$replay"
    gmp_dir=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$gmp_dir/include" -L"$gmp_dir/lib" check_q3_two_packet_continue.cpp -lgmpxx -lgmp -o "$replay/continue"
    "$replay/continue" "$replay/F.prefixes" 2097152 1000000000000 1 5000 0 1798 19 7 > "$replay/F.continuation"
    "$replay/continue" "$replay/Q.prefixes" 2097152 1000000000000 0 5000 0 1265 19 7 > "$replay/Q.continuation"
    python3 check_q3_two_packet_prefixes.py verify "$replay"
