# A rigidity lemma for a sparse polynomial at a seed prime

All logs are binary. Fix b≥2. Work along any sequence with a→∞,
Δ≥1 integral, D=a/Δ, log(2Δ)=o(D). Let

    H(x)=1+2^a x^Δ,       G(x)=∑ c_i 2^u_i x^i ∈ ℤ[x],

where the sum has at most b nonzero terms at distinct indices
0≤i≤N=deg G, includes 0 and N, and N=O(Δ). The coefficients c_i
are nonzero signed integers and u_i are nonnegative integers. Assume

    1+log(2Δ)+max_i (log |c_i| + |u_i−Di|) ≤ B=o(D),
    G(1)=P=p^e,     M=p^f | H(1),     1≤f≤e,     ΔB=o(log M)

for an odd prime p. The parameters including p may vary.

Assume G primitive. This is harmless for applications. The content
is odd, divides P and all the c_i, and has log at most B. Divide
G by this content and M by its gcd with the content. The new M
still satisfies the size requirement.

**Result.** Eventually G=K^ℓ Q, with K an irreducible integer
factor of H, K(0)=1 and 1≤ℓ≤b−1. For g=deg K there is an integer
r dividing Δ such that

    K ∈ ℤ[x^r],        r ≤ g ≤ C_b r,        deg Q = o(r).

Consequently the number of terms in G is the product of the
numbers of terms in K^ℓ and Q. If Q is constant, it equals 1.
For at most five terms the only possible exception to G=K^ℓ
is **four terms, the product of two binomials**. In that case
if G(0)>0 then all four coefficients are positive.

When G=K^ℓ we have G(0)=1, leading coefficient 2^(DN), and

    F(y)=G(2^(−D)y)

is monic, reciprocal and positive for all real y≥0. Each nonzero
coefficient of F has absolute value ≥1 and in fact at least the
odd part of |c_i|.

