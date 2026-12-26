# A finite restriction on consecutive leaf indices

Here is a separate constraint on the shape of the leaves.
Use [Gims53](Gims53.md) notation and binary logs. Let v=ν₂(a),
K=20,996,011. For v≥K+100 and VH≤2^33 the leaf constraints
alone would require at least nine exceptional leaves with
j=ν₂(q+1)≥3. This yields VH>2^33 by the payment calculation.
[Effective55](Effective55.md) gives a stronger size bound by a
different argument. This note preserves the two-index method.

Every seed prime p is 1 modulo 2^(v+1), so V=1 and
(X_p+1)/2≡1 modulo 2^v. Use all seeds as roots and all simple
odd nonseed primes q paid by these roots as leaves. Write

    (X_p+1)/2=u_p ∏_{children} q,   C=∏ u_p,
    q+1=D_q 2^j,                    U=C ∏ D_q ≤ H² ≤2^66.

Order leaves by j, breaking ties arbitrarily. There are at most
20 exceptional leaves (D_q>1) since ∏D_q≤H. The sum S₀ of
indices j≤2 is ≤28, as each odd D>1 occurs at most twice
there and two copies each of 3,5,…,15 already have product
above 2^33. The only ordinary possibility there is 3 with j=2.

Assume at most eight exceptional leaves have j≥3. Process all
leaves below K, with a final sentinel at K (no factor inserted
there). At a prefix after the j≤2 leaves let j denote the next
index or sentinel. Let P be the product of q/(q+1) so far, S
the sum of indices already used, and set

    Q=C ∏_{processed} q,      B=∏_{unprocessed} D_q,
    P* = 1/(A(1+2^(−a))) = 2^L/U,

where A is the product of abundance factors of all leaves and
roots. This identity is by direct cancellation and L is integral.
Since 1≤A≤2 and U≥1, L≥−1. If L=−1 then U=1 since A≤2.
But then every leaf is ordinary and their reciprocal product
is ≥1−Σ_{i prime}2^(−i)≥9/16, contradicting P*=1/2 because
the roots have negligible total loss as follows.

Roots with leaves of index ≤v have total loss at most
(v+20)2^(−v) by charging each to a different such leaf.
Roots with no leaves number at most 66 by the U bound.
Every other root has a different leaf of index >v, and their
losses sum to at most 21·2^(−v). Including 2^(−a) these errors
are below 2^(−K−50). Ordinary leaves from index j onward
have total loss ≤2^(1−j), and exceptional ones at most 8·2^(−j).
Consequently with b=S+L,

    1 ≤ N = 2^S U(P−P*) = Q B − 2^b ≤ 2^(S+70−j),
    Q≡±1 mod 2^j.                                                (1)

Strict positivity uses the binary factor. The congruence uses
∏ (X_p+1)/2 and the unprocessed leaves including all beyond K.

## Two steps

With S'=S−S₀ we claim for the current index and for consecutive
indices j,k respectively (k may be the sentinel),

    2j ≤ S'+250,              j+k ≤ S'+250.                     (2)

If j≤105 the first is immediate. Otherwise there is a processed
leaf with index ≥3 by (1) and S₀≤28. Such a prime is 7 modulo
8, so two has odd order there. Thus N=B is impossible, since
B would divide 2^b, forcing B=1 and Q=1+2^b.
Therefore 2^min(j,b)≤N+B. If b≤j then b≥S≥j−70,
so (1) gives N+B<2^b. Thus b>j and N≥2^(j−1),
giving 2j≤S+71. This proves the first claim.

For j≤105, if k≤105 the second bound is immediate. Otherwise
apply 2k≤S+j+71, and use S≥0 to get j+k≤S'+250.
For j>105 expand the first unprocessed leaf in the binary
congruence, obtaining

    N ≡ ±B(1+D_q 2^j) mod 2^min(k,2j,b).

Here exact equality with the positive expression cannot occur.
It would imply B=1 by oddness, so every remaining leaf is
ordinary and N=1+2^j. But N/2^b=P/P*−1 is strictly between
(1+2^j)2^(−2j) and twice that quantity. For the lower bound
use just the next abundance 1/(1−2^(−j)). For the upper bound
all remaining indices are distinct odd primes, with sum of
losses at most (4/3)2^(−j), plus the root and binary errors
below 2^(−K−50). Take the reciprocal of one minus this sum.
No integral b is possible.

Therefore

    2^min(k,2j,b) ≤ N+B(1+D_q 2^j) ≤ 2^(S+70−j)+2^(j+67).

Using 2j≤S+71 gives min(k,2j,b)≤S+139−j.
If the minimum is k we are done. If it is 2j, combine
3j≤S+139 with 2k≤S+j+71. If it is b, then j≤139 since b≥S,
so 3j≤S+210 and again use the bound for 2k. Each gives (2).

## Replay

Take x=S'+250. Keep upper bounds X,Y for x and x+j.
For an exceptional step the next pair is bounded by Y,2X
using (2). For an ordinary index i require X≥2i and Y≥3i.
The next x is at most a'=min(X+i,Y) and the next x+k is
at most min(1.5a',2X). Maximise coordinates separately across
skips and uses of the [GIMPS indices](https://www.mersenne.org/primes/).
Allow any remaining exceptional steps before each index and
the sentinel. The relaxation also allows extra ordinary indices
below three. [Exact replay](finite55.py) excludes eight exceptions.

Select nine exceptional leaves with j≥3 and charge one prime
from each odd output as in [FourCost54](FourCost54.md). Here
three, five and seven are nonseeds, and none can be a selected
leaf (seven has output one). For exponents e,b,f at these
three primes include B₀=h(3^e)h(5^b)h(7^f), reserving the
incoming copies from B₀ before allocating selected primes.
A copy at p≥11 gives h(p) by convexity, so a selected p≥11
costs p h(p)≥31. Thus fill available slots at three, five,
seven in increasing order and charge 31 for every other choice.
Also charge h(p) per copy in B₀ at p≥11. These receivers are
not selected leaves as the payments are from nonseeds. The
exponent cutoffs follow from h(p^e)≥p^e/(p+1). The minimum
in [the calculation](dycost55.py) exceeds 2^33, a contradiction.
[Output](finite55.log).
