# The ramified case at three, at every level

Take x>1 odd with x≡−1 modulo 3. For n=3^j, j≥1, set

    C=(x^(2n/3)−x^(n/3)+1)/3.

The factor 3 removed here occurs exactly once by lifting.
For each prime q of C, −x has order n modulo q by cyclotomic
factorisation in characteristic prime to n. Define a_q modulo n by

    (−x)^a_q ≡ 2^((q−1)/n) mod q.

Then

    Σ_{q|C} ν_q(C) a_q ≡ (n/3) ((x+1)/3) mod n.                (1)

Consequently if x≡2 or 5 modulo 9, every level has a prime q
with 3 dividing ord_q(2). From level two onwards such a prime
cannot be Mersenne. Indeed a Mersenne prime with that order
divisibility can only be 7, and 9 does not divide 7−1.

This covers a case excluded from [EisensteinOutput](EisensteinOutput.md).
It does not assert that the full 3-part of q−1 occurs in ord_q(2).

## A local character

Take compatible primitive roots ζ=ζ_n with ζ_n³=ζ_{n/3} for j≥2.
Let λ=1−ζ, K_j=ℚ(ζ), O_j the integers in the completion at the
unique prime over 3, and v(3)=1. Thus v(λ)=1/e with e=2n/3.
Use [Hilbert reciprocity in power-residue form, Benois §1 (4)](https://www.math.u-bordeaux.fr/~dbenoua/Documents/vostokov-volume.pdf#page=3).
There is a continuous local character χ_j on the 3-adic units whose
value at a global integer u prime to 3 and congruent to 1 modulo 2
is the n-th power residue symbol (2/(u))_n. Indeed at primes over
2 such u is an n-th power by Hensel, and at other primes away from
3 the product formula gives exactly the indicated ideal symbol,
with the inverse local factor at 3. The indicated global elements
are dense by the Chinese remainder theorem. The character satisfies
χ_j(σ_t u)=χ_j(u)^t for σ_t ζ=ζ^t, by permuting the prime ideals.

On units of the preceding field this character is χ_{j−1}, using
the compatible roots. To check on the dense set, a prime away from
2 and 3 of norm Q either splits into three equal factors or is
inert. In the split case the three symbols multiply to the lower
one by cubing. In the inert case the higher exponent (Q³−1)/n
is the lower exponent (Q−1)/(n/3) times (Q²+Q+1)/3, which is 1
modulo n/3 since Q≡1 mod n/3. This proves the restriction.

## Vanishing on 1+3O_j

For v(y)>1/2 define the additive character F_j(y)=χ_j(exp y),
writing its values additively in ℚ/ℤ with ζ_n identified with 1/n.
The exponential and logarithm are inverse on this range. At level
one χ₁ is trivial on 1+3O₁ by [Eisenstein reciprocity](https://people.math.carleton.ca/~williams/papers/pdf/142.pdf#page=1):
global representatives congruent to 1 modulo 3 and 2 are primary
and have symbol one.

For j≥2 use induction. Let β=1−ζ₃ and y=β(ζ−1), so v(y)>1/2.
The automorphisms σ_t with t≡1 modulo 3 have sum of exponents
congruent to n/3 modulo n (sum the progression 1+3k).
The trace of ζ to K₁ is zero by the geometric sum. Consequently

    (n/3) F_j(y) = F_j(−(n/3)β) = 0

by restriction and the level one vanishing. Taking t=1+n/3 now
gives

    0 = F_j((σ_t−1)y) = F_j(−β²ζ) = F_j(3ζ₃ζ).

Here β²=−3ζ₃. All primitive powers of ζ are conjugate to ζ₃ζ,
so F_j vanishes on 3 times each of them. For the other powers
use restriction and induction. They span O_j over ℤ₃, proving
the assertion by continuity.

## Descent of the last nonzero term

Write L_j=3/λ. For j≥2 this has valuation above 1/2. For j≥3
we prove F_j(L_j)=F_{j−1}(L_{j−1}). Work modulo 3O_j inside
the additive domain. All character values here are killed by
three. In particular F_j is unchanged under σ₄, and changes sign
under conjugation.

Put Z=3/λ^5 and Y=3/λ². These are in the domain since e≥18.
Using σ₄(λ)/λ=4−6λ+4λ²−λ³ we have

    (σ₄−1)Z ≡ 3/λ³ − 3/λ² mod 3O_j.

Indeed modulo λ^5 the inverse fifth power of the displayed ratio
is 1+λ²−λ³, since the quadratic binomial coefficient 15 vanishes
in characteristic three in that quotient. Conjugation sends
Y to (1−λ)²Y, so −F_j(Y)=F_j(Y)−2F_j(L_j). Therefore
F_j(3/λ³)=F_j(Y)=F_j(L_j). Finally 1−ζ³=λ³+3λ−3λ², giving
L_{j−1}≡3/λ³ modulo 3O_j. Restriction proves descent.

## Evaluating the character

Take u=(x+ζ)/(ζ−1)=1−((x+1)/3)L_j. This is integral, 1 modulo
2 and a unit at 3. Its norm is C. For j≥2 the logarithm of u
is congruent to −((x+1)/3)L_j modulo 3O_j, since v(L_j)≥5/6
and every term of degree k≥2 has valuation at least 5k/6−ν₃(k)≥1.
Thus it suffices to evaluate x=5 at level two. The norm is the
prime 5167 and 2^574≡124≡(−5)^6 modulo 5167. This gives
χ₂(u)=ζ₉^6, as required for (x+1)/3=2.

At level one the value depends only on x modulo 9 by vanishing
on 1+3O₁. For x=5 the norm is 7 and 2²≡(−5)² mod 7.
For x=11 the norm is 37 and 2^12≡−11 mod 37. For x≡−1 mod 9
the element u is itself 1 modulo 3. These give (1) at level one.
At each level the ideal symbol reads precisely the left side of
(1) since the unique prime ideal above q dividing u has ζ reducing
to −x and residue degree one.

## Simultaneous application to unitary perfect numbers

For odd nonseed bases p with odd e_p and p≡2 or 5 modulo 9, take
J_p=ν₃(e_p). Each of the J_p cyclotomic factors Φ_{2·3^j}(p)
produces a witness. In the notation of [PrimeExponentCost](PrimeExponentCost.md),

    Z W ≥ 3^max(0, Σ_p J_p − 1).

All non-Mersenne witnesses cost at least three by convexity.
Only 7 can avoid this, and only if simple in R, when it can occur
once. A repeated 7 of exponent f≥2 has oddpart(7^f+1)≥3^f
by using (7^f+1)/2 for even f and (7^f+1)/8 for odd f≥3.
These selections are disjoint from the r=5 factors in
[EisensteinOutput](EisensteinOutput.md), and the corresponding
exponents of three in the two bounds can be added. In the combined
count charge a repeated 7 or 31 by the stronger estimate for all its
copies, and allow at most one simple recipient of each kind.

The inputs x≡−1 modulo 9 give zero in (1). The argument gives no
uniform control of the sizes of the witnesses. The local proof
has not been independently reviewed or formalised.
[Finite checks](check_ternary_symbol.py) and [output](ternary_symbol.log).

## Why the same symbol stops at the other congruences

For any odd prime r and n=r^j use the same local setup with r
in place of 3, still taking power residues of 2. At every level
χ_j is trivial on 1+rO_j. Here are the details of the adjustment.
The exponential domain is v_r(y)>1/(r−1), with v_r(r)=1.
Restriction is unchanged since for Q≡1 mod n/r,

    (1+Q+...+Q^(r−1))/r ≡ 1 mod n/r

by binomial expansion for odd r. The level-one Eisenstein argument
works since divisibility by r implies divisibility by (1−ζ_r)².
Take β=r/(1−ζ_r), y=β(ζ−1) at j≥2. The trace argument works
since v_r(β)=(r−2)/(r−1) and the sum of 1+rk over 0≤k<n/r
is n/r modulo n. Now (σ_{1+n/r}−1)y=−rζ, proving vanishing on
all rO_j by the same induction.

If x≡1 modulo r, the element (x+ζ)/(1+ζ) is in 1+rO_j, is
1 modulo 2 and differs from x+ζ by a global unit factor. Hence
the sum of local exponents for Φ_{2n}(x) is zero modulo n.
For x≡−1 modulo r and r≥5, write L=r/(1−ζ).
Its valuation is at least 3/4, so the log of (x+ζ)/(ζ−1)
equals −((x+1)/r)L modulo rO_j. Indeed terms of degree k≥2
have valuation at least 3k/4−ν_r(k)≥1.
But σ₂ L=L/(1+ζ)≡L/2 modulo rO_j. Thus on the additive
domain 2F_j(L)=F_j(L)/2, with division interpreted in the
r-primary group. This forces F_j(L)=0 for r≥5.
The sum for Φ_{2n}(x)/r is therefore zero as well.

This is a cancellation statement about the product symbol.
Individual prime factors can still have nontrivial symbols.
For r=3 the same comparison allows an element of order three,
exactly the case detected by (1).

A separate [PARI/GP check](check_ternary_levels.gp) verified
251 ternary products through level four ([log](ternary_levels.log)).
The size cutoffs in both implementations leave level five untested.
