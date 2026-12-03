# Mandatory nonleaf ranks for the 70 high-slice tuples

The [70-tuple checkpoint](q3-e19-t2-prime-nine-primary-high.out) has
seven groups. A continuation with a bound on the number of ordinary
nonleaves gives the following exclusions and mandatory rank cutoffs.
Here \(q_i\) is the \(i\)-th ordinary nonleaf in increasing label order.

| Original groups | Excluded nonleaf count | Gain deficit window | Mandatory rank |
| --- | ---: | ---: | --- |
| All seven | At most 8 | \(2^{-48}\) | \(q_9<2^{53}\) |
| 4687, 5129, 5136, 5230 | At most 8 | \(2^{-40}\) | \(q_9<2^{45}\) |
| All seven | At most 11 | \(2^{-55}\) | \(q_{12}<2^{60}\) |
| All seven | At most 13 | \(2^{-64}\) | \(q_{14}<2^{69}\) |

These are gain exclusions for the indicated small nonleaf counts.
They impose necessary conditions on a putative witness throughout
the bit-128 gain window. A ninth leaf at least \(2^{60}\) cannot
supply any of the first twelve ordinary nonleaves. All twelve
survive when that leaf and its upward path are removed.
A ninth leaf at least \(2^{69}\) leaves the first fourteen ordinary
nonleaves in the retained forest.

## Counting the remaining factors

At current gain \(g\), let \(m\) be the number of allowed future
ordinary nonleaves plus one if the ninth leaf is still pending.
Every future gain factor has label at least the next label \(p\),
because the continuation takes these factors in increasing order.
For a final gain \(G\) in \([L,R)\),
\[
 L-g\le G\log(G/g)\le Rm/p.
\]
Thus the count bound gives \(p\le Rm/(L-g)\). The replay uses the
smaller of this bound and the ordinary path bound. Inserting the
ninth leaf does not consume any of the ordinary nonleaf count.

For the rank implication, retain all nine leaves and the first
\(k\) ordinary nonleaves. This set is downward closed since a parent
is larger than each child. The minimal omitted vertices have
disjoint original leaf supports, so the omitted vertices are
covered by at most nine upward paths. If \(q_{k+1}\ge Y\), the loss
from the final gain is at most \(18R/(Y-1)\). For each row in the
table, the checker verifies
\[
 2^{-128} + \frac{18R}{Y-1} < 2^{-b},
\]
where \(2^{-b}\) is the certified window and \(Y=2^{b+5}\).
The truncated forest would contradict the replay for \(k\)
nonleaves.

## Early ordinary nonleaf charge

The six groups other than 4620 have no forest whose ordinary
nonleaves spend at most one unit of charge and whose gain lies in
\([R-2^{-55},R)\). Every listed leaf tuple spends at least seven
charge units. If a witness spent at most one further unit below
\(2^{59}\), delete the upward paths of all charged nonleaves at
or above \(2^{59}\). At most five paths are deleted because at most
five charge units remain after the leaves. The retained forest
would still have gain above \(R-2^{-55}\), by the exact inequality
\[
 2^{-128}+\frac{10R}{2^{59}-1}<2^{-55},
\]
and at most one unit of ordinary nonleaf charge. Thus a witness in
these six groups must spend at least two such units below \(2^{59}\).

The charged-path cap \(1+3/(2(p-1))\) improves several of these
cutoffs. For a later cutoff, the charge already forced below an
earlier cutoff reduces the number of paths that still need deletion.
The following table gives the strongest verified charge constraints.
The log records the associated bounded-charge replays.

| Original group | Units spent before the listed label | Label bound |
| --- | ---: | ---: |
| 4620 | At least 2 | \(2^{78}\) |
| 4624 | At least 2 | \(2^{58}\) |
| 4629 | All 4 | \(2^{61}-1\) |
| 4687 | At least 3 | \(2^{61}-1\) |
| 5129 | At least 3 | \(2^{63}\) |
| 5136 | At least 3 | \(2^{59}\) |
| 5230 | At least 3 | \(2^{73}\) |

