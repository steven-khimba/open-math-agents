# Counting different run lengths in one translate

Work under the inputs of [Shift24](Shift24.md), including the
conditional reduction from the row bound to whole-seed paths.
Write L=log₂ a and J=log* a. In the fixed-support result there
we can replace its height condition by

    log₂(BD) ≤ L/J^40000.                                         (1)

Here B,D are coprime odd positive integers with B≠D, supported
on a fixed finite set S₀. As before assume the gcd of their
signed valuation differences has boundedly many distinct prime
factors. Suppose for fixed θ>0 there is an odd G|a, G≥a^θ, with
2^v D≡±B modulo G for any exponent v. Then there are uniform
η,c>0 for which

    Σ_{p∈𝓑, d_p>a^η} log₂ X_p ≥ c a.                               (2)

The notation is that of Shift24. For instance this includes
a=2^m±3^k with k prime up to m/(log* m)^40001 for sufficiently
large m. The exponent 40000 is chosen for ample slack. The
asymptotic height range exceeds L divided by any fixed iterate
of the logarithm of L. The result still requires a modular
relation and is not a proof of finiteness.

The improvement comes from imposing residue conditions on many
lengths at once. One primitive-root prime tests an index modulo
a medium prime ℓ. A second fixes the run length modulo the
complementary factor while leaving that index free modulo ℓ.

## A finite field estimate

For a prime q and a subgroup U of order ℓ with ℓ large and
ℓ²<q, at most O(ℓ^(2/3)) pairs satisfy

    X+Y=1,      X∈cU,     Y∈dU,      cd≠0 in the field.

Here is a self-contained Stepanov argument. Put b=⌊ℓ^(1/3)⌋,
a₀=b², t=⌊b²/4⌋. Use the auxiliary polynomial

    Ψ(X)=Σ λ_ijk X^(i+jℓ) (1−X)^(kℓ),
    0≤i<a₀,      0≤j,k<b.

For each 0≤s<t multiply the sth derivative by X^s(1−X)^s.
After factoring X^(jℓ)(1−X)^(kℓ) from each term, the remaining
degree is at most i+s by the product rule. At a desired point
the extracted powers equal c^(jℓ)d^(kℓ). Force the resulting
polynomial to vanish identically, using at most a₀+s linear
conditions. The total is <b⁴, so a nonzero coefficient vector
exists. Its polynomial is nonzero. Indeed divide out the least
occupied power of (1−X)^ℓ and reduce modulo (1−X)^ℓ. The
remaining block has ≤a₀b≤ℓ distinct powers X^(i+jℓ) with
exponents below q. Its first a₀b derivatives starting at order
zero at 1 give an invertible falling-factorial Vandermonde
matrix on the full block. It cannot vanish to order ℓ.
Every desired point is thus a root of multiplicity ≥t and
deg Ψ≤a₀+2bℓ, proving the bound.

## Two primitive-root primes

Set ρ=1/20, δ=1/2000. Call q eligible if 2 is primitive modulo q
and q avoids a fixed finite set containing S₀ and all primes
of the fixed nonzero coefficients used below. Let R=B/D as
above, and let T be a fixed nonzero rational which is not a
signed power of two. For every sufficiently large x and any
integers w,h₀ there are eligible q,r≤x and a prime ℓ such that

    q>x^0.9,       x^δ≤ℓ≤x^ρ,     q−1=ℓ m,     ℓ∤m,
    m | r−1,       ℓ∤r−1,
    ℓ | ord_q(2^w/R),           1−T 2^(−h₀) ≠ 0 mod q.            (3)

Here the finite exclusion list includes primes in T.

Use the second moment in [Shift24](Shift24.md#a-uniform-order-test)
with M=100. Omit primes ℓ dividing every valuation of R or every
valuation of the odd part of T. Only boundedly many are lost.
The primitive-root primes have log weight fraction >1/3 and
those lacking any remaining ℓ|q−1 have fraction ≤1/ln 100+o(1).
Among the remaining pairs discard those where 2^w/R is an
ℓ-th power, or where 2^h₀/T is an ℓ-th power. The combined
log weight is o(x) by exactly the splitting calculation of
Shift24 applied twice, reducing all valuations modulo ℓ. For
T absorb its power of 2 into h₀ and its sign into an ℓ-th
power since ℓ is odd. This argument uses a fixed support for
R and the nontrivial odd part of T. Both estimates are uniform
in the exponents. The first nonpower implies the order condition
and the second excludes equality in (3).

The number of q with ℓ²|q−1 for some such ℓ is O(x^(1−δ))
by summing x/ℓ². Discard these and q≤x^0.9. Finally if the
witness r does not exist for a given q, all eligible primes
congruent to 1 modulo m have predecessor divisible by ℓ.
For this same m there is at most one such q, since a second
candidate q'=1+mℓ' is itself eligible, forcing ℓ|ℓ'. There
are at most x^(1−δ) possible m. All these losses have log
weight o(x), proving (3).

## Why the coefficient ratio has nontrivial odd part

Use the long runs and seven suffixes of [Binary21](Binary21.md).
Choose the run maximal, with prefix cost f and input
2^(t+f)d−C₂. Here C₂ starts at 1 and at each prefix digit
g is replaced by 2^g C₂+1. If b is the suffix cost, write

    P=2^T₀ d−C,     T₀=t+f+h+b,     C+1=α2^h−γ,
    α=2^b(C₂+1),    γ>0.

Take T=γ/α. The odd parts of the seven γ are among
495, 15843, 8112063 and 16611473343. Each begins with the
binary digits 111101. If the odd part of C₂+1 were such a
number z, then C₂=(z−1)2^j'+(2^j'−1) for some j'≥1.
All four z−1 still begin with 111101. Starting at 1, each
digit g appends g−1 zeros and a one. This would require an
even step 2 after three initial ones. That is impossible:
after one valid step the value is 1 modulo 3, and all later
steps are odd since the paths have primes larger than 3.
Thus T is not a power of two.

