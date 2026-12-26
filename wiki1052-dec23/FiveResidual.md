# A lower bound on the external supply of 5

Let n be unitary perfect, a=v₂(n) odd and at least 9. Write
X_q=q^v_q(n) and e=v₅(n). Assume that 5 is the only odd prime
dividing two or more different factors X_q+1. Include the factor at 2
when counting suppliers.

Starting at 2, follow all odd factors of successors until reaching 5.
Let j count the copies of 5 supplied by these rows, with multiplicity.
It excludes all returns from the group starting at 5. Thus 5^j is
the transfer D in [DivisorBudget](DivisorBudget.md). Put s=v₂(e).

**Computer-assisted result.** The following bounds hold, including
when a itself is prime.

| Class | Necessary j | Minimum copies of 2 supplied by the group at 5 | Upper density of allowed j |
|---|---:|---:|---:|
| s=1 | ≥27 | 63 | <0.244 |
| s=2 | ≥21 | 49 | <0.418 |
| s≥3 | ≥20 | 47 | <0.571 |

The density column bounds a necessary set of positive integer indices
j in each class. It makes no prediction about how often solutions
occur. In particular D≥5^20=95,367,431,640,625. Large D remains possible.
There is no bound here on the size of a or on the number of primes
for unrestricted #1052.

## 1. Two groups and an exact target

The product identity ∏(X_q+1)=2n implies that each odd prime except
5 has one supplier providing its whole power. Following suppliers
backwards strictly increases the power until reaching 2 or 5, since
a whole odd child y of an odd power x satisfies y≤(x+1)/2<x.
This assigns every vertex to exactly one of two groups, including
the starting vertex in its own group. All powers other than 5^e in
the group starting at 5 are smaller than 5^e.

Call ∏(1+1/X_q) over a set of rows its abundance. Let v be the
sum of v₂(X_q+1) over the group at 5. Its abundance is

    T = 2^v / 5^j,         1 < T < 2,       v = bitlength(5^j).

