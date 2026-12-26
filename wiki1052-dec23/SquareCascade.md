# What equality in the fixed-set bound would require

Let n run through unitary perfect numbers. Fix a finite set S
containing 2. Use natural logs and set A=ν₂(n) log 2,
E=Σ_{p∈S} e_p log p→∞. Assume W_S=o(E) in the sense of
[ReturnCopies](ReturnCopies.md). Thus among the simple primes
supplied by S those making a one-way payment have negligible
log weight. This assumption holds in particular if there are none.

Let B be the sum of e_p log p for odd p in S congruent to 3
modulo 4. We obtain

    log n ≥ 3E + A + B − 2 min(A,E−A) − o(E).                     (1)

If S contains no odd primes congruent to 1 modulo 4 this gives
log n≥(3−o(1))E. For arbitrary S the worst ratio remains 5/2.
But if log n/E→5/2, almost all prime divisors q of 2^a+1, in
log weight, must occur to exponent two in n, with the following
additional property. For every fixed K>1,

    sup_{u>0} Σ_{q|2^a+1 prime, u≤log q≤Ku} log q = o(a),           (2)

where a=ν₂(n). In particular no fixed polynomial range, or fixed
number of multiplicative intervals in log size, can carry a
positive share. This excludes equality for any sequence on which
the left side for some K stays above δa with fixed δ>0.

## Accounting for inputs to S

We can suppose log n=O(E) along a proposed violation. The number
of primes is o(E) by the factorial bound. The total log weight
into S from S is o(E), by lifting at each fixed pair of primes
(or [HighCut](HighCut.md) on the rows with growing exponents).
For an outside prime q put h_q=log q and
w_q=log [q^e_q+1]_S, where brackets retain the S-part. We have

    Σ_{q outside S} w_q = E+o(E),
    Σ_{q outside S} max(0,w_q−h_q) = o(E).                        (3)

For the second bound use the [Subspace Theorem and lifting
estimate](SplitRadical.md#proof) with fixed ε, giving
w_q≤(1+ε)h_q+log e_q+O_{S,ε}(1). The sum of log e_q is o(E) by
concavity since Σe_q=O(E) and the number of terms is o(E).
Then let ε tend to zero. This argument allows arbitrary sharing.

Write M for the log weight of simple Mersenne primes outside S
supplied by S. By [ReturnCopies](ReturnCopies.md), M is at most
min(A,E−A)+o(E). Outside S the union of prime factors of the S
successors has log weight E+o(E) by abc and the S-unit gcd
estimate there. Its simple primes other than the Mersennes cost
o(E). Put Q equal to the repeated primes in this union. Thus

    Σ_Q h_q = E−M+o(E).

Write D=log n−E−M−2Σ_Q h_q. It counts every copy beyond two
on Q and the full height of all outside rows except Q and the
Mersennes already counted. In particular it is nonnegative.

The total demand A+B cannot be met by even exponents outside
S except for one binary copy per row. An odd prime congruent
to 3 modulo 4 cannot divide an even power plus one. The marked
Mersennes pay at most M+o(E). On Q an odd exponent is at least
three, so its possible w_q costs at most (e_q−2)h_q plus the
error in (3). All remaining outside rows pay at most their
height plus a bounded total abundance correction. Consequently

    A+B ≤ M+D+o(E).

Substitution proves (1).

## The square rows at equality

Suppose now log n/E→5/2. Then A∼E/2, M∼E/2, B=o(E) and D=o(E).
The odd rows in S must spend all but o(E) of their height on the
marked Mersennes, since the binary row supplies no Mersenne prime
above 3. Thus, up to o(E) in log weight, Q consists of the prime
divisors of 2^a+1 and they have exponent two. Write P for these
outside square seeds. We have Σ_P h_q=A+o(E). All rows outside
S, P and the marked Mersennes have total height o(E). This uses
e≤3(e−2) for e≥3.

The Mersennes return only to 2. Equation (3) therefore implies
Σ_P |log [q²+1]_S−h_q|=o(E). By deleting a set of total height
o(E), keep a subset V of P with min V tending to infinity and

    log [q²+1]_S/h_q = 1+o(1)    uniformly for q∈V.

For example take the square root of the mean absolute relative
error weighted by h_q as tolerance, plus E^(−1/4), and omit
q≤√E. For q,t in V let w(q,t)=ν_t(q²+1) log t. Then

    Σ_{q,t∈V} w(q,t) = A+o(E),                                    (4)
    Σ_{t∈V} w(q,t) ≤ (1+o(1))h_q,       Σ_{q∈V} w(q,t) ≤ h_t.

Indeed V demands 2Σ_V h_q and the binary row pays at most
A+o(E). Other sources outside V supply o(E) to V since the
odd S rows spend their height on Mersennes. The row bound
subtracts the S payment, and the column bound uses the copy
already supplied by 2. In particular the row and column sums
both differ from their respective h values by o(E) in total
absolute error. No independence of the intermediate primes is
assumed.

## Why concentration fails

By [SaturatedSquares](SaturatedSquares.md) every positive
w(q,t) satisfies h_t/h_q=o(1) uniformly. Otherwise a subsequence
of offending edges contradicts the local theorem. For any cut
h≤v there is therefore no flow from the lower side to the higher
side for large E. The flow in the other direction is o(E)
uniformly in v by subtracting the row and column sums on the lower
side in (4). For fixed K and any interval u≤h≤Ku every edge
from that interval lands strictly below u eventually. Its outgoing
weight is at most the crossing weight and hence o(E), uniformly
in u. By the row estimates so is the weight of the interval.
Restoring omitted seeds proves (2).

This is compatible with a distribution spread over increasingly
many scales. It does not settle finiteness.


## Branching forced at equality

For every fixed integer k, all but o(A) of the seed log weight
must come from square seeds sending to at least k different
smaller square seeds. Indeed, summing the row deficits in (4)
shows that all but o(A) of the h-weight in V has outgoing
weight at least h_q/2 within V. Each edge there has multiplicity
one because its target has already received a binary copy. Each
child has log size o(h_q) uniformly. Thus the number of children
tends uniformly to infinity on those rows. This works to any
fixed depth: if the bad rows at the preceding depth have total
h-weight o(A), the column bound charges at most o(A) to all
edges reaching them. Discard rows spending more than h_q/4 on
such edges, again costing o(A). There is enough remaining weight
for k good children. Within each tree all descendants are distinct
since the edge relation decreases and each target has only one
source in V.
