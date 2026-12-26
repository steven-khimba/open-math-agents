# A factorial lower bound on outside supply at every odd prime

Let n be unitary perfect. Write X_v for the full power at each prime,
X_p=p^e for a chosen odd prime and T=τ(oddpart(e)). Logs are binary.
Use the arbitrary selected forest of [OddLayerCost](OddLayerCost.md).
It starts with payments from p, has odd vertices other than p and
can branch to any depth. Each selected edge pays the entire part
of its parent's successor supported at the child. At vertex v let
I_v be X_v divided by its incoming payment and select h_v≥0 copies
of p paid by X_v+1. Put I=∏ I_v and j=∑ h_v. Then uniformly as T grows,

    (e−j) log p + 2 log I ≥ (2−o(1)) T log T.                     (1)

For a split p follow all paths through single-supplier odd vertices
until the first split or 2, keeping all copies on first returns to p.
Here I=1. Thus the product of copies of p supplied from outside its
own group is at least T^((2−o(1))T). There is no restriction on the
size of p, the number of splits elsewhere, or the sizes of paths.
No abc or geometric theorem is used.

For example, for p fixed and e the product of the first w odd primes
this requires (2−o(1)) w 2^w bits. The [prefix bound](ReturnLayers.md)
in its uniform form gives order 2^w log w in this example. Other
exponents can favour that bound, or the copy count in OddLayerCost.

## 1. Keeping all divisor indices

