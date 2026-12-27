# A five-halves bound for three marked rows

Under the three-row hypotheses in [CycleBalance61](CycleBalance61.md),

    liminf log X_3 / log X_1 ≥ 5/2.

No conjectural inequality is needed. The improvement over 13/6 comes
from tracking the roots separately from the leading coefficient.
The weighted estimate below applies to any fixed number of rows.

## A sharper certificate

Use [CycleResultant61](CycleResultant61.md), with H=log X_1,
log D_1/H→1. On a subsequence of bounded final ratio take
x_i=lim log X_i/H, so 1=x_1≤...≤x_k and log D_j/H→x_{j−1}
for j≥2. Fix positive integer pairs (a_j,b_j), and set

    w_j=(b_j x_j−a_j x_{j−1}) ∏_{2≤l<j} b_l ∏_{l>j} a_l.

Then a necessary condition is

    1 ≤ Σ max(0,−w_j) + max(0,w_k,w_k+w_{k−1},...,Σ w_j).   (1)

Write d_j=deg P_j. The absolute leading coefficient is exactly

    |lc P_{j−1}|^a_j (V_j C_{j−1}^a_j)^d_{j−1}

by the product formula for the resultant over the roots of P_{j−1}.
Its final log divided by H therefore tends to Σ max(0,−w_j).
Let R_j be the maximum of one and all absolute root values.
Each new root y comes from an old root z by

    y^b_j = (U_j/V_j) ((A_{j−1} z+B_{j−1})/C_{j−1})^a_j.

Hence for r_j=limsup d_j log R_j/H we have r_1=0 and

    r_j ≤ max(0, a_j r_{j−1} + d_{j−1}(b_j x_j−a_j x_{j−1})).

Iterating gives the maximum of the suffix sums as an upper bound.
The closing absolute homogenised value is at most
|lc P_k| ((A_k+B_k) R_k)^d_k. It is an odd multiple of D_1.
This proves (1).

## Three rows

Write x=x_2, s=x_3, (a,b)=(a_2,b_2), (c,d)=(a_3,b_3).
For L=ac, M=bcx, N=bds the two weights are M−L and N−M.
The right side of (1) is

    max(|L−N|, M−min(L,N), L+N−2M).

This follows by splitting at M=min(L,N) and M=max(L,N).
Thus when |ac−bds|<1 the open interval

    ( (ac+bds−1)/(2bc), (min(ac,bds)+1)/(bc) )             (2)

is forbidden for x.

The all-ones choice gives s≥2. Suppose 2≤s<5/2.
The choices (1,1,2,1) and (2,1,1,1) restrict x to

    3/2 ≤ x ≤ (s+1)/2,

since 1≤x≤s. The following intervals cover what is left.

* At s=2, (3,2,4,3) excludes the remaining point x=3/2.
* For 2<s<5/2, (3,2,3,2) has lower endpoint (8+4s)/12<3/2
  and upper endpoint (min(9,4s)+1)/6. This upper endpoint is
  greater than (s+1)/2 for 2<s<7/3.
* For 7/3<s<5/2, (5,3,3,2) has lower endpoint
  (14+6s)/18<5/3 and upper endpoint (6s+1)/9>(s+1)/2.
  The preceding interval reaches 5/3.
* At s=7/3 the only leftover x is 5/3, excluded by (5,3,7,5)
  with both weights zero.

This rules out every limiting ratio below 5/2. The argument
applies after compression under the small-coefficient conditions
of the original certificate. It gives no global bound on the number
of merges or on large side outputs.

## Exact finite improvement

Adding (8,5,14,9), (3,2,5,3), (8,5,11,7) to the six nontrivial
choices above gives the stronger lower bound **416/165**.
The [exact calculation](check_weighted62.py) works in the compact
region 1≤x≤s, 2≤s≤3. Each certificate requires at least one of
the five affine forms

    L−N−1, N−L−1, M−L−1, M−N−1, L+N−2M−1

to be nonnegative. By distributivity the feasible set is a finite
union of closed bounded polygons, possibly segments or points.
Its least s therefore occurs at an intersection of two nonparallel
boundary lines, including the region boundaries. The script tests
all such intersections against all nine requirements using exact
arithmetic. The minimum occurs at x=89/55, s=416/165.
This pair only passes the nine tests. It cannot itself be a limit
since both shares are rational. Thus even equality is excluded.
See [output](weighted62.log). The same script checks the estimate
in [Pair62](Pair62.md) on a rational grid as a separate sanity check.
