# The five-leaf gain gap for the pure 3^19 Fermat packet

If a pure Fermat packet with repeated part \(3^{19}\) and
\(a=2^t\) exists for \(t\ge50\), it has at least six ordinary
leaves. Its sixth smallest leaf is at most \(2^{65}\).
This result uses exact rational computation.
The [six-leaf replay](fermat-e19-six-leaves.md) continues this argument.

The packet has gain \(G=R/(1+2^{-2^t})\), where
\(R=4782969/4194304\), and spends 14 units of 3-charge. Its
ordinary forest avoids the fixed-core primes
(5,7,11,13,23,31,131,389,2851,101917). A charged terminal
prime \(r\) exists because the Fermat seed is 2 modulo 3.
Since \(r\equiv1\bmod 2^{t+1}\) and
\(2^{2^t}\equiv-1\bmod r\), the quadratic character of 2
gives \(r\equiv1\bmod 2^{t+2}\). Also \(v_2(r+1)=1\),
so a charged leaf equal to \(r\) would satisfy
\(r\le2\cdot3^{14}-1<2^{t+1}\). Consequently at most 13
units of charge occur on leaves. Both this bound and
the local charge bound below persist in a downward-closed
subforest of a genuine packet.
[Fixed core and gain](q3-charge-bounds.md)

## The numerical exclusion

The computation excludes gains \(G'\) in
\([R-2^{-60},R)\) for finite downward-closed ordinary
forests avoiding the fixed core, with at most five leaves,
at most 13 total units of leaf charge, and at most
13 units of total charge through \(619772115526903589\).

The earlier bit-41 gap already excludes at most four
leaves with at most 13 units of charge below \(10^{14}\).
If the fifth leaf exceeded \(2^{47}\), deleting its
upward path would lose at most \(4/(p_5-1)\) of the gain.
The resulting support would lie in the bit-41 gap since
\(2^{-60}+4/2^{47}<2^{-41}\).

For exactly five leaves, the residue path caps force the
first two leaves to be \((17,47)\) or \((17,53)\) and bound
the next two. These caps use the stated local charge and
leaf charge bounds, so apply to the numerical forests as
well. Listing \(2^b3^j-1\le 2^{47}\) and combining the
five depth-six path caps leaves 182 candidate tuples.
[Earlier gap](fermat-fixed-lane-small-leaves.md),
[leaf bounds](residue-path-gain-caps.md)

The frontier join and continuation use the same
decomposition as the five-leaf \(3^{13}\) computation.
All prefix vertices through 10000 occur in pairwise
disjoint rooted closures. Exact interval joins over
their leaf masks and pending leaves give 109 single
closures, 4721 disjoint pairs, and 35357 checkpoints.
The GMP continuation takes 1688034 states through
\(10^{15}\), leaving 64 endpoints. It allows arbitrary
charge above that first cutoff in its tail estimates.
The first-supplier band test uses the remaining budget to
close all 64 in 101 states. The largest upper endpoint
of any band queried is \(619772115526903589\).
[Frontier construction](fermat-e13-five-leaves.md),
[continuation output](fermat-e19-five-stage1.out)

## The terminal floor and the sixth leaf

For \(t\ge58\) the congruence \(r\equiv1\bmod 2^{t+2}\)
alone puts the charged terminal beyond the largest band.
For \(50\le t\le57\), enumerate that congruence class
through the largest band. Require \(r\equiv2\bmod3\) and
exclude candidates whose shifts are divisible by a
fixed-core prime. Supplier uniqueness gives the latter
restriction. The remaining candidate counts by height
are (26,13,7,3,1,1,1,0). Modular exponentiation rejects
all of them. Thus a genuine packet has at most 13 units
of total charge through the required floor.

The genuine packet lies in the excluded interval, so it
has at least six leaves. If \(p_6>2^{65}\), keep the
first five leaves and delete the union of upward paths
from the others. The residue caps bound the lost log
gain by \((14\cdot3/2+77/30)/(p_6-1)\), even counting
all 14 possible charged leaves. The gain loss is at
most \(R\) times this bound, with
\(R(14\cdot3/2+77/30)<27\). As
\(2^{-128}+27/2^{65}<2^{-60}\), the retained support
would still be in the excluded interval. This proves
the bound on the sixth leaf.

For an exactly six-leaf packet, there is only one path
to delete. The loss is at most \(2R/(p_6-1)\) by the
single-path cap. Since \(2^{-128}+2R/2^{62}<2^{-60}\),
the same argument improves the bound in this case to
\(p_6\le2^{62}\).

## Replay

Run from this directory. The continuation normally exits
with status 1 and prints the 64 endpoints for the last
stage.

    replay=$(mktemp -d)
    python3 check_fermat_e19_five_envelope.py > "$replay/tuples"
    python3 check_fermat_e13_five_frontier.py 10000 60 "$replay/tuples" 19 > "$replay/frontier"
    gmp_dir=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$gmp_dir/include" -L"$gmp_dir/lib" check_fermat_e13_five_continue.cpp -lgmpxx -lgmp -o "$replay/continue"
    "$replay/continue" "$replay/frontier" 1000000000000000 60 0 35357 19 > "$replay/stage1"
    python3 check_fermat_e13_six_seed_band.py "$replay/stage1" 60 19
    python3 check_fermat_e19_five_terminal_floor.py