This version does not use abc. It combines the two resultants of
[SeedTrinomial](SeedTrinomial.md) with a root-of-unity argument
from [FixedBranching](FixedBranching.md#what-a-common-zero-forces).
An optional last section treats all fixed term counts using abc.

## Two short products

We have N≥1, since otherwise log P≤B. At 1, each term dominates
all lower terms by a factor tending to infinity because B=o(D)
and b is fixed. In particular log P=DN+O(B).

At ρ=2^(−D)ζ with ζ^Δ=−1 the nonzero terms of G have size at
most 2^B. This also holds with 2^O_b(B) in place of 2^B for
Θ^j G, where Θ=x d/dx and 0≤j≤b. If R divides H in ℤ[x] and T
is any of these polynomials nonvanishing at the roots of R, then

    log gcd(|R(1)|, |T(1)|) ≪_b (deg R) B.                     (1)

Indeed R(1) is odd, and the gcd divides Res(R,T). The latter
equals the product of T over those roots times a signed power of
two since the leading coefficient of R divides 2^a. Multiply
the product instead by 2^ceil(B deg R). Each monomial after
expansion is an algebraic integer since its remaining exponent
of 2 is nonnegative rational. The scaled product is rational by
symmetry, hence a nonzero integer, and has the claimed log bound.

Take K the primitive gcd of H and G, normalised at zero to 1.
Apply (1) to R=H/K, T=G. The assumption on M forces K nonconstant.
For any nonconstant integer factor L of H with L(0)=1,

    L(1)>0,     log L(1)=D deg L + O(Δ 2^(−D)),

by the common root radius and absence of positive roots. Thus
K(1) divides P and is at least 2^(D−o(1)). In fact K is irreducible.
Two nonconstant integer factors of K normalised at zero would
have positive p-power values with gcd at least 2^(D−o(1)).
That odd gcd divides H'(1)=2^a Δ by the product rule, impossible
since log Δ=o(D).

Let ℓ be the multiplicity of K in G and put G=K^ℓ Q in ℤ[x].
At any K-root ρ the multiplicity is exactly ℓ by irreducibility.
It is less than b, since simultaneous vanishing of the first b
Euler derivatives starting at order 0 would give a Vandermonde
system on the distinct exponents with nonzero unknowns c_i 2^u_i ρ^i.
Take T=Θ^ℓ G, which does not vanish at those roots. The integer
gcd(K(1),Q(1)) divides T(1) by the product rule.
In each term either Q or at least one of the ℓ copies of K is
undifferentiated. Since K(1) and Q(1) are both powers of p,

    D min(g,N−ℓg) − O(B) ≤ log gcd(K(1),Q(1)) ≪_b g B

by (1) with R=K. Hence deg Q=N−ℓg=o(g). When Q is constant it
must be 1 by primitivity and positivity.

## Grouping the exponents

Fix a root ρ=2^(−D)ζ of K. Let J be 8 times the product of the
odd primes ≤b. Set

    r = lcm(denominator(2D), ord(ζ)/gcd(ord(ζ),J)).

Then r divides Δ since ord(ζ) divides 2Δ and J is even. Moreover
ρ^r belongs to ℚ(ζ_J), for ζ_J a primitive J-th root, since
2Dr is integral and √2 belongs to that field. Thus g≤φ(J)r.

In a minimal vanishing subsum of G(ρ), divide through by one
term. Every ratio now contains a rational coefficient times
2^(−D(i−j)) ζ^(i−j). Necessarily 2D(i−j) is integral and
ζ^(i−j) has order dividing J. Here are the details.

* Over the field of all roots of unity the degree of 2^(1/Δ)
  is Δ/gcd(2,Δ). Its extension is Galois, with automorphisms
  acting by a cyclic group of root-of-unity multipliers. If the
  degree is f then 2^(f/Δ) lies in the cyclotomic field. A rational
  power of 2 there has reduced denominator at most two, since
  otherwise it generates a real non-Galois field by Eisenstein,
  whereas subfields of finite abelian extensions are Galois.
  Conversely √2 is cyclotomic. Grouping by the basis powers shows
  that only the residue class of the constant ratio occurs.
* Coefficients are now in ℚ(ζ₈). Take the lcm of 8 and the phase
  orders of the ratios. For each odd prime l whose square divides
  this lcm, or l=2 if 16 divides it, lowering the conductor by l
  gives a cyclotomic extension of degree l. Grouping by powers of
  a primitive l-primary root forces just the zero class by
  minimality, contradicting the lcm. For an odd prime l occurring
  just once the degree is l−1, and the sole relation among the
  l powers is their sum. Thus all l groups occur, requiring l≤b,
  or just the zero group occurs, again contradicting the lcm.

So each minimal subsum lies in a single exponent class modulo r.
Partitioning all terms into such subsums shows that each class
polynomial vanishes at ρ, and hence at every K-root by
irreducibility. Multiplying any K-root by any r-th root of unity
therefore preserves both G=0 and H=0. As K is their gcd and H
is separable, K belongs to ℤ[x^r]. This proves the claimed degree
bounds and deg Q=o(r).

For large parameters, multiplying K^ℓ by Q gives no coincident
terms since deg Q<r. If both are nonconstant they each have at
least two terms by nonzero constant coefficients. For b≤5 they
must both be binomials. Both coefficients of K^ℓ are positive
by the absence of a positive root. Those of Q are positive when
G(0)>0, since G has positive leading coefficient.

## Normalisation

When Q=1 the roots of F are on the unit circle, with no positive root.
The constant is 1 and the leading coefficient is positive of
absolute value 1 by the product of the root moduli. Conjugation
gives reciprocity. Every coefficient is an algebraic integer as
a symmetric polynomial in roots of unity. Writing a nonzero one
as an odd integer times 2^r, with r rational, gives r≥0 by raising
to the denominator and using integrality. This proves the final
coefficient assertion.

## An optional consequence of rational abc

With [rational abc](Height.md#input-and-scope) one can exclude
nonconstant Q for every fixed b. Take a largest gap
i<j between successive indices, so j−i≥N/(b−1). Write

    P = 2^v A + C

with C the sum up to i and v the least u_r for r≥j. Then A>0,
C≠0 and

    log |C|≤Di+O(B),       log A≤D(N−j)+O(B).

Use abc on the three terms, putting the negative term on the other
side if needed. The common gcd d divides A since P is odd. After
division the radical is at most 2p (A/d) |C|. The largest term
is at least P/d, so multiplying the resulting power inequality by
d^(1−η) gives

    (1−η)log P ≤ log p + D(N−j+i) + O(B) + O_η(1).

Taking η=1/(2b) shows log p ≫_b DN and e=O_b(1).

Since log p ≫_b DN, (1) applied to T=Θ^ℓ G rules out p dividing
Q(1). Thus Q(1)=1 and log P=ℓDg+o(1) forces N=ℓg. Hence Q=1.

## Checks

[Exact tests](check_sparse_seed.py) exercise 263 sparse irreducible
factors of binomials, including 160 with nonintegral D. They verify
the grouping modulus, coefficient bounds, product term counts,
and 1,086 Euler derivative resultants, including 597 with repeated
factors. These tests are algebraic. They do not assume that every
example satisfies the prime-power and asymptotic hypotheses.
A content check uses 5(1−4x+8x²) at x=1, giving 25. The primitive
factor divides 1+64x⁴, and its normalised middle coefficient is
−√2. In particular normalised coefficients need not be rational.
[Transcript](sparse_seed.log). [Local Lean checks](TwoFreeTree.lean)
include the distinct exponent sums, term count and a numerical
inequality for the optional abc argument.