Indeed the 5 group supplies e−j copies of 5 to itself and its other
odd payments cancel. This also proves j>0. The abundance of the
other group, including 2, is 2/T. This is the cancellation in the
[earlier residual enumeration](../erdos1052-research/research/erdos1052/erdos1052-four-row-transfer-range.md#exact-residual-enumeration).
Here the split assumption is on suppliers. Arbitrary powers can occur
at all other odd primes.

By [SharedOdd](SharedOdd.md) and [FiveChains](FiveChains.md), 3 occurs
exactly once and e is even and exceeds 100. The only copy of 3 comes
from 2. Hence every odd power other than 3 is 1 modulo 3. In particular
5^e contributes just one copy of 2. When 8 divides e we can use
e≥1024. Indeed [LiftAscent](LiftAscent.md) rules out s=3 through 7
and s=9, and s=8 forces the odd factor 1655809 in e.

## 2. Allocate each forced chain only once

Use the full powers forced in FiveChains. Each tuple below is written
from smallest to largest. After removing the 2 and 5 parts, each
successor in a tuple is its immediate predecessor, or 1 for the
first entry. Therefore each tuple must be entirely in one group.

* For s=1 use (7,13), (19,37,73), (31,61,121,241), (79,157,313),
  (127), (199,397), (499,997), (1279). The first tuple belongs to
  the group at 5 because 13 divides 5^e+1.
* For s=2 use (7,13), (19,37,73), (31,61), (79,157,313). The last
  tuple belongs to the group at 5. Indeed 5^4+1=2·313 and
  313 cannot divide e/4. Otherwise 5009, a prime that is 2 modulo 3,
  occurs exactly once in 5^(4·313)+1, impossible by the subpower
  assertion of LiftAscent. Lifting therefore gives a single 313,
  forcing the other two powers.
* For s≥3 use (7,13), (19,37,73), (31,61), (79).

For an assignment write U for the abundance of the tuples assigned
to 5 and V for that of the other tuples. Then

    U < T < 3/(2V).

The left side omits at least the factor for 5. The right side
uses 3 in the binary group and omits at least the factor for 2.
Also the tuples on the 5 side can spend at most v−1 copies of 2,
and those on the binary side at most j copies of 5.

The interval test alone holds at every j. Take the union of the
intervals over the allowed assignments, ignoring the last two budgets.
For each disjoint interval (l,r) the proportion of indices is
log₂(r/l), since log₂ T is the fractional part of −j log₂ 5.
For completeness, at each nonzero integer frequency the exponential
sum over j is a geometric sum with ratio different from 1. Its mean
tends to zero, hence so does the error for trigonometric polynomials.
Continuous periodic majorants and minorants of the interval indicator
with arbitrarily small integral difference can be uniformly approximated
by such polynomials, giving the assertion. Endpoints do not affect it.
The [interval check](check_five_intervals.py) uses rational endpoints
and compares (∏ r/l)^1000 with integer powers of two. It gives the
[intervals and density bounds](five_intervals.log).

## 3. Completing the group at 5

Remove all chosen tuples from the target T at once, leaving 5^e for
last. In increasing order add the other powers of the group at 5,
omitting the already processed tuples. The state records

* h remaining copies of 2, including one for 5^e,
* b equal to j plus the copies of 5 already supplied internally,
* R the list of processed powers still to receive their incoming edge,
  except a reserved root c paid directly by 5,
* the product P of all processed powers and the last ordinary power
  added (initially use 5).

Here c=13 for s=1, c=313 for s=2, and c=1 as an empty factor otherwise.
Initially R consists of the tops of the chosen tuples apart from c.
The abundance still required is exactly

    N/B,      N=2^h c ∏R,      B=5^b,      D'=N−B>0.

If h=1 the only remaining row is 5^e. It pays no 5, so e=b and
D'=1 is necessary. Otherwise let y be the smallest unprocessed power,
z=y+1. The row at 5 is still larger. Every ordinary child of y must
already be processed by the strict decrease along each whole edge.
The reserved root cannot be reused. Consequently

    z = 2^t 5^k ∏S,      S⊆R,      1≤t<h,       t+k odd.

Parity follows from y≡1 modulo 3 as every element of R is also 1
modulo 3. For the remaining product of reciprocal abundance factors
we have

    1/z < 1−B/N ≤ h/z,     hence    N/D' < z ≤ hN/D'.

The lower inequality uses the additional row at 5. The upper one uses
at most h remaining rows and the sum of their reciprocal successors.
This bounds the search without any assumed cutoff on e or on y.

Remove S from R and add y. Subtract t from h, add k to b and
multiply P by y. With M=N/(2^t ∏S), the new numerator is My and
the new deficit is

    My − 5^k B = 5^k D' − M,       M = 5^k N/z.

The shortened replay uses this identity when just the last row will
remain. The full replay skips that shortcut. Both reject gcd(P,y)>1
and multiples of 5. The only other filter on the base retains every
odd y passing the base-two Fermat test, every square and every odd
power of exponent at least three with base at least 7. These tests
may admit extra composites. Every genuine full power passes.

### Exponent pruning

At a state with h copies left, write l=bitlength(h). The window gives

    2·5^k ≤ z ≤ h(1+B/D') ≤ 2h·5^b,      k≤b+l.

The parameter b+l can at most double at each step, using the
original l throughout, since h decreases. Thus e≤(b+l)2^(h−1).
More precisely after choosing t,k we require
e≤(b+k+l)2^(h−t−1). Even before considering an individual choice
one may take t=1 and k=floor(bitlength(H+1)/2) in this upper bound,
where H=floor(hN/D'), since 4^k≤5^k≤H for the actual k.
These tests use lower bounds 102, 104 and 1024 on e respectively.
The second is a deliberately relaxed bound since s=2 makes e a
multiple of four greater than 100.

## 4. Verification

The [integer search](check_five_residual.py) exhausts all positive
j below the stated lower bounds. No branch survives. There are no
search depth, time, size or state caps. The cache bound affects
runtime only. The last-row shortcut accounts for the small difference
between the two runs.

| Class | j checked | [With shortcut](five_residual.log) | [Without shortcut](five_residual_full.log) |
|---|---:|---:|---:|
| s=1 | 1–26 | 2,091 | 2,091 |
| s=2 | 1–20 | 543,034 | 543,172 |
| s≥3 | 1–19 | 1,953,065 | 1,953,065 |

Run from this directory with Python 3 and SymPy for the earlier inputs.

    python3 check_five_chains.py
    python3 check_lift_ascent.py
    python3 check_five_intervals.py
    python3 check_five_residual.py
    python3 check_five_residual.py --full-last

[Lean checks](FiveResidual.lean) cover local arithmetic and the
window inequality ([output](FiveResidual.log)). The finite enumeration
and the application of the earlier results are written and computational
arguments. Both replays use the same generator. The thresholds are
necessary conditions, with no existence claim at the first unexcluded
indices. Further split primes can break the assignment rule.
