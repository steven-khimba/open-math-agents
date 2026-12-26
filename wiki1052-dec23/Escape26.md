# A square-root jump for indirect returns of arbitrary length

Use natural logs and the graph of [Escape23](Escape23.md).
A simple odd prime p in a unitary perfect n has a unique path

    b → r → … → p,

where b is binary or repeated and r through p are simple.
Allow r=p. Write d=ord_r(b)/2 and e_b=ν_b(n). Then d divides
e_b with odd quotient. Put M=r/p, h=log p.

**Indirect returns.** Fix C>0. Outside simple p≥T of reciprocal
sum O(1/log log T), uniformly in n, every return with b|p+1
and e_b≤(p/b)^C satisfies, with Y=p/b,

    M ≥ max(√Y, Y/b) · Y^(−o(1)).                                 (1)

Here Y→∞ uniformly. There is no bound on the number of simple
intermediates or the number of factors in their successors.
This raises the exponent 0.05 of the
[polynomial return estimate](IndirectOrderCost.md#a-polynomial-variant)
to 1/2 up to a vanishing loss. In particular for b=p^(α+o(1)),
0≤α<1, the first simple prime must have

    r ≥ p^(max((3−α)/2, 2−2α)−o(1)).

For b=2 this includes binary returns through any simple run.
The nearly quadratic estimate for small b is also consistent
with the [unconditional global source bound](AstraAbundanceNext.md#2-all-order-levels-and-a-quadratic-threshold).
The improvement concerns conditioning on the recipient when
b is large.

## Conditioning on any joint payment

In each doubling band X≤p<2X put H=log X and, for every
positive integer Q≤3X, assign arbitrary weights w_Q(b,d)≥0
on possible source and order pairs, summing to at most one
for each Q. These choices may depend on the entire graph and
the band. Apart from simple p≥T of reciprocal sum O(1/log T),
simultaneously for **every** divisor Q of p+1, the actual pair
(b,d) satisfies

    M min(M,Q) (1+log b/H)
        ≥ (X/Q) w_Q(b,d)² / H^10.                                (2)

Thus Q may specify a product of distinct recipients, a full
prime power payment, or a mixture of the two. A single system
of weights is fixed before counting the exceptions. No uniform
claim over all systems at once is intended.

For example, for any selected family of paths let A_Q comprise
the distinct pairs occurring in the family with Q|p+1 in the
band. Taking weights proportional to √(1+log b/H) gives

    Σ_((b,d) in A_Q) √(1+log b/H)
       ≥ √(X/Q) / (H^5 √(M min(M,Q)))                            (3)

at each surviving selected p. The same holds for any assigned
list at Q whenever the actual pair is on the list. This includes
lists varying with Q, irrespective of how many paths between
one source and the joint recipients use the same pair.

## Counting by the final residue of the first simple prime

Fix Q,b,d. Write Y₀=X/Q and B=1+log b/H. Count simple p in
the band with Q|p+1, this source and order, and r/p≤W, where
1≤W≤2X. The count is

    ≪ √(B Y₀ W min(W,Q)).                                        (4)

First, each contributing r divides b^d+1 and r≥X, giving
at most O(Bd) choices for r. Each r has O(1) possible p in the
band. Indeed a simple child x of an odd simple parent y
satisfies x≤(y+1)/2. Two distinct odd primes in [X,2X) cannot
therefore be ancestor and descendant if X is a power of two,
as we assume. The simple children have product at most
(y+1)/2<y and have unique parents. Multiplying recursively
over the antichain of endpoints gives Σ log p≤log r for
each r, and r≤4X². This gives the bound O(Bd) also for p.

Next reverse the simple steps, each of the form x↦m x−1
with m≥2. Composition gives r=A p−C with 0≤C<A and
A≤r/(p−1)≤2W. Instead of counting all affine pairs, retain
only the integer t=A+C. It satisfies

    1≤t≤4W,        r≡−t mod Q,        r≡1 mod d.

Put g=gcd(d,Q). Compatibility forces g|t+1. If any t occurs
then g≤4W+1, and there are O(W/g) possible t. Each fixes one
residue class modulo Qd/g. As r≤2WX, this gives at most

    O((W/g)(1+W Y₀ g/d)) = O(W+W²Y₀/d)

possibilities. This is the cancellation allowing composite Q.
Counting just r≡1 mod d gives the alternative O(1+WX/d).
Use the former when W≤Q and the latter otherwise. The result
is O(W+W min(W,Q)Y₀/d). For nonempty sets Y₀≥1/3,
so the additive terms are harmless. If W≤Q then W≪W√(B Y₀),
and if W>Q the alternative count has additive term one.
Taking the geometric mean for the other terms proves (4).

## Summing the losses

For fixed Q,b,d a violation of (2) requires

    M min(M,Q) < Z = Y₀ w_Q(b,d)² / (B H^10).

If Z≤1 there is nothing to count. Otherwise take
W=max(√Z,Z/Q), the inverse of W↦W min(W,Q) at Z.
This lies in [1,2X]. By (4) the number of violations is
O(Y₀ w_Q(b,d)/H^5). Sum over the pairs, then over **all**
Q≤3X using Σ1/Q≪H. The cost is O(X/H⁴) per band, more
than sufficient after division by X and dyadic summation.

For (1) take Q=b prime and give equal weights to the pairs
(b,d) with d|e_b and e_b/d odd. There are τₒ(e_b) such pairs.
By the [large factor exclusion](DirectOrderCost.md#counting-in-one-band)
we may require X/b≥exp(H/(log H)²), with the stated additional
reciprocal loss. Thus H^10=Y^o(1), and the elementary divisor
bound gives τₒ(e_b)=Y^o(1) for e_b≤Y^C. Also B=O(1).
It follows that M min(M,b)≥Y^(1−o(1)), proving (1).

The estimate controls the abundance of the terminal p without
an a priori bound on the size of r. It leaves large jumps and
arbitrarily many order levels possible. In particular it does
not force the full abundance tail to vanish.
