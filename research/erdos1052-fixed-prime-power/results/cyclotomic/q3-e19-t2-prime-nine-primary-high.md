# Exact-nine primary replay, groups 2800 through 22257

This audit covers 89,673 candidate nine-leaf tuples in 19,458 zero-based groups of the
\((47,53,71,127)\) class for the non-Fermat \(3^{19}\) packet. The input is the
`--nine-input 47,53,71,127` output of
[`check_q3_e19_t2_prime_leaves.py`](check_q3_e19_t2_prime_leaves.py).
The [terminal ledger](q3-e19-t2-prime-nine-primary-high.out) gives the input digest
and lists the remaining ninth-leaf indices for each open group.

The audit excludes 89,603 tuples and leaves 70 in 7 groups. Every group
in the scope was visited. The ledger reports the union of the whole-group,
deletion, annulus, and narrowed-group certificates.

## Deleting one or two leaf paths

The exact packet gain is \(G=R/(1+16^{-\ell})\), where \(R=9034497/8388608\) and
\(\ell\ge37\), so \(R-G<2^{-126}\). The checks below apply throughout
\([R-2^{-126},R)\) to the tuples in this input. Let \(C(p)\) be the rational
path cap attached to an omitted leaf
\(p\). For the eighth leaf the replay uses `path_cap(p, 6)`. For the ninth it
uses the cap already attached to the candidate in the input. Deleting the upward
path of an omitted leaf leaves every other original leaf in place. The deleted
gain is at most \(C(p)\). For two omitted leaves, the deleted gain is at most
\(C(p_8)C(p_9)\). Any shared suffix is deleted once, and its factors exceed one.
The retained forest obeys the same parent rules with the budget reduced by at
least the sum of the charges of the omitted leaves.

Writing \(C\) for the corresponding bound on the deleted gain, the retained gain
lies below \(R\) and has shortfall bounded by
\[
 2^{-126}+R(1-1/C).
\]
If that bound is less than \(2^{-b}\), a complete retained-forest exclusion on
\([R-2^{-b},R)\) suffices. A replay with a smaller \(b\) and a smaller reserved
charge also covers the given pair. The ledger records eight retained-eight
whole-group certificates and 33 retained-seven certificates. A certificate can
overlap a completed whole-group replay, so the tuple totals count the union.
The suffix entries apply the same one-leaf inequality only to the listed
ninth-leaf choices, which permits a larger reserve or narrower deficit bound.

The rows marked `whole group` record the first successful source log for each
whole-group exclusion. The base group shards used a 160,000-node cap. The
`heavy-127` and `late-heavy-127` rows used individual higher-cap replays.

## Traversing the ninth-leaf annuli together

For ninth leaf \(p\), a retained-eight forest must have gain in
\[
 \left[(R-2^{-126})/C(p),\,R\,p/(p+1)\right).
\]
The lower endpoint follows from the path cap. The upper endpoint uses the
gain factor \(1+1/p\) of the deleted leaf itself. The retained forest has
charge at most \(12-v_3(p+1)\), and \(p\) cannot be selected as a retained
vertex.

The shared-prefix checker tracks the eligible annuli at each state. It drops
an option when the current parent label equals its omitted leaf, the budget
falls below its reserved charge, or the gain reaches its upper endpoint.
An option with a state inside its interval remains unsettled by this check.
For the remaining options the traversal uses the smallest gain lower endpoint,
largest gain upper endpoint, widest next-label range, and largest allowed
retained charge. Every possible continuation for an individual annulus is
within those bounds. A completed traversal excludes each annulus it never
reaches. The listed per-option exclusions come from completed traversals.

The narrowed-group replays retain the listed original ninth-leaf choices
and apply the standard exact nine-leaf checker directly. The fixed-option
replays use one ninth-leaf choice each. They close the ten survivors in
group 4619 after the group-level search reached its node cap. The same replay
closes group 5100, with 3,136,088 nodes for its last ninth-leaf choice.

## Disjoint ordinary-parent cuts

The three remaining ninth-leaf options in this group are indices 0, 2, and
3. Before any of them can enter, the first ordinary parent is at most 1864.
All candidates except 211 are covered by three first-label bands. With 211
selected, the next parent is at most 3624. Five second-label bands cover
every candidate except 421. With both selected, the next parent is at most
6912, and five third-label bands close all continuations. All three next-label
bounds are below every possible ninth-leaf label in the narrowed row.

The auditor independently enumerates the ordinary-parent labels within each
bound, using the active primes after the listed prefix. It verifies that the
bands and the continued prefixes account for every candidate. The ledger
records all 13 completed slices with their observed node counts.
The same schedule closes groups 4639, 5886, and 5895. Groups 5151, 5160,
5245, and 5254 need one extra forced label, \(751\), followed by disjoint bands for the fourth ordinary parent.
Each closes in 19 slices. The final fixed leaf in group 4314 is 524287.
Its first ordinary parent must be 211 and its second must be 283 or 421.
The fixed-leaf bands for these two prefixes close the group. Their largest
terminal counts are 1,975,117 and 2,781,132 nodes, respectively.

## Reproduction

Use Python 3.10 or later. Generate the same input and build the checkers,
then run the ledger auditor. Without either executable option the auditor
validates the partition and verifies the rational omission bounds.

```sh
python3 check_q3_e19_t2_prime_leaves.py --nine-input 47,53,71,127 > 127.in
c++ -O3 -std=c++17 -DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT \
  check_q3_e19_t2_seven_continue.cpp -lgmpxx -lgmp -o nine-continue
c++ -O3 -std=c++17 -DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT \
  check_q3_e19_t2_nine_combined_annulus.cpp -lgmpxx -lgmp -o combined-annulus
c++ -O3 -std=c++17 -DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT \
  check_q3_e19_t2_nine_optional_cut.cpp -lgmpxx -lgmp -o optional-cut
python3 check_q3_e19_t2_nine_primary_high.py 127.in \
  q3-e19-t2-prime-nine-primary-high.out --checker ./nine-continue \
  --annuli ./combined-annulus --optional-cut ./optional-cut
```

On macOS with Homebrew GMP the compile command may require
`-I/opt/homebrew/include -L/opt/homebrew/lib`. An individual whole-group
ledger entry can be replayed as `./nine-continue I I+1 N < 127.in`, where
`I` and `N` are its group index and observed node count. A successful
retained-eight row uses the same command with `prefix-gap B J` appended.
The auditor constructs the seven-leaf input rows directly from the ledger.