## Translates at different lengths

Suppose (2) fails. Square the relation if its sign is negative,
which at most doubles the height and adds one exceptional prime
in the gcd condition. Keep the notation and reductions of
[Shift24](Shift24.md#insert-the-order-test-in-a-translation-count).
For sufficiently small η,c we retain ≫a bits from a fixed pair
of bounded words with one of the seven suffixes. Indeed the
fixed minimum run length required in Binary21 costs only
O(ηa)+o(a) with a fixed, possibly very large, constant. Put

    x=J^8000,       K=⌊x⁴⌋,         Y=C₃√(aηL).

Lengths h<2x cost O(ηa)+o(a) in total. For bounded h use
ordinary spacing, then use the equal-length translation bound
of Shift24 with h² translates. It applies uniformly since
x² log₂(BD)=o(L). For the rest, set j=ν₂(γ), u=T₀−j,
A_h=(C+1)/2^j. Use the same reduced exponent w=a^o(1)
(allowing zero) and modulus F as in Shift24. Translate **all**
remaining entries together to

    y=u+i w,       0≤i<K,        label (A_h/d) R^i.

Two positions with gap z<θL/4 must be equal with identical
rational labels, even if the lengths differ. In the comparison
of Shift24 use A_h and A_h' on the two sides. Both logs are at
most z+(C₁+1)ηL+O(1)+2K log₂(BD), below θL/2, by (1)
and the choice of η. Thus the congruence lifts and oddness
forces z=0. There are O_θ(Y/L) occupied y in [0,2Y].

Fix y, its common label Z, and one entry there of length h₀.
For every eligible prime p≤x exclude also primes dividing
α γ (C₂+1). The run length ≥2x implies the input is 1 mod p,
so d is a unit with 2^(t+f)d≡C₂+1. Consequently

    A_h/d ≡ 2^u (1−T 2^(−h)) mod p,
    1 = T 2^(−h) + λ_p (2^w/R)^i  in the prime field,              (4)
    λ_p = Z 2^(−y) mod p.

The denominator of Z is a unit here by the actual label.
Choose q,r,ℓ,m by (3) using h₀. In particular λ_q≠0, while
λ_r may vanish. Partition i by residue modulo r−1. Within one
class (4) at r determines 2^(−h) and therefore h modulo r−1.
In particular h and i are now both fixed modulo m. At q the
two terms in (4) lie in fixed nonzero cosets of the subgroup
of order ℓ since q−1=mℓ. Also ℓ²<q. The finite field estimate
gives O(ℓ^(2/3)) possible ordered pairs. The second coordinate
determines i modulo ℓ because ℓ divides the order of 2^w/R.
By ℓ∤r−1 and K≫x², at most

    O((r−1) ℓ^(2/3) (1+K/((r−1)ℓ))) = O(K/ℓ^(1/3))

indices are possible at y. For each i, u is fixed and hence
there are O(J) entries by [Binary19](Binary19.md#shorter-runs-and-multiplicities-at-a-common-t).
Count all translates, divide by K and multiply by the log
bound Y. The total log at lengths ≥2x is

    O_θ((Y²/L) J x^(−δ/3)) = O_θ(ηa J^(−1/3)).

This contradicts retention after choosing η,c sufficiently small.
The proof gives a uniform result for (1) but does not establish
the necessary modular relation for arbitrary a.

## The common exponent is what matters

The same result with (1) holds if the number of distinct primes
dividing

    g=gcd(v, {ν_p(R) : p∈S₀})

is bounded. This replaces the restriction on the valuations
alone. In particular k in the opening example can be **any**
positive integer in range coprime to m.

For the proof use v after squaring if needed, which adds at
most the prime 2. Reduce v modulo the lcm of ord_F(2) and
the positive gcd of the valuations of R, rather than modulo
ord_F(2) alone. This is still a^o(1) since the valuation gcd
is O(L). The resulting w has the same common prime divisors
with the valuations as v. In both order tests, namely (3) and
the equal-length test from Shift24, omit only ℓ dividing g.
Indeed in the Kummer radicand with exponents reduced modulo ℓ,

    2^(w mod ℓ) ∏_{p∈S₀} p^((−ν_p(R)) mod ℓ),

some exponent is nonzero for every remaining ℓ, possibly at 2.
This suffices for the degree and discriminant calculations.

Even a fixed bound A on Σ_{ℓ|g, ℓ prime} 1/ℓ suffices if 40000
in (1) is replaced by a constant depending on A. To check this,
use δ=ρ exp(−A−6) and x=J^(4/δ), and take the new exponent
20/δ. In both prime selections the sum of 1/(ℓ−1) left in
[x^δ,x^ρ] is ≥6−o(1) and bounded above in terms of A, since
the difference between 1/ℓ and 1/(ℓ−1) sums to o(1) here.
In the equal-length test the additional excluded divisors of
an integer ≤x³ cost o(1) too. The first and second moments of
DenseDivisibility hold with the actual remaining sum as mean
up to o(1), so Chebyshev gives at most 1/6+o(1) for the missed
weight. The rest is unchanged since K log₂(BD)=o(L) and
J x^(−δ/3)=J^(−1/3).

[Finite checks](check_cross_lengths25.py) verify the seven
binary prefixes, witness uniqueness in a small range, and
the count from the coset intersection in 1,457 residue classes
([log](cross_lengths25.log)). They test the algebra only.
The prime-distribution argument and the geometric reduction
are written deductions and require further review.
