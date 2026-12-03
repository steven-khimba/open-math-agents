# Leaf rank and charge in the exactly-seven \(3^{19}\) Fermat branch

At \(a=2^t\) with \(t\ge50\), suppose the pure Fermat
packet with repeated part \(3^{19}\) has exactly seven ordinary
leaves. The seventh leaf is at most \(2^{61}\) by the
[large seventh-leaf projection](fermat-e19-seven-large-leaf.md).
The fifth is at most \(2^{44}\), since deleting the three
largest paths would otherwise place the retained support
in the bit-41 four-leaf gap.

The first four leaves satisfy the [residue path caps](residue-path-gain-caps.md).
Enumerating all seven leaf labels and applying the depth-six
path caps gives 15,917 tuples. The gain target here is
\(R-2^{-82}\), where \(R=4782969/4194304\).
The full packet spends 14 units of 3-charge. A charged
terminal lies above \(3\cdot10^{18}\) for \(t\ge50\), and it
is not a leaf. Therefore the leaf charge is at most 13, and
at most 13 units of charge can occur below that cutoff.

## Projections to smaller ranks

For each candidate seven-leaf tuple and each rank
\(j=3,4,5\), delete the upward paths of the leaves of rank
greater than \(j\). The remainder is downward closed and
has exactly the first \(j\) leaves. Its charge through
\(3\cdot10^{18}\) is at most 13 minus the sum of the charges
at the deleted leaves. This remains true if some deleted
leaf itself is above the cutoff, since the total packet
budget is 14 and the reserved terminal is distinct from
every leaf.

For each retained prefix and its resulting charge cap, run
the exact GMP continuation from the empty prefix with those
leaves pending. A zero-endpoint replay at bit \(b\) excludes
gains in \([R-2^{-b},R)\). For the projected support, the
gain loss relative to \(R\) is at most
\[
  2^{-128}+R\sum_{\text{deleted }p}\frac{\gamma(p)}{p-1},
\]
where \(\gamma(p)\) is the corresponding residue path cap.
A tuple is excluded if this is less than \(2^{-b}\).
The cuts leave 15,706 tuples at rank three, 11,044 at rank
four and 6,538 at rank five. They respectively give bounds
383, 51539607551 and 79164837199871 for the fourth, fifth
and sixth leaves.
[Retained-five gap table](fermat-e19-seven-retained-five-gaps.out)

## Leaf charge 11, 12 and 13 are impossible

Select tuples of fixed total leaf charge \(J\) after rank
four. Every leaf lies below \(3\cdot10^{18}\), so at most
\(13-J\) units of nonleaf charge can occur below this cutoff.
The low frontier join may impose this cap on its components.
In the GMP continuation every pending leaf's charge is
reserved before adding any other supplier.

| Leaf charge | Tuples | Checkpoints | Continuation states | Endpoints before band test |
| ---: | ---: | ---: | ---: | ---: |
| 13 | 2835 | 1508 | 120941 | 0 |
| 12 | 2771 | 7499 | 1831414 | 2 |
| 11 | 2483 | 14635 | 8724061 | 5 |

The bit-120 continuations leave only the endpoints listed.
All close under the local terminal-band test, including
the extra unit that a charged terminal inside a band could
spend. Independently, the global terminal floor
\(485470036192462186165\) can be checked directly and used
in the numerical band test. The only candidate surviving
the order and fixed-core shift tests is the height-58
candidate whose shift requires 139, which would reuse
5 and 7 from the fixed core.
[Charge 13](fermat-e19-seven-charge13.out),
[charge 12](fermat-e19-seven-charge12.out),
[charge 12 band](fermat-e19-seven-charge12-band.out),
[charge 11](fermat-e19-seven-charge11.out),
[charge 11 band](fermat-e19-seven-charge11-band.out)

## Residual tuples

Combining the rank cuts and the leaf-charge bound
\(J\le10\) leaves 2,269 tuples. Their possible first
three leaves are \((17,47,53),(17,47,71),(17,53,71)\),
with respectively 1723, 438 and 108 tuples.
The fourth, fifth, sixth and seventh bounds above apply.
The triplet \((17,53,71)\) closes in a 645-row frontier
with 5611 pending alternatives. Its bit-120 continuation
visits 1,534,776 states with zero endpoints.

The triplet \((17,47,71)\) closes in a 5604-row frontier.
The bit-120 continuation visits 29,691,630 states. All
39 numerical endpoints close in the exact local band
test, in 62 states. The maximum terminal floor is
\(253219628680476244758\), also verified by the global
terminal scan. Its only modular survivor is excluded
by the forced descendant 139.

Only \((17,47,53)\) remains. A separate [M61 annulus
replay](fermat-e19-m61-annulus.md) removes its 62 tuples
with \(p_7=2^{61}-1\) and \(p_6>2^{31}-1\).
These cuts leave 1661 candidate tuples for the [final replay, which closes them all](fermat-e19-seven-leaves.md).
[Third leaf 71 continuation](fermat-e19-seven-triplet-47-71.out),
[band output](fermat-e19-seven-triplet-47-71-band.out),
[second leaf 53 continuation](fermat-e19-seven-triplet-53-71.out)

## Replay

Run from this directory. The rank script's last argument
selects the last rank to replay. To regenerate the charge
closures, use rank four, then filter that output by
total leaf charge. To regenerate the final envelope, use
rank five and keep only tuples of total leaf charge at most ten.

    replay=$(mktemp -d)
    gmp_dir=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$gmp_dir/include" -L"$gmp_dir/lib" check_fermat_e13_six_continue.cpp -lgmpxx -lgmp -o "$replay/continue"
    python3 check_fermat_e19_seven_envelope.py > "$replay/envelope"
    python3 check_fermat_e19_seven_rank_projection.py "$replay/envelope" "$replay/continue" "$replay" 5

For each \(J=11,12,13\), use the corresponding output
`"$replay/charge-$J-tuples.txt"`. Charge 11
and charge 12 normally exit with status 1 from the C++
continuation because the final endpoints are passed to
the Python band test.

    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 "$replay/charge-$J-tuples.txt" core=19 "internal=$((13-J))" > "$replay/frontier"
    stop=$(awk 'NR==4 {print $3}' "$replay/frontier")
    "$replay/continue" "$replay/frontier" 3000000000000000000 120 0 "$stop" 2305843009213693952 13 19 > "$replay/stage1"
    python3 check_fermat_e13_seven_seed_local_band.py "$replay/stage1" 120 3000000000000000000 19
    python3 check_fermat_e19_five_terminal_floor.py 485470036192462186165

For the closed triplet, use

    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 "$replay/residual-tuples.txt" 53 71 core=19 > "$replay/frontier"
    "$replay/continue" "$replay/frontier" 3000000000000000000 120 0 645 2305843009213693952 13 19

For the other closed triplet, use

    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 "$replay/residual-tuples.txt" 47 71 core=19 > "$replay/frontier"
    "$replay/continue" "$replay/frontier" 3000000000000000000 120 0 5604 2305843009213693952 13 19 > "$replay/stage1"
    python3 check_fermat_e13_seven_seed_local_band.py "$replay/stage1" 120 3000000000000000000 19
    python3 check_fermat_e19_five_terminal_floor.py 253219628680476244758
