# Pairwise coprime exponents above the common cube

**Later result.** [ParentExclusion](ParentExclusion.md) conditionally excludes the strict shortfall for two shares tending jointly to one. The discussion below records the earlier stage.

**Proposed conditional theorem.** Under the hypotheses and unverified
geometric inputs of [CubicParents](CubicParents.md), the three exponents
e_i are pairwise coprime. In fact

    ord_y(r_i) = 2e_i,       e_i d_i ≤ 2D,       L ≤ 2D+1,

with strict inequality in the middle for every even e_i. In particular
φ(2e_1 e_2 e_3) divides D. The degree bound on L improves the earlier
3D. Neither a uniform degree bound nor a contradiction is known.

## Keeping the seed contribution

Use the notation of CubicParents and write b=b_y. First P and T are
independent over K. Otherwise adjoin T algebraically to the saturated
P-line, expose the shift of r_1 and add the independent y-line with
0,∞. Its prime is covered by that shift. This gives a saturated
product of the curve of P,T with the y-line. As x is algebraic over
K(T,y), the same surface argument as in the two-pole case of
CubicParents applies, using the pole of P for the strict canonical
height inequality. It gives x in K[y], impossible.

For a set of primes use its log radical divided by a in the limit.
Let U denote this weight for the primes dividing the values at T
of the squarefree product of degree L, and V for y³+1. Ignore the
fixed bad primes, including denominator primes. Then U≤Lλ and V≤3b.
The first set already contains y, by C(T). Write W for the weight
of their union and A,B for the respective overlaps with the seeds.
The seeds have weight one. Mark T at infinity and those L roots,
P at 0,∞,−1 and y at 0,∞ and the roots of y³+1. The three
independent pairs give, separately,

    P,T     1+(L−1)λ ≤ 1+U−A,
    P,y     1+3b ≤ 1+b+V−B,
    T,y     (L−1)λ+3b ≤ W.

Hence A≤λ and B≤b. Counting the union with the seeds gives

    3 > R ≥ 1+W−A−B ≥ 1+(L−2)λ+2b.

Since Dλ≥b≥1/2, L<2D+2. No independence of the triple was used.

## Orders and the even endpoint

For each i write f=R_i, d=d_i and e=e_i. The roots of f are simple.
Among the ed roots with multiplicity of f^e+1 the loss from repetition
is at most d−1, by f′. These roots are disjoint from the d zeros of
f, so L≥ed+1. Thus ed≤2D.

Write ζ=f(α). Its order is 2h where h divides e with odd quotient,
since ζ^e=−1. As C divides f^h+1, D≤hd. This forces e=h.
Reduction at the moving y was used to define α, so the exact order
also holds modulo y on the chosen subsequence, after discarding
exceptions for the finitely many proper divisors. The field ℚ(α)
contains a primitive 2e-th root, hence φ(2e) divides D.

If e is even and ed=2D, equality holds in the derivative count.
Every root of f′ must therefore be a root of f^e+1. There are no
real roots of the latter, so d is odd. But if 2^v exactly divides e,
then 2^v divides φ(2e) and hence D. This contradicts ed=2D with d odd.

## Short relations at α

Suppose g=gcd(e_i,e_j)>1. Put F=R_i^(e_i/g), G=R_j^(e_j/g).
Their values at α are primitive 2g-th roots and their degrees are
at most 2D/g. Below, an identity at α of degree less than D must
hold identically. Equalities of positive powers of F and G up to
sign are impossible by distinct irreducibility, as are constant
products of positive powers.

If g is even, F^(g/2) and G^(g/2) take values equal up to sign
at α since both square to −1. Both degrees are strictly below D
by the even endpoint, a contradiction.

For odd g choose 1≤k<g coprime to g with G(α)=±F(α)^k, using
the cyclic group modulo signs. If 2k<g both sides have degree
less than D. For g=3 the only other case gives opposite primitive
sixth roots in the sense of complex conjugation, so F(α)+G(α)=1.
This would hold identically, impossible on evaluating at T where
both are positive powers of primes.

For g≥5 and 2k=g+1 we have F(α)=±G(α)^2, again of degrees below
D since 4<g. Finally if 2k≥g+3 then F(α)^(g−k) G(α)=±1 and the
product has degree at most 2D(g−k+1)/g<D. This exhausts the cases.

Consequently the least common multiple of the three orders is
2e_1 e_2 e_3. The roots generate the corresponding cyclic group,
proving the stated totient divisibility.

[Lean](ParentOrders.lean) checks four numerical steps ([log](ParentOrders.log)).
An [integer check](check_parent_orders.py) exercises the odd congruence
split for 203,380 pairs through g=1001 ([log](parent_orders.log)).
These checks do not certify the full proof or its geometric inputs.
