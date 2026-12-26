# Reciprocal square pairs cannot account for all splitting

Let n be unitary perfect. Call p paired if p and another odd prime q
both occur with exponent two and p divides q²+1 and q divides p²+1.
Call an odd prime split if at least two distinct rows supply it. Use
the exceptional marks of [SparseSquares](SparseSquares.md) with
cutoff 256.

**Unconditional result.** Unless n is 6, 60 or 87360,

    Σ 1/p > 298 / 10^14,

where the sum is over odd split primes that are neither paired nor
marked. If 5 and 13 are paired the lower bound improves to 1/1000
minus 2/10^14. If 89 and 233 are paired one of 3, 5, 17 must split
outside the pairs and marks.

## Descent and cancellation

For p<q in a pair set r=(p²+1)/q. Then r<p and p divides r²+1
since rq≡1 modulo p. More generally the same descent works for
any positive integers 1<p<q with the mutual divisibilities. They
are coprime. The integer

    (p²+q²+1)/(pq) = (r+q)/p

is invariant under (p,q) ↦ (r,p). Descent ends at (1,2), so it
equals 3 throughout. Reversing the recurrence gives consecutive
members of 1,2,5,13,34,…, the odd-index Fibonacci numbers starting
at F₁=1, F₃=2. This follows from F_(i+4)=3F_(i+2)−F_i.
Every third Fibonacci number is even, so the two odd primes have

    p=F_i,   q=F_(i+2),    i=6k−1,    k≥1.

Writing r=3p−q and s=3q−p gives

    p²+1=qr,      q²+1=ps,      rs=pq+3.

Neither q divides r nor p divides s since p,q>3. Thus the cross-valuations are exactly one, and both square
rows need a second supplier. After cancelling their mutual payments, the pair
takes input pq and has output pq+3, including the two binary copies.
The residual odd products r/2 and s/2 are coprime since any common
odd divisor divides 8p and 8q. In particular s/2>q.

## The two small pairs

No pair can contain 3 or 17 by the recurrence. If 89 and 233 are
paired then their other odd outputs are 17 and 5·61 respectively.
If 5 is paired, 13²+1 also supplies 17, forcing a split at 17.
Otherwise, unless 5 or 17 splits, both are simple and 5+1 and
17+1 split 3. None of these small primes can be marked by the
size bound in SparseSquares.

Suppose 5 and 13 are paired. If 17 or 3 splits we are done.
Otherwise 13²+1=2·5·17 forces 17, then 17+1 forces 9.
The four rows 25,169,17,9 have abundance 16/13. They consume all
their own odd inputs except one copy of 13, and emit nothing else
odd. They pay four binary copies, hence a=ν₂(n)≥3. Equality would
supply 3 from 2³+1 as well, so a≥4.

Let T be the reciprocal sum of all other split odd primes outside
5 and 13. Mark odd rows paying any such prime, and delete them and
all ancestors along whole edges as in [WholeGap](WholeGap.md).
The four rows survive. The deleted reciprocal cost D satisfies

    D ≤ 6 (1+1/13) T/(1−T)              if T<1.

Indeed there is at most one optional copy of 13 across all marked
successors, and no 5.
For any other split q the sum of q^(−h) over possible positive
payments is at most 1/(q−1). Multiply these bounds as in WholeGap,
using ∏(1−1/q)≥1−T. The factor 6 covers the ancestor chains and
the product of unsplit abundances.

Remove the four fixed rows from the surviving collection. Each
remaining successor consists of a positive power of two, a subset
of smaller whole rows (used at most once), and possibly the one
13. No remaining row can have base 3,5,13 or 17. The exact
[search](check_fibonacci_cycles.py) using [the existing forest
enumerator](check_shared.py) proves abundance below 3/2 for this
remainder. It relaxes the base exclusions to the listed forbidden
values and allows at most one factor 13 overall.

For a prefix with unused rows R and abundance A, try all next
rows through H, starting at H=8 and doubling until

    cost(H)+2|R|/H < 1−A/(3/2).

The second term covers chains ending at visible children. For new
leaves 2^t 13^h−1>H, t≥1, sum 8/(2^t 13^h) at the first qualifying
t for each h≥0. This covers the geometric tail and the ancestor
bound 2/(X−1) per leaf. Once 2·13^h>H+1 sum the remaining geometric
series in h. This overcounts by allowing arbitrary h for the bound.
The prefix enumeration visits 29 states with maximum H=128.

Thus the surviving abundance is below 24/13. The original odd
abundance is at least 32/17, giving

    D > 1−(24/13)/(32/17) > 6 (14/13) / 999.

Hence T>1/1000. No second small pair can occur here because 17
was assumed unsplit.

## Removing the rest of the pairs

The [integer checks](fibonacci_cycles.log) give a proper divisor of
one member for each candidate start i=17,23,…,65. For i≥71 use
F_(i+2)≥2F_i and hence F_(i+6)≥8F_i. The total reciprocal sum of all remaining paired
bases is at most 4/F_71. Together with the marks this costs less
than 2/10^14. This proves the claimed strengthened bound for 5,13.

If neither small pair occurs and a≥38, subtract this cost from
the general 3/10^12 bound in WholeGap. For a≤37 and any splitting,
there must be a first split prime reachable from 2. Otherwise the
unreachable odd rows would receive no external inputs, contrary
to their abundance being less than two while paying at least one
binary factor. Before that first split the full odd powers are at
most 2^a+1 and decrease, so this split base is at most 2^37+1.
Its reciprocal alone exceeds 298/10^14 and it cannot lie in the
remaining pairs or marks. With no splitting use the exhaustive
classification in WholeGap.

The proof uses integer arithmetic and finite searches. It leaves
longer cycles, transfers through other rows and general exponents
open.
