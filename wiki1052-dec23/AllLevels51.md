# Separate Mersenne suppliers at every polynomially large order

Use the hypotheses and notation of [Local51](Local51.md). Fix
0<δ≤1. For bounded s and bounded n/8^a there is a constant c>0
such that for every sufficiently large a the following holds.

For **each** d|a with a/d odd and d≥a^δ there is an active
singleton seed block X_p with ord_p(2)=2d whose successor has
at least c(log a)² simple Mersenne prime divisors with indices
above a^(δ/4). If d=2m for m odd there is such a supplier on
**each** sign of [Signs47](Signs47.md), labelled by which
factor 2^m+1±2^((m+1)/2) contains p. All these suppliers are
distinct and all the selected Mersenne primes are distinct.

The new points are separating the large terms of a Möbius
product and treating a possible exact equality by a binary
expansion. This is a written argument subject to review.

## A short product to high precision

Suppose the uniform assertion fails. Pass to a sequence with
a→∞, a chosen d and sign if applicable, for which the largest
qualifying count divided by (log a)² tends to zero (zero for
an empty choice). The divisor count of the odd part of a is
bounded. Indeed every sufficiently large eligible index brings
at least one different prime by the exact-order estimate of
[Levels46](Levels46.md), since φ(2d)≫d/log log(3d).
Thus all products below have boundedly many terms. Pass to
subsequences fixing the number of primes and multiplicities.
For every odd prime factor of d take the limit of log p/log a.
Let w be the product with multiplicities of those of limit zero,
so w=a^o(1). Call the other odd prime factors large.

Take F=Φ_(2d)(2) in the unsigned case, and A_s(m) of Signs47
on the chosen side in the signed case (the subscript here is a
sign). With u the odd part of d the Möbius product is over e|u
with exponent μ(e). Its factors before raising to μ(e) are

    2^(d/e)+1,     or     2^(m/e)+1 ± χ(m/e) 2^((m/e+1)/2)

with the same fixed sign convention as Signs47. Retain the factors
with e|w, extracting their leading powers of two. Put the others
into a positive rational C without normalising them. Thus

    F=2^N C f.

Set g=d/rad(w) in the unsigned case and g=(m/rad(w)−1)/2
in the signed case. Then g≥a^(δ−o(1)) up to a constant.
For some κ>0 the log heights of C and its inverse are
O(g a^(−κ)), since every omitted term divides its argument
index by at least one large prime. If no terms were omitted
take C=1. In the retained product the unique smallest argument
is at e=rad(w), and every other contributing argument is at
least three times larger. Hence with x=2^(−g),

    f=(1+x)^μ(rad(w)) (1+O(x³))

in the unsigned case. In the signed case it is

    f=(1±x+x²/2)^μ(rad(w)) (1+O(x³)).

In particular when f<1, 1/f=1+x+c₂ x²+O(x³) with c₂≤1/2.

## The local abundance and the exact boundary

Take as roots all full blocks on the indicated exact order and
side. They exist for large d by the lifting estimate and Signs47.
Their product is F J/P with J,P odd of log O(log a), exactly
as in Local51. The loss P is supported away from the roots.
The omitted factors in C have only seed primes of strictly
lower order, since they divide 2^(d/e)+1 with e>1.
Use the same attached leaves, bounded U and abundance A.
Now R=A f=2^t PU/(CJ), where t is the sum of the vertex binary
costs minus N. Both R and 1/R have log height O(log a+g a^(−κ))
because 1≤A≤2. Once a vertex has been deleted, equality of the
remaining abundance times f to one is excluded exactly as in
Local51. A removed root's entire power survives in the updated
U, or a removed leaf survives if no root was deleted. Neither
can be cancelled by C, and J has strictly too few copies.

It remains to exclude equality initially. Suppose A=1/f.
Then f<1 and every vertex X satisfies 1/X≤A−1=O(x).
For a leaf q write q+1=D_q 2^j. The D_q are bounded and
only boundedly many exceed one since their product divides U.
All the others have distinct prime indices j. For every root
the part of X_p+1 left after removing its leaves is a bounded
positive integer B_p, since its odd part divides U and t_p≤2.
Thus every root has at least one leaf. A root with two or more
leaves contributes O(x²) to the sum of 1/(X+1). For a root
with just one leaf q,

    1/(X_p+1)=1/(B_p q) > 1/(B_p D_q 2^j).

The difference is O(x²), and there are boundedly many roots.

The sum of 1/(X+1) over all vertices equals x+O(x²), by
expanding ln A and using positivity and A=1+x+O(x²).
Consequently, dividing by x, we have

    1+O(x) = Σ_{ordinary leaves} 2^(g−j)
                 + Σ_{exceptions} c_i 2^(g−j_i).

Here ordinary leaves are all D_q=1 leaves. Exceptions are
the other leaves with c_i=1/D_q and the extra contributions
of single-leaf roots with c_i=1/(B_p D_q), possibly using
the same index again. The list of exceptions is bounded,
coefficients come from a fixed finite rational set, and all
j−g are bounded below. Pass to a subsequence stabilising
the exceptional coefficients and offsets or making the offsets
tend to infinity. Stabilise membership of each ordinary offset
by diagonal selection. The geometric tail is uniform, so the
sum of 2^(−i) over the limiting ordinary offsets is rational.

This limiting set is finite. Otherwise the eventually periodic
binary expansion of that rational (including the alternative
ending in ones) puts an entire infinite arithmetic progression
in the set. Take a prime r not dividing its step and its first
r terms. Their translates by g are simultaneously prime for all
sufficiently late sequence indices, yet one is divisible by r
and larger than r. This is impossible.

Thus a fixed finite selection of terms already sums to exactly
one in the limit, and its normalised lower bounds are identical
at every sufficiently late stage. They correspond to distinct
vertices, even for the paired root and leaf. For their positive
constants α_i summing to one, each actual 1/(X_i+1)≥α_i x.
Consequently

    A ≥ ∏ (1−α_i x)^(−1)
      ≥ 1+x+(1+Σ α_i²)x²/2.

This exceeds 1/f for large g, a contradiction. This step uses
only the primality of the ordinary leaf indices.

## Counting the remaining large leaves

Apply the stopping argument of Local51 with the new R,f,g.
Absorbing log(X+1)≤a^(δ/4)+1 now gives initial log numerator
O(log a+g a^(−κ)+a^(δ/2))=O(g a^(−κ')) for some κ'>0,
which may be decreased to include log(2K). Before the first
crossing the prefix deficits are bounded as there, and any
crossing above one costs log numerator ≥g−O(1). The sentinel
g/2 gives the same order of cost if no crossing occurs earlier.
With boundedly many exceptions the number l of ordinary
vertices processed therefore satisfies

    κ' log a ≤ O(1+√l).

Some root has ≫ (log a)² such leaves, contrary to the
countersequence. Constants may depend on the subsequence
in this contradiction since the original ratios tend to zero.
Thus the uniform positive constant exists.
