# Finite leaf cutoffs in three pure Fermat branches

Let a=2^t, and take a putative unitary perfect balance with repeated
part 3^e. Write J for the charge of the Fermat packet and R for its
dyadic gain lane. Its full gain is G=R/(1+2^(-2^t)).
The inherited fixed cores give the following bounds.

| e | t at least | J | R | Minimum leaves | Bound on the indicated leaf |
|--:|--:|--:|:--|--:|:--|
| 11 | 94 | 8 | 6561/4096 | 6 | sixth ≤ 2^59 |
| 13 | 50 | 9 | 19683/16384 | 4 | fourth ≤ 2^42 |
| 19 | 50 | 14 | 4782969/4194304 | 8 | eighth ≤ 2^133 |

For e=11 the earlier cutoffs also give the third leaf below 154,
the fourth below 1223, and the fifth at most 2^44. These bounds
count ordinary leaves in the supplier forest and apply irrespective
of how many prime seed roots there are. The eight-leaf result for
\(3^{19}\) uses the [later seven-leaf gap](fermat-e19-seven-leaves.md). [Fixed cores and lanes](q3-charge-bounds.md), [terminal-charge and mandatory-prime cuts](../scouting/fermat-e11-reserved-cuts.md).

## Numerical gap hypotheses and the charge reserve

For 3^11, ordinary 5 and 11 are mandatory leaves, 19 is the unique
supplier of 5, and the unique charged terminal spends one charge.
It is greater than 2^95 and is not a leaf. The ordinary charge
below the search cutoff is at most seven. At most five charged
leaves other than 5 and 11 occur.

For 3^13 and 3^19 the seed 2^(2^t)+1 is 2 modulo 3, so at least
one ordinary terminal is charged. Its order for base 2 implies
that it exceeds 2^(t+1). For t≥50, every terminal is above the
search cutoff 10^14. Thus the original packet spends at most
J−1 charge below the cutoff.

These cutoff bounds persist when deleting upward paths. Every
retained vertex keeps its original shift factorization and
charge. An original charged terminal contributes nothing
below the cutoff whether its path is removed or retained.
Newly exposed open primes are counted by their original
shifts.

The replays exclude the interval [R−2^(-K),R) for finite,
downward-closed forests subject to the appropriate fixed core,
cutoff charge, forced vertices, and an upper bound on the number
of leaves. They allow arbitrary ordinary charge above the
cutoff. The verified numerical gaps are as follows.

| e | Maximum leaves | K | Search cutoff |
|--:|--:|--:|--:|
| 11 | 4 | 39 | 10^14 |
| 11 | 5 | 54 | 10^17 |
| 13 | 3 | 36 | 10^14 |
| 19 | 4 | 41 | 10^14 |

## Finite leaf lists

An upward path starting at p has gain at most C(p)=(p+1)/(p−1).
If the smallest possible ordinary sibling is m, a mixed
parent of p is at least 2mp−1. For a unary parent below
that threshold, its multiplier must be 2^b3^j<2m.
Starting with f_0(p)=C(p), use f_{k+1}(p) equal to (p+1)/p
times the maximum of C(2mp−1) and f_k(2^b3^j p−1) over
the finite prime unary options outside the fixed core.
This bounds the whole path, including the case of no parent.
Multiplying path caps over leaves is valid even when paths
meet.

Take m=11 for 3^13 and m=17 for 3^19, from the excluded
cores. For 3^11 use m=11 after the mandatory edge 5 to 19,
since no subsequent mixed parent can use 5 again and 7
is outside the packet. In the 3^13 case the top two distinct
depth-three leaf caps have product below the gap. If exactly
three leaves occur, multiplication by the cap for a largest
leaf at least 130 still gives a value below the gap. For
3^19 the same comparisons with the top three caps give a
largest leaf below 428 when there are exactly four. To get
these distinct top caps, enumerate all leaves below 200
of the form 2^b3^j−1 outside the core and add copies of
C(200) as upper bounds for distinct larger leaves. This
gives the six triples and four quadruples replayed by
check_fermat_other_small_leaves.py.

