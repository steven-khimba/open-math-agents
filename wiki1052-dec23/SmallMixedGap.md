# The two small missing-leaf gaps

Keep the unlifted mixed-index hypotheses of
[ClosedThree](ClosedThree.md), suppose `2^p-1` is absent, and put
`h=q-p`.  Then `p` is 2 modulo 3 and `M=2^(p+2)-1` is prime.  This note
records additional restrictions for the remaining gaps `h=2,6`.

## The gap two prefix

The retained leading sum satisfies

    5/4-10/2^p <= alpha < 5/4.

The charged leaf cannot have exponent `p`.  Its whole path then contributes
at most `1/2`, the path from `M` contributes at most `1/2`, and all new
Mersenne paths beginning at offset six contribute at most `1/24`.  This is
less than the lower bound.  Hence the charged leaf is

    C = 3*2^(p-1)-1.

The first cost above `C` is even.  A cost of at least six gives at most

    2/3 + 1/96 + 1/96 + 1/2 + 1/24 < 5/4-10/2^p

for `p>=59`.  Thus the first cost is two or four.  Cost four is impossible
when `p` is 11 modulo 12, since its parent `3*2^(p+3)-17` is divisible by 5.
The two possible prefixes are therefore

    C -> 3*2^(p+1)-5,                         u=2,
    C -> 3*2^(p+3)-17,  p == 5 (mod 12),     u=4.

The checker treats both prefixes.  In the first case its deficit at offset
three is 4 in units `1/(3*2^3)`.  In the second it is 7.  A nonpositive
integral deficit is impossible because the upper bound on `alpha` is strict.

## More unavailable bases

The two groups outside the mixed group each pay six copies of 3.  Each meets
both `{17,47}` and `{17,53}`.  Since their bases are disjoint, 17, 47 and 53
are all unavailable to the mixed group.  The closed tree also makes 131
unavailable.  Their orders for 2 enlarge the offset period from 27720 to

    K = 8288280.

[The checker](check_small_mixed_gap.py) carries the exact row residues modulo
all these bases, the original unavailable bases, 19, and 8.  It follows paths
through offset 40.  The tail capacity assigned to future leaves is 8 units at
an even offset and 4 at an odd offset.  This counts both each leaf and its
maximal unary tail, then sums over every later even starting offset.

For `h=2`, 756 of the 374220 initially admissible classes modulo `K` survive.
For `h=6`, 1183 of 153600 survive.  Their projections modulo 27720 are the
following eleven classes in each case.

    h=2:  2027,2867,3587,8627,12107,12827,15467,17867,18707,20507,24707
    h=6:  1217,2657,5177,8417,10937,16337,18497,18857,21017,22817,26417

The error in deficit units through offset 40 is below one once `p>=59`.
The eight known Mersenne candidates `p=m-2` below the published GIMPS
milestone are all rejected in both gaps.  Using the same list and milestone
as `check_mixed_parents.py`, either small gap therefore has

    p >= 84535391.

This does not close either gap.  It gives a checked prefix for `h=2`, adds
three previously unused unavailable bases, and leaves explicit finite
residue targets for the next local obstruction.

Both offset searches include the entire possible unary tail of each future
leaf. The earlier 20-offset calculation was rerun with the 8 and 4 bounds,
with unchanged exclusions.
