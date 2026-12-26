# The exceptional squares cannot account for all split primes

Use the marks of [SquarePaths](SquarePaths.md). They have
h≥max(256,3H_i/8), where H_i=log₂(p²). This choice of the
cutoff leaves its linear estimate valid outside the marks.

**Result.** Uniformly in the number of marked roots,

    ∑_{marked p} 1/p < 2^(−165).                                 (1)

Consequently at a=ν₂(n)≥38 **some unmarked prime must split**.
In fact the sum of reciprocals of the unmarked split primes is
greater than the following respective lower bounds minus 2^(−165).

* 3/10¹² for every a.
* 1/100 for odd a.
* 1/13000000 for a≡2 modulo 4.

This exclusion uses the [finite abundance computation](WholeGap.md)
and integer arithmetic. It does not need abc, ERH or Artin
density to bound this explicitly defined set. Those inputs are
used to prove the height estimates outside and inside the set.

## Counting possible bases

The exact square identity gives

    p=L−c,      2Lc=UG 2^h,       c²=U−v≤U,       G≥2.

Here c is odd since U−v is the result of applying even-multiplier
maps y↦m y−1 at 1. Hence c divides UG. Put z=UG/c, so z≥2c.
Thus each such prime has the very restricted form

    p=2^(h−1) z−c,      1≤c≤z/2,       p≥2^(h−2) z.

But h≥(3/4)log₂ p implies p≤2^(4h/3), hence z≤4·2^(h/3).
For each h,z even counting composite candidates there are at
most z/2 possible c. Their reciprocals sum to at most 2^(1−h).
Summing over z and then over h gives

    ∑ 1/p ≤ ∑_{h≥256} 8·2^(−2h/3)
          ≤ 8·2^(−170)/(1−2^(−2/3)) < 2^(−165),

since 2^(−2/3)<3/4. Multiple representations only overcount.
The lower bounds follow by subtracting (1) from WholeGap,
where each split prime contributes at most 1/p.

More generally for any fixed 0<ρ≤1/4 one may require
h≥(1−ρ)log₂ p in the definition of a mark. Indeed the exact
case has H_i≤2h+O(W_i^(1/β)), so failure of this condition
gives the linear estimate with a constant depending on ρ.
Then z≤4·2^(ρh/(1−ρ)), and the number of candidate bases
p≤x is O_ρ(x^(2ρ)). To see this sum the squares of
min(4·2^(ρh/(1−ρ)),4x·2^(−h)) on either side of
h=(1−ρ)log₂ x. Both sums are geometric.

## Limits

The subtraction forces a split prime where the linear estimate
is available. A fixed small prime could supply the entire lower
bound. The proof does not force the number of such primes to
grow and gives no upper bound for a.

## Local checks

The [whole-power search](check_whole.py) was rerun and matched its
[previous transcript](whole.log) exactly. The [Lean calculations](SparseSquares.lean)
include the candidate count, geometric comparison and positive
margin. [Axioms](SparseSquares.log). The [finite arithmetic
replay](check_square_rank.py) checks 10,458 groups and the constants.
[Transcript](square_rank.log). The whole proof has not been formalised.
