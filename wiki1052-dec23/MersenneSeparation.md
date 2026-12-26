# A repeated exponent determines the small factors of the base plus one

Assume the local hypotheses of [MersenneCharge](MersenneCharge.md),
so p is an odd prime, l>1 and the odd part of p^l+1 is a product
of distinct Mersenne primes. Write d for the bit length of l,
b=ν₂(l+1), U=(p+1)/2^b and M_i=2^i−1.

**For l>3, l alone determines every M_i dividing U with i≤2d−b,
and whether U=1.** Thus two different exceptional bases in a
unitary perfect number always have different exponents. This
conclusion has no exponent cutoff.

Indeed let k be the least index in F_l(p)=(p^l+1)/(p+1).
By [OddExponent](OddExponent.md), l is prime and 3 modulo 4,
k is odd, ν₂(F_l(p)+1)=k and l divides 2^((k−1)/2)±1.
If (k−1)/2≤d−1 the only possibility is l=2^(d−1)+1 since
l>2^(d−1). This is 1 modulo 4 for d≥3. Hence k≥2d+1.

For any other possible base q, F_l(p) and F_l(q) are both −1
modulo 2^(2d+1). The divided difference of F_l on odd arguments
is odd since the derivative at 1 modulo 2 is (l−1)/2 modulo 2.
Consequently p≡q modulo 2^(2d+1), fixing U modulo 2^(2d+1−b).
The residue modulo four determines the parity of the number of
factors. After removing that sign the product is ∏(1−2^i).
If two such lists first differ at i, cancellation of their common
odd factors gives a difference of valuation exactly i. This proves
the recovery assertion. Since b≤d the recovered interval includes
all i≤d. By MersenneCharge every nonempty list has a least index
with 2^i≤2(l−1)<2^(d+1), hence i≤d. An empty list forces p=2^b−1.

In a single unitary perfect n a common recovered factor would
receive two copies, contradicting simplicity. For l=3 the only
possible base is 3 by [MersenneLift](MersenneLift.md). This proves
the distinctness assertion.

## A restriction across different exponents

For two exceptional bases p,q with distinct exponents l,h of
the same bit length d≥3, one has

    ν₂(l−h) = ν₂(p−q).

Indeed F_l(q)−F_h(q) has valuation ν₂(l−h) by factoring out
the odd power and using ν₂(q^2−1)=ν₂(q+1)+1 with q≡3 mod 4,
then lifting through squaring. This valuation is below d, whereas
F_l(p)−F_h(q) vanishes modulo 2^(2d+1). Apply the same divided
difference argument. In particular if the two b values agree and
the U lists have the same parity, the valuation is b plus the
smaller of their least indices, treating the empty list as infinite,
because the lists are disjoint. With opposite parity it is b+1.

Thus in each fixed (d,b,parity) class, all but at most one base
have a factor of U with index strictly below d−b. For example
if d−b≤2 each such class has at most one base. These restrictions
do not bound d itself.

[Exact tests](check_mersenne_separation.py) check low-bit recovery
and the divided difference and exponent identities on synthetic
inputs ([output](mersenne_separation.log)).
