# Three bounded heads outside fixed prime bases

Fix a finite set S of odd primes and a bound H. There are only
finitely many unitary perfect numbers such that, after removing
the full powers on S, the remaining odd powers can be partitioned
into at most three pure paths with each starting value at most H.
Steps are X′=2^u X−1 with u≥1. All exponents are unrestricted.

This combines the two new finite residue calculations for
[small](ThreeSmallPower.md) and [large](ThreeLargePower.md) Fermat
factors with the argument of [FixedPowerArms](FixedPowerArms.md).
The prime-vertex precedent is the [three-root theorem](../erdos1052-research/research/erdos1052/erdos1052-three-moving-pure-roots.md).

## Reduction to three growing tops

Suppose an infinite sequence exists. After extraction a=ν₂(n) tends
to infinity, since at fixed a the number of odd rows is at most
a+1 and the least remaining row at each abundance target is bounded
as in FixedPowerArms. Fix the heads and the bases present from S.
There must be three paths by [ThreeArms](ThreeArms.md). Any bounded
top would put an entire path in a fixed finite collection and again
reduce to two paths.

The exponent argument in ThreeArms works without change. Only the
tops and S can receive from 2^a+1, so it has at most |S|+3 distinct
prime factors. Thus for any fixed odd prime r the valuation ν_r(a)
is bounded by |S|+4 by the nested layers there, and ν_r(2^a+1)
is bounded by lifting. Each base in S can also receive from the
three fixed heads and from the other powers on S. If T is the
maximum exponent on S (or one), the latter contributions are each
at most a fixed constant plus log₂ T by lifting. This bounds T.
Fix the resulting exceptional rows. Each top base must tend to
infinity, since a fixed top base can receive only from these fixed
rows, the heads and the binary row, all to bounded valuation.

Cancel all internal payments. With J the product of exceptional rows
and H₀ the product of odd successor parts of the heads and exceptional
rows, we obtain

    (2^a+1) H₀ = J P₁P₂P₃.

Since the three growing top bases eventually avoid H₀, we have
D=J/H₀ an odd positive integer and D P₁P₂P₃=2^a+1.

## The binary index

If D=1, odd a would force a top base 3. For even a the product of
the tops is 2 modulo 3. A top 2 modulo 3 has predecessor divisible
by 3 and final cost one, since every seed base is 1 modulo 4.
That predecessor grows and so is an odd power of 3 by Section 2
of FixedPowerArms. The top is 5 modulo 8, impossible if 4 divides
a since the seed bases would be 1 modulo 8. Otherwise 5 divides
the seed, also impossible.

If D>1 write a=bm with b a power of two and m odd. A prime of D
fixes b since its order for 2 has 2-part 2b. If m is composite on
a subsequence, take its least prime divisor l and d=m/l. Both
2^(bd)+1 and the complementary quotient grow. A shared prime
must be l and its order divides both 2bd and l−1. Since all prime
factors of d are at least l, this forces l to divide 2^b+1, so it
is bounded. Hence neither factor shares a growing top base with
the other. Each must contain a top, so one contains exactly one.

If the singleton is in the first factor, E P=2^(bd)+1 with E|D,
excluded by the one-root observation in FixedPowerArms.
If the singleton is in the quotient, the first factor contains
two tops. The two-top argument of FixedPowerArms applies directly
to that factor: its index bd tends to infinity, its fixed multiplier
divides D, and 2^(bd)+1 divides 2^a+1. In particular any prime
supplied by the smaller binary factor is excluded from all internal
rows, which is the only external supply condition used in the b=1
case there. The residue tests use only the two paths and the factor
identity. Pass to a fixed divisor of D in both cases.

Thus m is eventually prime. Every top base has order 2bm for 2,
since order 2b would bound it. Reducing the equation modulo m gives
D≡2^b+1 modulo m, hence D=2^b+1. If b=1 the three tops have product
3 modulo 4, so one is 3 modulo 4. Such a top is 3 modulo 8, since
a prime 7 modulo 8 has odd order for 2 and cannot divide the seed.
The final cost is two. Its growing predecessor is 2 modulo 3 because
3 already comes from the binary row and the top is nonzero modulo 3.
The next reverse vertex must be divisible by 3, again impossible.

For b=2,4,8,16,32,64 the small certificate bounds one total cost by
247 once m>43. For b≥128 the large certificate bounds one by 7b+2300.
Both contradict the three growing tops with fixed heads. This proves
the assertion. The residue searches are computer-assisted, and the
reduction has not been formalised.