For example, the eight fixed leaves in groups 4629 and 4687 spend
eight units and each remaining ninth leaf is neutral. In 4629 the
bit-55 replay forces at least three units below \(2^{58}\). If any
charge remained to spend at or above \(2^{61}-1\), deleting its
single upward path would still leave gain inside the excluded
bit-60 window for at most three units:
\[
 2^{-128} + \frac{(3/2)R}{2^{61}-2}<2^{-60}.
\]
The entire ninth-leaf path in 4629 is therefore neutral. The
checker tests its three possible leaves and excludes every odd
power-of-two first multiplier below 8192. Any first unary parent
requires an odd power of two, since both its child and the
neutral parent are \(1\bmod3\). A first mixed parent still has
an ordinary sibling and is at least \(94p_9-1\).

These three ninth leaves are \(7\bmod 8\), whereas every seed root
is \(1\bmod16\). Their paths therefore continue past the leaf.
If \(A\) is the smallest active label at a cut of the retained
eight-leaf forest, every final retained root is at least \(A\).
A mixed first parent of the deleted ninth leaf attaches such a root.
The first omitted parent is consequently at least
\[
 P=\min(8192p_9-1,\,2Ap_9-1).
\]
Writing \(w=(p_9+1)/p_9\), the retained gain is restricted to
\[
 \left[\frac{R-2^{-128}}{w(1+2/(P-1))},\,\frac{R}{w}\right).
\]
The retained-prefix rank and charge conditions apply alongside this
interval. This is a necessary interval for the remaining tuples.

For 4687 the same argument with two remaining units and the
bit-59 replay forces at least three units below \(2^{61}-1\).
In particular, the first multipliers 18 and 72 are excluded
for \(p_9=2^{61}-1\), since they each spend two units. In both
groups, \(648(2^{89}-1)-1\) is excluded as the first parent of
the ninth leaf \(2^{89}-1\), since it spends four units.

## Reproduction

Generate `127.in` with the primary input command in the high-slice
note, then use the following files from this directory.

```sh
python3 check_q3_e19_t2_nine_rank_cut.py 127.in > rank.in
cp check_q3_e19_t2_seven_continue.cpp count.cpp
patch count.cpp < q3-e19-t2-nine-rank-cut.patch
c++ -O3 -std=c++17 -DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT \
  -DMAX_NONLEAVES=8 -DCOUNT_BITS=48 count.cpp -lgmpxx -lgmp -o count-check
./count-check 0 7 150000 < rank.in
```

For the bit-40 replay use `-DCOUNT_BITS=40` and group range `3 7`.
For the eleven-nonleaf replay use `-DMAX_NONLEAVES=11
-DCOUNT_BITS=55` and run `./count-check 0 7 1100000 < rank.in`.
For thirteen nonleaves use `-DMAX_NONLEAVES=13 -DCOUNT_BITS=64`
with the same range and cap.

The early-charge replay uses a separate patch and the same input.

```sh
cp check_q3_e19_t2_seven_continue.cpp charge.cpp
patch charge.cpp < q3-e19-t2-nine-charge-cut.patch
c++ -O3 -std=c++17 -DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT \
  -DMAX_NONLEAF_CHARGE=1 -DCHARGE_BITS=55 charge.cpp -lgmpxx -lgmp -o charge-check
./charge-check 1 7 450000 < rank.in
```

For the further bounds, build with `MAX_NONLEAF_CHARGE` and
`CHARGE_BITS` equal to the charge and width in the terminal log,
then replay the indicated group ranges at cap 850,000.
The [terminal output](q3-e19-t2-nine-rank-cut.out) has the exact
group counts. The rank input digest is
`7be5545d6e1b205454d7e653ca4580a50baa98c95b2431e42af54625bce711dd`.
