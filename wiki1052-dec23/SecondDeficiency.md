# A three-quarter logarithmic gap from two successive deficiencies

For unitary perfect n let a=v₂(n), b=v₃(n), E=a log 2+b log 3,
Δ=log n−2E, with natural logs. Then

    Δ ≥ (3/4) log E − O(1).                                      (1)

This improves the uniform half coefficient of [BinaryLogGap](BinaryLogGap.md).
It does not require Matveev, abc or Vojta. The unitary perfect
identity is essential here. This is not a bound for an isolated
shifted product.

## Reduction and exact cancellation

It suffices to work on an unbounded sequence with Δ≤(3/4)log E.
Use the elementary reduction of [BinaryLogGap](BinaryLogGap.md)
and the first section of [CoupledSquare](CoupledSquare.md) with
δ=1/4. We need none of the multiplicative order bounds. We have

* a=p² with p a prime ≡5 mod 9 and b an odd prime with
  b∼p² log 2/log 3.
* The primes above 3 dividing 2^a+1 or 3^b+1, called binary or
  ternary seeds respectively, are simple and disjoint. They
  satisfy q≡1 mod 2p or q≡1 mod 2b respectively.
* There is a binary seed q₀=2kp+1 with h₀=v₃(q₀+1)≤1.
  For any seed let z_q be the part of q+1 coprime to 6.
  Since v₂(q₀+1)≤2, z₀=z_{q₀} is between q₀/12 and q₀+1.

Let R be the product of all remaining full powers outside the seeds
and 2,3. Write Z_r for the part of r^f+1 coprime to 6, f=v_r(n).
Taking the part coprime to 6 in σ*(n)=2n, the successors at 2
and 3 account exactly for the seeds. Hence

    R = ∏_{r>3, r|n} Z_r,     log R=Δ+O(1).
    P = ∏_{seeds q≠q₀} z_q,    B=kP ≪ R/p ≪ √p.                (2)

The abundance of R tends to 2. Indeed the seed reciprocal sum
is O(log E/p) by spacing in the two residue classes and the
O(E) bound on the number of primes. Thus R has at least two
distinct prime factors for large E. Cancelling the parts coprime
to 6 in the unitary divisor R q₀ gives

    σ*(R q₀)/(2R q₀)=K/(P q₀),    K=2^x 3^y,     x≥2, y≥0.

In fact the numerator before division by 2 is a product of at
least three even successors. The positive integer

    A=P q₀−K

is coprime to P. Positivity follows because the abundance of
every proper unitary divisor of n is strictly below 2.

## A geometric bound on the omitted primes

For binary seeds other than q₀ write q+1=2u·3^h with 3∤u,
so u≤2z_q≤2P<p. Then u·3^h≡1 mod p. Equal h give identical
u and q. For h'>h the positive integer u'·3^(h'−h) is congruent
to u mod p and cannot equal u. Hence

    (q'+1)/(q+1) ≥ 1+p/u.

This orders these primes by h, with ratios tending uniformly to
infinity. For all ternary seeds the same proof with q+1=2u·2^h,
u=z_q≤P and modulus b gives ratios at least 1+b/P.
Consequently in either list the sum of the reciprocals of any
nonempty tail is at most twice its first reciprocal for large E.

The log abundance missing after R q₀ is at least A/(P q₀)
by −log(1−x)≥x. Ternary seeds contribute O(1/p²) and the
rows at 2 and 3 contribute exponentially little. Since P q₀≍pB
and B≪√p, a binary seed must remain. Write the smallest one
as q₁=2jp+1. The same comparison gives

    Aj ≪ B,      A,j ≪ B,      q₁ ≪ p B.                       (3)

Indeed subtract the O(1/p²) term, negligible even compared with
1/(P q₀), and use the geometric tail bound.

## The second deficiency

After adjoining q₁ the new deficiency relative to denominator
P q₀ q₁ is

    H=P q₀ q₁−K(q₁+1)=A(q₁+1)−P q₀
     =2pN+2A−P,      N=Aj−Pk.

Since H>0 and A,P≪√p, N≥0. We now exclude N=0 exactly.

If Aj=Pk then gcd(A,P)=1 gives j=mP and k=mA. Since
z_{q₁}|P and z_{q₁}|jp+1, it follows that z_{q₁}=1.
A binary seed of odd half-order with this property must be
3 mod 8, as proved in [PrimeReturn](PrimeReturn.md). Briefly,
q₁+1=4·3^h requires odd h by factorisation, giving 3 mod 8.
If q₁+1=2·3^h, odd h gives 5 mod 8 and order divisible by four.
Even h gives q₁≡17 mod 24, so 3 is a nonsquare and the order
of 3 has 2-valuation v₂(q₁−1)=3+v₂(h). Since 2≡3^(−h)
its order has 2-valuation three, again impossible.

But now K=P+A(q₁−2), so 4|K implies 4|P+A. Thus

    q₀+q₁ = 2mp(P+A)+2 ≡ 2 mod 8,

forcing q₀≡7 mod 8. This contradicts the even order of 2
at a binary seed. We have proved N≥1, whence H≥p for large p.

## Finishing the bound

Put u₁=(q₁+1)/[2·3^v₃(q₁+1)]. The remaining binary reciprocal
sum is O(u₁/(p q₁)) by the ratio estimate. Ternary seeds still
contribute O(1/p²). Comparing to H/(P q₀ q₁) gives

    p ≤ H ≪ P q₀ q₁ (u₁/(p q₁)+1/p²)
          ≪ B(u₁+j) ≪ B².

Thus R≫pB≫p^(3/2), proving (1) since E≍p².
In particular along any sequence with Δ=(3/4)log E+O(1),
B≍√p, N=O(1) and either u₁≫√p or j≫√p at each point.
In the first case k=O(1) and P/z_{q₁}=O(1). In the second
A=O(1) by (3). These necessary alternatives do not rule out
the endpoint.

[Local arithmetic checks](check_second_deficiency.py) and [output](second_deficiency.log)
exercise finite identities. They do not prove the asymptotic estimates.
