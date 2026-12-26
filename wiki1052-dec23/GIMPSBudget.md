# A finite range without exceptions for the three-return estimate

Put a=v₂(n) for a unitary perfect number. In any spanning tree
directed from 2 write D=F₃+2J as in [BlockReturns](BlockReturns.md).
Thus F₃ counts copies of 2 left after taking the three largest
payments in each branch. J is the total binary logarithm of the
extra incoming factors at odd vertices. All logs below are binary.

Using the published GIMPS verification range, the following bounds
hold throughout the indicated intervals, including at prime a.

    a odd, 1,000,000 ≤ a < 64,000,000,000     D ≥ (3/26) a^(1/4).
    Any a, 36,000,000 ≤ a < 64,000,000,000    D ≥ (1/13) a^(1/4).

These are lower bounds on a feature of every tree, not exclusions
of solutions. No abc input is used. Beyond the range we get an
explicit necessary condition on Mersenne prime counts.

## Estimates independent of the GIMPS table

Let x=(21/4)a^(2/3). Let M(x) count i≤x for which 2^i−1 is prime.
For all a≥10^6 we have

    a ≤ (13/2) a^(3/4) D + x M(x).                                (1)

For odd a we may replace the final term by

    x + ∑_{i≤x, 2^i−1 prime} (i+3).                               (2)

In particular D<a^(1/4)/13 would force M(x)>√x/25 since
2(21/4)^(3/2)<25. This gives a pointwise test even when the
odd-quotient divisor test in [InheritedReturns](InheritedReturns.md)
has no useful smaller exponent. It does not assume a conjecture
on the asymptotic distribution of Mersenne primes.

## Explicit local constants

For each root payment P from 2 and its branch use the polynomial
argument of [TwoReturns](TwoReturns.md). Use W for the product of
additional inputs and V for the product of outputs not assigned to
children or selected returns. Start with at most three marks.
Write b=log(WV), v for the number of vertices. Then v≤3+log V.
Call a branch closed if b=0. We prove

    log P ≤ (13/2) b a^(3/4)       if b≥1,
    log P ≤ x                       if b=0.                       (3)

For b≥1 take k=3 and leave the marks unchanged. The coefficient
bound C=v+log(WV) is at most 5b. If b≥a^(1/4)/6 the estimate
already follows from log P≤a+1. For a closed branch v≤3, W=V=1.
Unmark the root, whose return is at most 2 bits since no prime
dividing 2^a+1 is 7 modulo 8, and no power of such a prime can be
7 modulo 8. This gives k=2, W=1, V≤4 and C≤5. We continue to use
b=0 to denote the original closed case.

Put L=floor((a/5)^(1/(k+1))). Simultaneous approximation of the k
selected exponents h_i gives 1≤Δ≤L^k, n_i≥0 and
b_i=Δh_i−a n_i with |b_i|≤a/L. Let E=∑|b_i|≤ka/L.
In the notation of TwoReturns the polynomial G has G(1)=PW,
and H(z)=1+2^a z^Δ. We claim

    log P ≤ CΔ + E + log Δ.                                      (4)

Here the error is E rather than twice E. Indeed every expanded
monomial has error equal to a subset sum of the b_i. The range
from minimum u to maximum z of those sums has width ≤E, and
u≤0≤z since the expansion includes the root stop. Each term has
coefficient bounded by WV before powers of 2, with at most 2^v
terms. For the factor of H left after removing the primitive gcd
with G, the product of G over its roots multiplied by 2^(−u) is
a nonzero integer of log size ≤CΔ+z−u. This uses exactly the
denominator and resultant argument of [VariableBranching](VariableBranching.md).
If (4) fails then the derivative bound on the common factor K
gives |G(1)/K(1)|≤WΔ since P is an odd prime power.

For completeness put d=a/Δ. If m=∑ n_i is zero, log P≤E+log V
directly. Otherwise G has a positive root and deg K≤m−1.
Here L≥21, E/a≤1/7 and d≥5^(3/4)a^(1/4) for k=3,
or d≥5^(2/3)a^(1/3) for k=2. Thus

    d−E/Δ > 2+log W+log Δ.

Indeed log W≤a^(1/4)/6 in both remaining cases and log Δ≤log a
≤a^(1/4) for a≥10^6. Also d>2+log Δ, so
log |K(1)|≤d(m−1)+1 since deg K≤Δ. If T=∑h_i then
log G(1)≥T−1 and T≥dm−E/Δ. Therefore |G(1)/K(1)|>WΔ,
a contradiction. This proves (4).

For k=2, L≥58. The right side in (4) is at most
5^(1/3)(1+2·59/58)a^(2/3)+log a < x.
For k=3 it is at most
5^(1/4)(b+3·22/21)a^(3/4)+log a < (13/2)b a^(3/4).
Here log a divided by either power of a decreases from a=10^6.

## Counting leaves instead of pairs

Each closed branch has at least one leaf. Every leaf in such a
branch is a full odd prime power X with X+1=2^i. By the elementary
argument in TwoReturns, X is a Mersenne prime. No leaf can be
reused across branches. Its index is at most x since the sum of
all returns in the closed branch is less than log P+1 by abundance,
and a nonsingleton has at least one other return. A singleton has
index 2. Thus there are at most M(x) closed branches. Also
a≤log(2^a+1)=log U+∑log P and log U+∑b=D, for U the unselected
part of the initial binary row. This proves (1).

For odd a, set aside the at most one closed branch containing 3
at a cost of x. In every other closed branch the sum of returns
is at most the sum of its leaf indices plus 3. Indeed the root
costs at most two and any middle vertex in a three-vertex chain
has return s=1 by the class restriction in BlockReturns.
This proves (2). The bound uses the actual prime leaves even
though the result concerns arbitrary spanning trees.

## Published data and checks

The [GIMPS milestones](https://www.mersenne.org/report_milestones/)
report all tests below 84 million verified on 16 November 2026.
The [GIMPS list](https://www.mersenne.org/primes/) gives
[51 indices below that threshold](gimps_below_84m.txt).
The underlying primality and completeness computations were not
repeated locally. The strict upper bound on a makes x<84,000,000.

[Exact interval check](check_gimps_budget.py) verifies the two local
coefficients and tests (2) against a/4 starting at 10^6 and xM(x)
against a/2 starting at 36 million. The ratios to a decrease
between consecutive inclusions of an index. The first integer
including i is 1+floor(√floor(((4i)^3−1)/21^3)), so integer
comparisons cover the full intervals. [Output](gimps_budget.log).
[Lean](GIMPSBudget.lean) checks the subset error bound and one
final rearrangement ([axioms](GIMPSBudget.log)). The main argument
is written mathematics.
