# A summable exception for all prefixes of the reverse simple chain

Let n be unitary perfect, e_q=ν_q(n) and a=e₂. Use natural logs.
Each odd p with e_p=1 has a unique supplier since ∏(q^e_q+1)=2n.
Starting at such p=p₀, trace the successive suppliers for as long
as they are simple odd primes. Thus

    p_i=m_i p_{i−1}−1,     m_i≥2,      M_j=m₁⋯m_j.

These primes increase strictly, so the chain eventually ends at
a prime supplied by 2 or by a repeated odd prime.

**Unconditional estimate.** There is an absolute K such that,
apart from a set of initial p≥T of reciprocal sum O(1/log log T),
every prefix of every such chain satisfies, with h=log p, L=log h,

    M_j > L^(−4) (h/(K j L²))^j        (1≤j≤h/(2K L²)).           (1)

One may additionally require m₁>h/L² when a first step exists.
In particular, for j≤h^θ with θ<1 fixed, the geometric mean of
the multipliers is at least h^(1−θ−o(1)). The endpoint obeys
p_j≥(p−1)M_j, since Σ_(i≥1) 1/M_i≤1.

If the starting p instead has immediate supplier q equal to 2
or a repeated odd prime, one may require outside the same type
of summable loss that

    q^e_q > p²/h⁴,                                                 (2)
    q>exp(h/(10L))   or   ω_odd(e_q)>exp(h/(10L)).                 (3)

Here ω_odd counts distinct odd prime factors. In particular (3)
also holds for binary seeds, with no condition that their other
suppliers or recipients have any fixed shape. Unlike the
[direct return test](DirectOrderCost.md), the supplier need
not divide p+1.

The estimates control the **starting** abundance. They do not
charge 1/p when a rare exceptional step occurs later at a
much larger prime. Large jumps and large source exponents
remain possible, so the full abundance tail is not bounded by
a function tending to zero here.

## A sieve with growing dimension

Work on X≤p<2X, writing h=log X and L=log h temporarily.
For a fixed prefix of j multipliers put r=j+1. The r linear
forms in p are

    P_i(p)=M_i p−b_i,       M₀=1,      b₀=0,
    b_i=m_i b_{i−1}+1,      b_i/M_i=Σ_(s≤i, s≥1) 1/M_s.

Their rational roots are distinct and in [0,1). Restrict to
j≤h/L² and M_j≤h^j. Then

    Δ=∏_i M_i ∏_(i<k) (M_i b_k−M_k b_i)

is nonzero and log Δ≪r³ L. At primes ℓ>h^6 not dividing Δ the
forms exclude r distinct classes. Sieve only at these primes
through y=exp(h/(100r)). For large X the number of p for which
every form is prime is at most

    O(X (C r L/h)^r + X^(3/4)),                                    (4)

with absolute constants. Indeed all target primes are ≥X.
Use the [quadratic Selberg sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
with squarefree supports d≤z=X^(1/8) on the admitted primes.
The unrestricted denominator has factors 1+r/(ℓ−r).
With the corresponding product probability the expected log d
is at most r Σ_(ℓ≤y) log ℓ/ℓ ≤ h/100+O(r), below half log z.
At least half the denominator survives truncation. For clarity,
the quadratic-form weights satisfy

    |λ_d|≤∏_(ℓ|d)(1−r/ℓ)^(−1)≤d

by factoring the local weight out of the denominator sum over
multiples of d. Each remainder for [d,e] is bounded by the
number of forbidden classes there, at most [d,e]≤de. Thus
the total error is O(z⁶). The reciprocal denominator is at most
twice the product of 1−r/ℓ. Use 1−r/ℓ≤(1−1/ℓ)^r and Mertens
between h⁶ and y. Omitting divisors of Δ costs at most
exp(O(r log Δ/h⁶))=O(1). This proves (4).

## Paying for the multiplier tuples

For B≤h^j, the number of ordered positive integer tuples with
product ≤B is at most

    B^(1+1/L) ζ(1+1/L)^j ≤ B (C₀ L)^j,

since log B≤jL. Take B=L^(−4)(h/(K₀ j L²))^j, interpreting
B<1 as an empty collection. Applying (4) and dividing by X,
the main term for violating this threshold at depth j is at most

    O((j+1)/(h L³) · (C₁/K₀)^j).

Choose K₀>2C₁. Over all j≤h/L² the total number of tuples
considered is X^o(1), so the errors are negligible. Thus the
cost per band is O(1/(h L³)). Replacing h by log p in the
threshold and range is harmless on increasing K to 2K₀.
For m₁≤2h/L² separately, the two-prime sieve in
[WindowLoss](WindowLoss.md#large-factors-of-a-shifted-prime)
applied on p in [X,2X) bounds each count by
O(X m₁/(φ(m₁)h²)+√X). Summing uses
Σ_(m≤u) m/φ(m)≪u, giving reciprocal cost O(1/(hL²)).
Summation over X=T·2^i yields the asserted loss.

## Small repeated suppliers

For (2), a violating q satisfies q≤2X/h², and each q has just
one power q^e_q in n. Its successor has at most three prime
factors ≥X, so the loss is O(1/h²) per band.

For (3) let z=exp(h/L), and count p with q≤z^(1/8) and
ω_odd(e_q)≤z^(1/8). Set d=ord_p(q)/2; then d divides e_q
and p−1. For d≤X^(1/4) the product of q^i+1 for i≤X^(1/4)
has O(X^(1/2)) distinct prime factors ≥X per q. If d has
a prime factor ℓ>z, then p≡1 modulo ℓ for one of at most
z^(1/4) possible primes over all such q. This costs at most
z^(1/4)(X/z+1) candidates.

Otherwise p−1 has a z-smooth divisor D between X^(1/4)
and X^(1/4) z, by multiplying prime factors of d until the
lower threshold is reached. This is now a **single** smooth
divisor test on p−1, independent of every supplier. The count
is at most

    3X Σ_(D≥X^(1/4), D smooth) 1/D
       ≤ 3X exp(−L log L/4 + O(L)).

Indeed use s=log L/log z and the Euler product for the sum
of D^(s−1) over z-smooth D. Its log is O(L) by the convexity
bound ℓ^s−1≤(L−1)log ℓ/log z for primes ℓ≤z and Mertens.
Thus the total loss for (3) is O(1/h³) per band, allowing
the slack from 1/8 to 1/10 when passing back to log p.

Since each odd prime-power row with exponent at least two
contributes at most its reciprocal to log abundance, the
contribution of these rows above T is O(T^(−1/2)) by splitting
bases at √T. The three exceptional estimates therefore apply
to the entire remaining abundance above T, with no size bound
on n. The sieve calculations are written arguments only.

**Local checks.** For all 5,460 tuples of lengths one through
six with entries in {2,4,6,8}, evaluation from p=37 agreed with
the affine formula and endpoint bound. The distinct-residue
test passed in all 20,440 cases with ℓ in {11,13,17,19,23,29,31}
not dividing Δ. This does not check the asymptotic sieve.
