# Two exact-nine replay classes for the non-Fermat \(3^{19}\) packet

This replay concerns \(a=4\ell\) at the repeated part
\(3^{19}\). It uses the 155,608-tuple exact-nine envelope
and the exact window \([R-2^{-126},R)\), with
\(R=9034497/8388608\). No restriction on the number of
prime factors of the binary seed is used. [Envelope proof](q3-e19-t2-prime-odd-part.md)

| First four leaves | First-eight groups | Tuples | Status |
| --- | ---: | ---: | --- |
| \(47,53,71,107\) | 4,481 | 15,127 | Excluded |
| \(47,53,107,127\) | 1,620 | 6,629 | Excluded |

Together the two classes close in 50,414,362
successful nodes. The final audit has no unvisited
groups, outstanding caps, or gain-window hits.

## First class

The low-cap pass covers \([0,900)\) and \([900,4481)\),
with 150,000 nodes per group. It leaves groups 177, 178,
193, 428, 597, 1369 and 1980. Each closes in a replay
with a cap of 5,000,000 nodes. All 4,481 groups and
15,127 tuples close in 8,174,830 successful nodes.

## Second class

The low-cap pass covers \([0,400)\) and \([400,1620)\)
with 150,000 nodes per group. Groups 13, 30, 32, 61,
64, 73, 78, 104, 393 and 1359 close at a cap of
5,000,000 nodes. Groups 28 and 58 require a split by
ninth leaf.

For a ninth leaf \(p\) with path gain cap \(C(p)\),
deleting its upward path leaves eight leaves with
gain in \([(R-2^{-126})/C(p),\,R/(1+1/p))\).
An exact retained-eight replay can exclude this
necessary interval, with the charge of \(p\) reserved.
A retained-eight gap of \(2^{-80}\) also excludes all
\(p\ge2^{82}\), since the lost gain is at most
\(2R/(p-1)\), and \(2^{-126}+2R/(2^{82}-1)<2^{-80}\).

For group 28 the bit-80 replay excludes indices
\([16,22)\). The annulus replay excludes indices
\([10,16)\). Direct fixed-leaf replays close indices
\([0,5)\), and one shared continuation closes indices
\([5,10)\). The group closes in 9,533,028 successful
nodes across those four steps.

For group 58 the bit-80 replay excludes indices
\([19,26)\). The annulus excludes indices
\(9,10,12,13,15,16,17,18\). The remaining indices
\(0,1,2,3,4,5,6,7,8,11,14\) hit the shared replay's
cap and close in separate fixed continuations. The
replay ranges are \([0,2)\), \([2,3)\), \([3,9)\),
\([11,12)\), and \([14,15)\). The longest is index 2,
the leaf 524287, which closes in 11,544,301 nodes
at a cap of 15,000,000. The other fixed ranges close
at a cap of 12,000,000. All 26 options in group 58
close in 21,572,099 successful nodes. The full second
class closes in 42,239,532 successful nodes.

## Reproduction

Run from this directory. The continuation executable
uses `-DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT`.
The ordinary input commands are

```sh
python3 check_q3_e19_t2_prime_leaves.py --nine-input 47,53,71,107 > groups-a
python3 check_q3_e19_t2_prime_leaves.py --nine-input 47,53,107,127 > groups-b
```

Pass `START STOP CAP` to the GMP continuation for a
range of sorted first-eight groups. For group `g`, the
additional arguments `prefix-gap 80 0` run the
retained-eight gap check. The additional arguments
`FIRST STOP annulus` run the necessary annulus for the
corresponding ninth-leaf indices. Omitting `annulus`
runs exact fixed-leaf continuations for those indices.

For a narrowed shared replay, extract the validated
input row by its zero-based group index and retain
only its specified ninth-leaf options. The first
field is 8, the next eight are fixed leaf labels, and
the tenth is the number of options. Each option has
three fields recording the last leaf, its charge and
its rational path cap. Recompute the option count and
run group range `[0,1)` on the resulting row.

[Exact output ledger](q3-e19-t2-prime-nine-side-replay.out)