For 3^11 the proof through four leaves gives the unique
four-leaf candidate {5,11,23,31} and excludes the bit-39
gap. The same path comparisons force the third leaf below
154 and the fourth below 1223 for any support in the smaller
bit-54 interval. Such a support with exactly five leaves
must also have its fifth leaf at most 2^44. Otherwise deleting
the fifth leaf's upward path loses less than 26/2^44 in
gain, and the retained support belongs to the excluded
four-leaf bit-39 gap, since

    2^(-54) + 26/2^44 < 2^(-39).

Thus the five-leaf enumeration applies to arbitrary
supports in the bit-54 interval, including those obtained
by another deletion. The individual leaf bound and the
depth-three caps leave 51 candidate triples for the
additional leaves. Every such triple contains 23 or 31.
[Details of the first four leaf cutoffs](fermat-e11-four-leaves.md).

## Exact frontier replay

At each stage the open primes are those whose supplier is
still absent from the processed prefix. The next vertex is
either the next mandatory leaf or a prime 2^b3^jD−1 where
D is a product of a nonempty subset of the open primes.
The replay keeps all such choices in increasing order and
accounts for charge at every step. A parent which supplies
a held open prime and an as-yet-unseen sibling can exceed
the current immediate options. The first-parent lower
bound therefore includes twice the held prime times the
next possible odd integer, minus 1, in addition to the
explicit options and the upper search cutoff plus one.
No primality assertion is required for retained large
probable primes, since tests at that size use compositeness
witnesses only for rejection.

For the theoretical next-prime cutoff, let A be current
gain and Q the product of path caps for pending mandatory
leaves. If k slots are open and the next prime is p, then
the full gain G' is at most AQ C(p)^k. If AQ is below the
numerical lower target L≤G', then

    L−AQ ≤ G'−AQ ≤ G' log(G'/(AQ)) ≤ 4k/(p−1).

The last coefficient uses G'<R<2 and log C(p)≤2/(p−1).
Hence p≤1+4k/(L−AQ). If AQ≥L the replay does not apply
this cutoff. If all further primes exceed the search
cutoff, the last path bound is applied to each still
open slot. All inequalities are exact rational
comparisons.

From this directory, the replay commands are

    python3 check_fermat_four_leaves.py 100000000000000 39
    python3 check_fermat_five_leaves.py 100000000000000000 54
    python3 check_fermat_other_small_leaves.py 13 100000000000000 36
    python3 check_fermat_other_small_leaves.py 19 100000000000000 41

The 3^11 replays take 3851 and 300865 states. The 3^13
and 3^19 replays take 4105 and 27386 states, respectively.
All four commands leave zero unresolved tails.

## Bounding the next leaf by deletion

If the first omitted leaf exceeds X, delete the union of
upward paths from all leaves except the specified number
of smallest leaves. The remaining support is downward
closed and has no new leaves. The 3^11 deletions keep
5, 11, and 19.

If at most h charged leaves are removed, the removed
log-gain is at most (2h+8/3)/(X−1). The charged paths
each give log gain at most 2/(X−1). For neutral leaves,
the distinct odd Mersenne exponents give a geometric
sum at most 8/[3(X−1)]. The loss in gain is thus at most
(4h+16/3)/(X−1), since G<2.

For 3^11, use h=5. If the sixth leaf exceeds 2^59,
the gain loss is less than (26/32)2^(-54), and the
original deficit is less than 2^(-128). The remaining
five-leaf support would be in the excluded bit-54 gap.
For 3^13 and 3^19 use h≤J, so 4h+16/3<64. Removing
all leaves after the first three or four, respectively,
at a starting prime above 2^(K+6), puts the retained
support in the corresponding bit-K gap, since the
exact Fermat correction is less than 2^(-128).
This proves all the next-leaf bounds in the table.
