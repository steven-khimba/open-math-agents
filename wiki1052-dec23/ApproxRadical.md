# A nearly linear cost for matching under a radical bound

Let n be unitary perfect, a=ν₂(n) tending to infinity and B=log₂ a.
Use binary logs and the payment notation of [InfiniteFlows](InfiniteFlows.md).
Fix C>0 and suppose log rad(n)≤Ca. For every fixed h, take any matching
of odd-to-odd payments and cover up to h additional payments, including
binary ones if desired. Then the total log weight E of the uncovered
odd-recipient payments satisfies

    E ≫_{C,h} a / (√B · 2^√(2B)).                                    (1)

More generally, on any sequence with E little-oh of the scale in (1),
there is a subsequence and a fixed η>0 on which the number of primes
occurring **to exponent one** with log p≥ηa tends to infinity.
This does not require the radical cap. The cap excludes precisely
such growth since the number of those primes is then at most C/η.

This uses the digit and valuation arguments of InfiniteFlows and
elementary arithmetic, without logarithmic forms, abc or Vojta. The [abc version](InfiniteFlows.md#radical-consequence-with-an-extra-input)
gives the stronger linear bound. Neither bound excludes a linear
uncovered weight.

In fact the same bound holds for the left side in InfiniteFlows (2),
with the constant depending on the fixed number of lists. Its reduction
from matchings to lists counts uncovered payments at most twice in
the error factors and at most once in the outgoing cut. Thus it suffices
to prove the list assertion.

## High rows on an approximate chain

Suppose for every fixed η>0 there are only boundedly many primes
of exponent one with log p≥ηa. Write F for the left side of
InfiniteFlows (2), and suppose F is little-oh of the scale in (1).
In particular it is o(a), so use the suffix cut and
identity (3) there. Write one selected list from top to head as

    X_i = p_i^e_i,       X_i+1 = 2^t_i (α_i/β_i) X_{i+1}
                              = 2^t_i α_i p_{i+1}^g_i,

with g_i≥0, α_i,β_i positive odd integers and t_i=ν₂(X_i+1).
The heights log X_i are O(a). For a fixed η>0 consider any contiguous
block of rows with log X_i≥ηa. Discard its last row from the steps
below if it has no successor. This loses at most one marker.

There are only O_η(1) rows with e_i=1 by hypothesis. Cut them
out, keeping their own costs as exceptions. It remains to examine
one contiguous block of steps with e_i≥2. Give each index weight

    w_i = 1 + log(α_i β_i) + 1_{e_i odd} log a.

We claim that the sum W of the weights satisfies

    W ≪_η 1 + F + a^(3/4) log a = o(a/(√B · 2^√(2B))).              (2)

First, there are O_η(1+F) squares. Cut the block at every link with
α_i β_i>1, at most F cuts. Also split by intervals of cumulative
cost of width ηa/4, using only O_η(1) extra cuts. If three squares
occur in one resulting piece, two have the same cumulative cost
parity and are joined by pure links of total cost 2t≤ηa/4. Thus

    x² = (2^t y)² − V,        0<V<2^(2t).

The gap below (2^t y)² is at least 2^t y≥2^(ηa/2), impossible.

For an odd exponent e_i≥3 write p_i+1=2^t_i b_i with b_i odd.
Then b_i divides α_i. Indeed if p_{i+1} divides p_i+1, lifting gives

    2^t_i p_{i+1}^g_i ≤ (p_i+1) e_i.

This forces log α_i≥(2/3) log X_i−O(log a), contradicting F=o(a).
Otherwise the assertion follows from p_i+1 dividing X_i+1.
At most O(√a) such indices have t_i≥√a by the binary budget,
and at most 4F/log a have b_i≥a^(1/4). Among the rest there are
O(a^(3/4)) pairs (t_i,b_i) and no two can coincide by distinctness
of the prime bases. This proves (2).

The goal is to show that all binary costs in the block except
possibly one sum to o(a).

## A transfer at two binary costs

For i<j in this block put U=∑_{i<l<j} t_l and W_ij=∑_{i≤l<j} w_l.
For an absolute constant K, uniformly for large a,

    t_i ≤ U + K W_ij     or     t_j ≤ K W_ij.                        (3)

For t_i=1 this is immediate. Otherwise e_i is odd and at least three.
Put b=b_i, which divides α_i by the preceding argument.
By binomial expansion,

    (X_i+1)/2^t_i ≡ e_i b modulo 2^t_i.

Iterating the step equations and putting A_l=∏_{i≤k<l} α_k/β_k gives

    e_i b + V ≡ 2^U A_j X_j modulo 2^t_i,
    V = ∑_{i<l<j} 2^(∑_{i<k<l} t_k) A_l.

Let D=∏_{i≤k<j} β_k. Then all D A_l are positive odd integers
of size ≤2^W_ij. If t_i>U, the congruence implies that

    R = D (e_i b + V)/2^U

is a positive integer of log size O(W_ij), since e_i=O(a),
b≤α_i and the unweighted sum in V is below 2^U. As X_j≡−1
modulo 2^t_j, the strictly positive integer R+D A_j is divisible
by 2^min(t_i−U,t_j). Its log size is O(W_ij), proving (3).
The division **before** estimating the positive integer removes U
from the second alternative.

## Variable thresholds

Let d be maximal with d(d+1)/2≤B. Put σ=(B−d(d+1)/2)/d,
so 0≤σ<2 for large a. Use thresholds

    T_l = 2^(l(l+1)/2 + σl)       (0≤l≤d),

from 1 to a. At level l take T_l≤t_i<T_{l+1}, including also
t_i≥a at the last level since all costs are ≤a+1. Put S_l equal
to the sum of costs below T_l, so S_0=0.

For each i at level l choose the next index j with t_j≥T_l.
At most one i has no such j. For all others the half-open intervals
[i,j) are disjoint at this level. In (3) the intervening costs are
all below T_l. Under the second alternative,

    t_i ≤ 2 (T_{l+1}/T_l) t_j ≤ 2^(l+4) K W_ij.

Therefore for l<d−1,

    S_{l+1} ≤ 2 S_l + 2^(l+4) K W + T_{l+1}.

At the last level the same inequality bounds the sum of all costs
except the possible last unmatched one, without the T_d term.
Iterating bounds that sum by

    O(d 2^d W) + ∑_{r=1}^{d−1} 2^(d−r) T_r = o(a).

Indeed d≤√(2B), giving the first estimate by (2). The successive
terms in the sum grow by a factor at least two, and the final one
is 2T_{d−1}≤2a/2^d. This proves the claimed single exception
per block. The increasing threshold ratios compensate for the
doubling in the sum recurrence.

## Returning to the digit argument

Write H for the limiting top log height divided by a on any selected
list and use b_j=∑_{i<j}t_i as in InfiniteFlows. The preceding
estimate shows that the Hausdorff limit of the marker positions
b_j/a is finite on [0,H−2η] for every fixed η>0. Indeed the prefix
b_j/a≤H−3η/2 has all heights ≥ηa by (3) of InfiniteFlows.
Delete the bounded number of simple rows and apply the estimate
on each intervening block. Outside boundedly many individual steps
the total cost there is o(a), so the positions are covered by
boundedly many intervals of vanishing width. This suffices even
when many rows cluster at a single position.

Consequently the only possible accumulation point of a marker set
is H. This is the only use of bounded high-row counts needed to
control the supports in [InfiniteFlows](InfiniteFlows.md). In the
rational gap argument when all marker limits are finite, choose a
threshold strictly between zero and the least positive limiting
height, or any positive threshold if there are none. By the uniform
height formula (3) there, the small vertices form one suffix on
each list since b_j is increasing and the threshold lies in a fixed
gap. The omitted large vertices can be as many as a+1, still with
exponentially small reciprocal sum. In grouping the digits there
are at most a+1 terms, and the common denominator and height bounds
used there are unchanged. The contraction uses only that on a row
with positive outgoing rate the head has positive log rate, so all
list vertices have exponentially small reciprocal, again with at
most a+1 terms. All other arguments of InfiniteFlows apply unchanged,
giving the contradiction and (1).

[Finite controls](check_approx_radical.py) check the divided congruence
on 4,680 synthetic triples of distinct-base odd powers and the threshold
recurrence on 2,800 cost lists with weights satisfying (3).
[Output](approx_radical.log). The asymptotic argument is not formalised.