Write e=bu with b a power of two and u odd. Partition by d|u as in
[OddLayerCost](OddLayerCost.md#one-group-at-a-time). For each odd
prime q dividing p^e+1 place its full payment in the group of index
ord_q(p^b)/2, with its selected tree if present. Place the binary
part in group 1. Write

    g=bd/rad(d),  N=bφ(d),  F=Φ_(2d)(p^b),  f=F/p^N.

The assigned product is Fγ/L in reduced relative terms. A prime q
at index i gains one copy from each later index i q^s dividing u,
s≥1, by lifting. Each loss is a single prime, necessarily the
largest prime divisor of that index since i|(q−1). Drop gaining
indices and the first loss per prime, at most 2ω(u)≤2 log T.
Now γ=1, L≤g, and L has at most 1+log T possible values.

Within each group let J=∏I_v, A=∏(1+1/X_v), m the vertex count,
r=∑h_v. Let M multiply the assigned factors not sent to selected
roots and all factors in successors left after removing selected child
payments and selected p copies. Over all groups, including the dropped
ones, cancellation gives

    ∏(MJ) ≤ 2 p^(e−j) I²,     ∑(A−1)≤1,      M≥2^m.

At every remaining group

    R = ML p^(r−N)/J = A f,       2/3 < f < 3/2.                 (2)

The abundance inequalities follow from the full product 2. Crucially
R≠1. If m>0 then M is even while J,L,p are odd. If m=0 then
R=f≠1 since F is prime to p. This uses the odd starting prime.

Fix 0<η<1. Discard at most T^(1−η/4) groups with A−1>T^(−1+η/4).
We show that only o(T) remaining groups have MJ≤T^(2−η).
Restrict to these small products for the rest of the count.

## 2. How close two normalised factors can be

The exact expansion, with μ the Möbius function, is

    f = ∏_{t|rad(d)} (1+p^(−gt))^μ(rad(d)/t).

In particular |f−1|≤2 p^(−g). Fix g and the sign μ(rad(d)).
For different d,d' in this class let l be the smallest prime
belonging to just one of their supports. Then

    p^(−gl)/4 ≤ |f_d−f_d'| ≤ 4 p^(−gl).                         (3)

Indeed g and the support determine d. In the natural log difference
all terms below l cancel. At l the absolute contribution is between
(3/4)p^(−gl) and p^(−gl). The remaining odd indices cost at most
2 p^(−gl)/(p^(2g)−1) ≤ p^(−gl)/4. Apply the mean value theorem
using (2). This first difference will also control extremely small
abundances.

Take Z=ceil(20 log T). If g>Z then R is within 2p^(−g) of A.
When R is near one, its reduced denominator is at most 2MJ L:
for r≥N use J, otherwise use R≥1/2 and numerator ≤ML.
Thus |R−1|≥1/(2T²g) and A−1≥1/(4T²g) for large T.
In the counting argument below we need the sharper handling of
possibly enormous g given in Section 4.

Split the indices with g≤Z by g, sign and the subset of primes
≤Z dividing d. Within a class, (3) makes the variation of f at
most 4·3^(−Z). Use one extra class for all g>Z. Split every class
also by L. There are T^o(1) classes since π(Z)=O(Z/log Z).

## 3. Counting possible pairs M,J

In a class all R lie in an interval of length O(T^(−1+η/4)) in
[1/2,3]. Split M,J into dyadic ranges [U,2U), [V,2V) respectively.
There are O(log² T) choices. At fixed ranges the exponent r−N
has O(1) choices by (2), even with huge L. Fix that exponent.

For each J the interval for M has length O(U T^(−1+η/4)).
Counting instead by M gives the analogous bound with V, using
the bounded derivative of inversion on [1/2,3]. Thus the number
of pairs is at most

    O(min(U,V) + UV T^(−1+η/4)) = O(T^(1−η/2)).

This counts pairs, not occurrences. We must control repetitions.

## 4. Localising a terminal even when A is extremely close to one

Fix a class, M,J and r−N, hence R. For g>Z the abundance difference
A−1 is comparable to |R−1| by the gap above. For g≤Z choose an
index d₀ minimising |R−f| among these occurrences. Apart from d₀,

    |f_d−f_d₀|/2 ≤ |R−f_d| ≤ |f_d−f_d₀| + |R−f_d₀|.

For clarity, to get two-sided scales use the maximum of
|R−f_d₀| and |f_d−f_d₀|. The left inequality and minimality give
at least half that maximum, and the upper bound is at most twice it.
By (3) the possible positive A−1 therefore lie in O(1+ω(u))
intervals [z,100z] with z>0. An empty group occurs at most once
by injectivity, and cannot occur for g>Z by the gap. This step
does not impose a lower bound independent of u on z.

For a nonempty occurrence take a smallest X_v in the group.
Since A−1≤2m/X_v, it is at most 2m/(A−1). Follow selected
children until a terminal X. Each step to w increases size by
at most a factor I_w since the selected odd payment is at most
(X_parent+1)/2. Therefore

    1/(A−1) ≤ X ≤ 2mJ/(A−1),       X+1 = h p^s,     h | M.

The lower bound uses the terminal's own abundance. Even for a
tiny z the ratio between the largest and smallest possible X+1
in that interval is O((1+log T)T²), since m≤log M. Thus each
divisor h permits O(log T) consecutive possibilities for s.
There are τ(M)=T^o(1) divisors by the elementary divisor bound
and terminals in different groups are distinct. This proves
T^o(1) occurrences per pair with its class and exponent fixed.

Combining the counts gives O(T^(1−η/2+o(1))) small products after
the initial discards. Sum log(MJ) over the other T−o(T) groups,
use the global inequality in Section 1 and let η decrease to zero.
This proves (1).

## Checks and limitations

The counting strategy adapts [LayerPayments](LayerPayments.md).
Keeping every index requires grouping by the small prime factors
and using (3) for the residual distances. [Exact tests](check_odd_profiles.py)
check 2,160 first differences and 13,554 nonempty local cases,
including 12,309 with shared input and nine walks from a smallest
vertex to a different terminal ([output](odd_profiles.log)).
Run python3 check_odd_profiles.py. The asymptotic proof is written
and has not been fully formalised. The argument permits large
external supply, and T can be as small as one for a power of two
exponent. Finiteness remains open.
