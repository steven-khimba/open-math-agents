# A bounded number of active heads bounds the divisor count

Use the maximal odd chains of [Core39](Core39.md), following
[lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
Assume the base-two Artin density and rational abc inputs of
[Mass39](Mass39.md) and [ArtinForest](ArtinForest.md), the truncated
Vojta and finite-cover inputs of [PrefixTorus](PrefixTorus.md)
and their written geometric applications in [Spine33](Spine33.md),
[SpineFields](SpineFields.md) and [One39](One39.md). The geometric
steps remain conditional and have not been formally verified.
Use binary logs. Let n be unitary perfect, a=ν₂(n), u the odd part
of a, and b the number of active heads, those x for which (x+1)/2
is composite with an odd factor.

**For every fixed B, if b≤B then τ(u)=O_B(1).** There is no
upper bound assumed on n/8^a. This extends the bounded-count
consequence of [Levels46](Levels46.md) to arbitrary size under
the indicated inputs. It does not exclude bounded divisor counts.
The later [comparable-scale arguments](#refinement-for-comparable-scales)
propose the stronger count b≥j+2 for any fixed j distinct eligible
indices tending to infinity, without the separation needed below.
They are independent of the proof of the divisor bound.

More precisely, suppose a tends to infinity and b≤B. If
d₁,...,d_j divide a with a/d_i odd, d₁→∞ and every successive
ratio d_(i+1)/d_i tends to infinity, then eventually

    b ≥ j+2.                                                       (1)

Here j is fixed. The last two paths use the computer-assisted
gap of [Core40](Core40.md). In particular pass to a subsequence
where u is a fixed integer times a product of l moving primes,
each tending to infinity and counted with multiplicity, and the
power of two in a is either fixed or tends to infinity. Such a
subsequence exists by the divisor bound. Taking the power of
two times successive partial products, including the empty
product if that power tends to infinity, gives

    l + 1_{ν₂(a)→∞} ≤ b−2.

## A seed of comparable size on every diverging scale

Write Y_d=2^d+1. For d dividing a with a/d odd, Y_d divides
Y_a. Every prime dividing Y_a is a chain end base. A block
with a follower already gets its entire power from that
follower, so cannot also receive a binary copy.

Recall the companion paths. From a chain ending at p^e draw
an arrow to the chain headed by 2p−1 if present, necessarily
with e≥2 by maximality. Each chain has at most one neighbour
in either direction. A path starts at an active or a Mersenne
head. Cycles and companions on paths starting at Mersenne
heads have bounded total size by [Core39](Core39.md). The
log of the gcd of Y_d with the product of all ends on chains
headed by Mersenne primes is o(d) uniformly by Mass39. Finally
log rad Y_d=d−o(d) by rational abc. Thus the distinct prime
divisors of Y_d on active paths have total log d−o(d).

On each active path meeting this support take the first such
base p in arrow order. The sum of log bases on its entire suffix,
including p, is O(1+log p). Indeed the nonterminal bases decrease
geometrically in log every two steps outside a bounded tail, by
[Spine33 (3)](Spine33.md#paths-and-their-total-size). Each end
strictly after p has log bounded by a constant times the log of
the preceding base, since its head is twice that base minus one
and the Artin length estimate gives log end ≪ log head.
The estimate uses only log p at the first position, even when
its full exponent is unbounded. Hence for all sufficiently large
eligible d there is a position on one of the b active paths with

    p | Y_d,               c_B d ≤ log p ≤ d+1                    (2)

for a constant c_B>0.

## A suffix starting at such a position is short

For any fixed c>0, uniformly for p satisfying (2) with c in
place of c_B, the remaining number of arrows is bounded in
terms of c alone. The terminal prime has log comparable to d.
Here the dependence on the Artin and geometric inputs is implicit.

To justify both assertions, pass along any putative countersequence
to a nonprincipal ultrafilter with scale d. Index the suffix bases
p₀=p,p₁,... with end powers p_i^e_i. For i≥1 we have

    p_i^e_i = 1+2^k_i (p_(i−1)−1),          k_i≥1.                (3)

Every term from index 1 onwards has log O(d) by the suffix bound.
The exponent e₀ is not used. All bases at fixed positions present
on the ultrafilter have positive limiting log divided by d.
Indeed if j≥1 were the first exception, W=p_j^e_j would have
positive log rate by (3) and negligible log radical. As in
[One39](One39.md#no-drop-to-a-negligible-base-at-fixed-depth),
it is independent of the finitely many dyadic powers through j
and 2^d modulo the small-height field, by its prime support.
Use a multiplicative basis of those dyadic powers and W as
torus coordinates. For the logarithmic derivative in W,

    D p₀ = (W/2^k_j) ∏_{i=1}^{j−1} (e_i p_i^(e_i−1)/2^k_i)

is a unit at p₀, since every intervening exponent is fixed.
But DY_d=0 and p₀ divides Y_d. This contradicts the large-prime
test of SpineFields with zero initial count, exactly as in One39.
In particular the argument uses Y_d, not the possibly much larger
Y_a.

If every fixed depth exists, the positive base rates tend to zero
by Spine33 (3). All exponents at indices i≥1 are fixed and at
least two. The [infinite path test](Spine33.md#the-top-of-each-infinite-path-is-transcendental-over-k)
applied starting at index 1 shows p₁ transcendental over the
small-radical field K. Hence p₀ is transcendental as well by
(3), and so is each p_i. Choose a fixed depth l with twice
its rate below the rate of p₀. Differentiating in log p_l
over K now gives the unit

    D p₀ = p_l ∏_{i=1}^l (e_i p_i^(e_i−1)/2^k_i)

at p₀. Again DY_d=0, contradicting the same test. This proves
bounded length, and visibility at every fixed position then gives
the stated uniform comparison for the terminal prime by passing
to a subsequence of constant remaining length.

## Counting indices and paths

Only a bounded number of positions per path can satisfy (2).
For any one of their primes p, d₀=ord_p(2)/2 divides d, and
p≤2^d₀+1 implies d₀≥log p−1≥c_B d−1. Thus this same position
can cover only O_B(1) indices d. Including the bounded initial
range proves τ(u)=O_B(1).

The paths witnessing separated scales are distinct by the terminal
comparison. Their total log abundance tends to zero. On the bounded
suffix all heads grow by the log length estimate and visibility.
Before the witnessing position the earlier heads grow geometrically
backwards in head minus one, by [Core40 (1)](Core40.md#enumerating-the-additional-path-backwards).
The sum of their log abundances is bounded by the geometric sum
of 2/(head−1). Consequently if at most one further active path
remained, the full odd abundance would be at most
1.99999984+o(1) by Core40, impossible since the binary abundance
tends to one. This proves (1).

## Exact orders

Once τ(u) is bounded, φ(2d)≫_B d for every eligible d since the
number of distinct odd prime factors is bounded. The proof of (2)
can now be run on the support of Φ_{2d}(2) at exact order 2d.
Indeed the other orders cost O(log d) by [Levels46](Levels46.md),
and all repeated copies together cost o(d) by abc on Y_d. Thus
each sufficiently large eligible index has a witness of its
**exact** order within bounded distance of a terminal. The
argument so far permits different indices at comparable scales
on the same path.

## Refinement for comparable scales

Here is a further proposed argument under the same inputs.
No two repeated positions on a single path can satisfy (2) at
comparable diverging scales, with any fixed positive lower constant.
Here a repeated position means an end base with exponent at least
two. Every nonterminal position is repeated. Thus one such path
can cover at most two diverging exact indices, with the possible
second index at a simple terminal. In particular with b≤B, if j
eligible indices tend to infinity simultaneously then eventually
b≥⌈j/2⌉+2, without the separation condition in (1). The argument below
includes an exceptional quadratic factorisation at two.

Suppose two repeated positions do this, writing p for the earlier prime
and q for the later one. Pass to an ultrafilter with common
comparable scale H tending to infinity. Write γ for limiting
log divided by H. The suffix result makes their distance fixed
and all intermediate bases visible. Reading backwards, let

    x₀=q,    x_i=1+(x_(i−1)^e_i−1)/2^k_i,    x_l=p.             (4)

Here the e_i are fixed integers at least two by (3). In fact
each is even. The chain ending at x_(i−1)^e_i has a free head.
Half the successor of its end is therefore prime or a prime
power (an actual predecessor if present). The odd-exponent
factorisation and lifting in [Core39](Core39.md#all-repeated-ends-at-mersenne-heads)
exclude odd e_i>1. The rates γ(x_i) are nondecreasing by
lifting at two.

### Algebraicity of both endpoints

If γ(p)>γ(q) and q were transcendental over K, differentiate
in log q fixing K. The derivative of p is a unit at p by
(4). The large-prime test of SpineFields costs just γ(q)
here, since the initial boundary count of the coordinate q
is log q at its sole prime, and the remaining torus coordinates
cost o(H). This replaces the generic bound 2h(q) throughout
the proof of that test. Apply it to p and the fixed function
2^d+1 divisible by p, using the index for the earlier position.
This is a contradiction. If γ(p)=γ(q), equality in the
first step requires e₁=2 and k₁/H tending to γ(q). Then
q=2^k₁ t±1 with log t=o(H) by lifting, so q belongs to K
directly. Relative algebraic closure as in SpineFields now
puts both endpoints in K in all cases.

### The two possible polynomial shapes

For either endpoint r dividing 2^d+1, the [single-variable
argument of Rotation9](Rotation9.md#why-a-single-variable-suffices)
gives

    r=F(2^floor(d/N))/D,

with N fixed, F an irreducible factor over the rationals of
1+2^b X^N for b=d mod N, F integral with constant 1, and D
a positive odd integer of log o(H). Indeed the endpoint and
its integer cofactor are both in K, so their Laurent forms
give polynomial factors after dropping the small scalar as
there. Rational specialisation leaves only the fixed finite
list of divisors up to scalars. Since the scalar has small
height and r is prime of positive rate, r divides the value
of one irreducible factor. That factor alone accounts for
the rate, since all positive-degree factors have positive
rate. The other integer multiplier in its value is D.
All factors are normalised by constant 1 using Gauss's lemma.
Their leading coefficients are powers of two.

Here are details on those factors. Put g=gcd(N,b), taking
g=N for b=0, and let m be its odd part. With n₀=N/m,
b₀=b/m, the relevant polynomials are

    Φ_(2v)(2^b₀ X^n₀),               v | m.

At a primitive 2v-th root ζ the binomial to test over
Q(ζ) is X^n₀−ζ 2^(−b₀). This field is unramified at two,
so the valuation excludes odd prime powers for primes
dividing n₀ since gcd(n₀,b₀) is dyadic. For a square,
either b₀ is odd or ζ is not a square in Q(ζ) since v
is odd. The extra minus-four case of the binomial criterion
(as in [Packet12](Packet12.md)) is possible only when
4 divides n₀ and b₀ is 2 modulo four. Outside that case
the composite polynomial is irreducible since its root
recovers ζ.

In the extra case put Z=2^((b₀−2)/4) X^(n₀/4). Factor
Φ_(2v)(4Z⁴) into the two products

    ∏_{η primitive v-th} (1 ± 2Z/η + 2Z²/η²).

Their product is the original polynomial by multiplying
in pairs and using η↦η⁴. Each is rational and irreducible:
a root recovers ζ and then η since −ζ=η⁴. It also recovers
i since Z/η=(±1±i)/2. Over Q(ζ,i) the right side for
X^(n₀/4) has valuation −b₀/2 at a prime over 1+i,
normalising the valuation of 2 to two. This odd integer is
coprime to n₀/4, so the extension has degree n₀/4 by
ramification. The resulting total degree is the degree of
the indicated product.

After evaluation, write either factor as f(2^t), replacing
the argument by its v/rad(v)-th power to take v squarefree.
For the first shape f=Φ_(2v) and the original argument is
2^b₀ X^n₀. For the second it is √2 Z and

    f(W)=∏_{η primitive v-th} (1 ± √2 W/η + W²/η²).

Indeed multiplying over the v/rad(v) lifts of a primitive
rad(v)-th root raises each of the two unit-circle roots
of the quadratic to that odd power, preserving the shape
up to sign. Thus t is an integer or half-integer with
positive rate. Both shapes are monic reciprocal of degree
m_r say, constant 1, with roots of unity only. In particular
A_r=m_r t is integral. Write c_r for the nonzero linear
coefficient. The following table gives the initial coefficients
of the formal natural logarithm at zero, with the same
coefficients available at infinity by reciprocity.

    shape        c_r             [W²] ln f       [W³] ln f
    ordinary     ±1               ±1/2            not needed
    second       ±√2              0               c_r times −1/3 or 2/3

For the ordinary shape expand ∏(1+W/η) over primitive
v-th roots. For the second use the displayed quadratics.
The sums of η^(−1) and η^(−2) both equal μ(v), and that
of η^(−3) is μ(v) or −2μ(v) according as 3 does not or
does divide v, by inclusion-exclusion. These calculations
also give ν₂(f(2^t)−1)=t+O(1), since its linear term has
this valuation and all later terms have larger valuation.

### Small constants and leading terms

Write E₀=∏ e_i. Leading terms in (4) imply D_p=D_q^E₀.
Indeed r=2^A_r/D_r times 1+O(2^(−cH)) at either endpoint
for some c>0. All the intermediate additions to the leading
power in (4) likewise have exponentially small relative size
by visibility. Comparing the leading rational values therefore
gives exact equality, since after division their ratio is a
power of two times a quotient of odd integers of log o(H).
The exponent of two in this ratio must be o(H) too.

If D_q>1, start at constant 1/D_q and apply (4) to the
constant alone. Each successive k_i is o(H). Indeed the
current constant lies strictly between zero and one and
has small height. The actual prime differs from it by a
quantity of positive two-adic valuation rate. Hence the
valuation of the actual power minus one is o(H), bounding
the next k_i and preserving the approximation. At the end
the constant must equal 1/D_p by the same approximation,
yet every update strictly exceeds the corresponding power
of the previous constant. This contradicts D_p=D_q^E₀.
Thus D_q=D_p=1.

### The binomial case

If f_q has degree one, q=1+2^t with t a growing power of
two by primality. All intermediate primes minus one have
positive two-adic valuation rate. To see this, as long as
the rate stays positive it is t/H less the accumulated
k_i/H in the limit, by lifting. If it first drops to zero,
write the intermediate value by (4) as a polynomial in
2^t with constant 1 and positive nonconstant terms.
The linear term has valuation rate zero at this drop, all
higher terms still have positive two-adic rate. Indeed before
the drop the linear term was of strictly smallest positive
valuation rate, and the update divides every nonconstant
term by the same dyadic power. The linear term is a positive
rational of small height, being 2^(t−Σ k_i) times the
corresponding product of exponents. The resulting constant
plus that term is strictly greater than one. As in the preceding
paragraph subsequent shifts can only have zero rate and
subsequent small approximants remain strictly above one,
contradicting the final constant 1.

Consequently every backward step strictly increases the
real log rate (the accumulated shifts have rate below γ(q)).
The relative leading correction of q survives to p with
size asymptotic to E₀ 2^(−t), since all subsequent additive
corrections have strictly smaller relative size. Hence
t_p=t+O(1), where t_p denotes the argument exponent in f_p.
Comparing ν₂(p−1)=t_p+O(1) with lifting now gives Σ k_i=O(1).

Take the k_i fixed along the ultrafilter. The polynomial
P(X) obtained by applying (4) to 1+X satisfies
P(2^t)=f_p(2^t_p). As t_p−t is bounded and half-integral
it is fixed, so these are identical polynomials after a
fixed rescaling. All roots of P therefore lie on a centred
circle and have root-of-unity arguments.

If l≥2 put Q(X)=((1+X)^e₁+2^k₁−1)/2^k₁. The remaining
composition has a nonreal root α, since every step maps
real numbers to positive numbers. Then Q(X)−α divides P.
This is impossible: in a polynomial with all roots on a
centred circle of radius R>0, reversing and conjugating
the coefficients after scaling X by R gives a proportional
polynomial. An interior pair of nonzero real coefficients
forces the proportionality to be real, contrary to the
nonreal constant and real leading coefficient of Q−α.
This includes the middle coefficient in degree two.

For l=1 the roots −1+(2^k₁−1)^(1/e₁) ζ with ζ^e₁=−1
have different moduli unless e₁=2. In that case their
arguments θ satisfy 2cos(2θ)=2^(2−k₁)−2. Being a rational
algebraic integer this forces k₁=1 or 2. At 2 the prime
p=2^(2t−2)+2^(t−1)+1 divides 2^(3(t−1))−1, of odd
exponent, impossible for a seed. At 1 the prime
p=2^(2t−1)+2^t+1 divides 2^(4t−2)+1 by multiplying by
2^(2t−1)−2^t+1. Hence ν₂(a)=1, whereas q forces
ν₂(a)=ν₂(t)→∞, again impossible.

### Comparing the logarithmic corrections in degree at least two

Let t=t_q and m=m_q≥2. Write λ=lim t/H>0 and set
A₀=mt, A_i=e_i A_(i−1)−k_i. These are the leading
exponents, with A_l=A_p by the leading comparison.
The exact correction formula in natural logarithms is

    ln(p/2^A_l) = E₀ ln f_q(2^(−t))
      + Σ_{i=1}^l (∏_{j>i} e_j) ln(1+(2^k_i−1)/x_(i−1)^e_i).    (5)

The left side equals ln f_p(2^(−t_p)). Each added logarithm
is O(2^(−A_i)). By the valuation of q−1 and lifting,
k₁≤t+O(1). Thus γ(x₁)≥(e₁m−1)λ≥3λ, and subsequent
rates cannot decrease. Comparing first coefficients gives

    c_p 2^(−t_p) = E₀ c_q 2^(−t).                                  (6)

Indeed the two sides are asymptotic and their ratios belong
to a fixed discrete geometric progression. Comparing the second
coefficients shows both logarithmic quadratic coefficients vanish:
one zero forces the other, while two nonzero coefficients would
by (6) require E₀²/2=E₀/2 in absolute value. Thus both endpoints
have the second shape.

If γ(x₁)>3λ, compare cubic coefficients in (5). Writing
a_r=[W³] ln f_r / c_r, this gives E₀² a_p=a_q by (6)
since |c_p|=|c_q|. This is impossible as |a_r| lies between
1/3 and 2/3 and E₀≥2.

### The borderline cubic term

It remains that γ(x₁)=3λ. Necessarily m=e₁=2 and
k₁=t+o(H). Here q=1+c 2^t+2^(2t) with c=c_q=±√2.
In the two-adic expansion of x₁ the constant and the
first shifted term combine to

    C = 1+2c 2^(t−k₁).

This rational has small height and the difference x₁−C
has positive valuation rate. We must have C=±1. Otherwise
each further k_i is o(H) by lifting from the small rational
approximant, as in the small-constants argument. Each updated
approximant stays different from ±1 because every update is
an even power followed by a positive affine interpolation
with 1. This would contradict the final approximant 1.
Thus C=−1, c=−√2 and 2^k₁=√2·2^t.

In particular the extra logarithm at i=1 in (5) is
(√2+o(1))2^(−3t). No further term can contribute at this
order: expanding q² shows that x₁+1 has two-adic valuation
t+O(1), from the term (2+c²)2^(2t−k₁). Hence k₂≤t+O(1)
if present, giving γ(x₂)≥5λ. The quadratic f_q has a_q=−1/3.
The new cubic comparison is therefore

    E₀² a_p = a_q + √2/(2c) = −5/6,

again impossible since E₀² |a_p|≥4/3. This closes the
comparable-scale argument for two repeated positions.

### Scope of the refinement

To obtain the stated count, take one exact-order witness per
diverging index. If three indices could use the same path,
terminal comparison would force their scales comparable and
exact orders would distinguish the positions. At least two
would be repeated, contrary to the proof above. The remaining
possibility is one repeated position and one simple terminal.
For a simple terminal the first exponent in (4) equals one,
so this part of the proof alone cannot use the nondecreasing
rate argument or the same logarithmic coefficient comparison. Thus the
argument up to here gives at least ⌈j/2⌉ paths of negligible abundance.
Core40 still requires two other paths.

The refinement leaves open solutions with bounded divisor
count and does not prove that the active count must diverge
on every unbounded family.

## Different exact orders with a simple terminal

Here is a further proposed refinement for the remaining case.
It uses the **exact orders** and an additional application of the
boundary argument in [Spine33](Spine33.md#exposing-the-finitely-many-suppliers).
In this section assume d_p≠d_q, with ord_r(2)=2d_r for r=p,q,
and q a simple terminal. Keep (4), now with e₁=1. Each e_i
for i≥2 is still even and at least two. The rates from x₁
backwards are nondecreasing. All the displayed bases have positive
rate by the suffix argument, even though γ(x₁) may be below γ(q).

### Adjoining the terminal at zero extra cost

The function C=Φ_(2d_q)(2) belongs to K: the Möbius product has
boundedly many terms by the already proved divisor bound, and
each is formed from a dyadic power of log O(H). It is divisible
by q but not by p. Indeed p of the wrong order could occur only
if it divided 2d_q by the primitive divisor formula, impossible
since p grows exponentially and d_q=O(H).

If q were transcendental over K, first use the small parameters
and a torus basis for the finite list of K entries needed for
C, the shifts and Y_(d_p). Expose C by adding its remaining zeros
and poles to the boundary, and only then adjoin q as a new
coordinate with boundary zero and infinity. Its extra truncated
count is zero up to bounded errors, since its only prime already
meets C. At p all old coordinates are units and C is a unit.
Thus the [large prime test after exposures](Spine33.md#a-large-prime-test-after-the-exposures)
applies with zero initial budget: resolve p,Y_(d_p) as functions
and add their remaining zeros and poles together as last increment.
At the place p the old logarithmic volume form is a unit and
there is one new simple component, since the total discrepancy
heights and excesses of boundary heights over new counts are o(H).
The derivative in log q fixes Y_(d_p), whereas by (4) it takes
p to a unit at p. The same replacement of dlog q by dlog p
minus a rational multiple of dlog Y_(d_p) gives the contradiction.
This uses the order distinction to keep p off the C boundary.

Thus q and p belong to K. All polynomial shapes, leading terms
and the proof of D_p=D_q=1 above still apply: the first update
with exponent one also strictly increases a constant in (0,1).
A useful observation for either endpoint is that an ordinary
shape forces ν₂(a)→∞, whereas a second shape forces ν₂(a)=1.
For the second, the shape arose from 4|n₀ and b₀≡2 modulo four,
so d=m(n₀ floor(d/N)+b₀) has valuation one. For the ordinary
shape, primality of Φ_(2v)(2^t) with v fixed and squarefree odd
requires every odd prime dividing t to divide v. Otherwise
Φ_(2v)(2^(t/r)) for such a prime r divides this value properly
and exceeds one (for v=1 this is immediate, and for v>1
the conjugate distances to 2^(t/r) are strictly above one).
Also t divides d, directly from the substitution above.
Thus τ(t) is bounded and its odd part is bounded. Since t grows,
its two-part grows. In fact ν₂(t)=ν₂(d)=ν₂(a), as the omitted
multipliers in the substitution are odd. Consequently the
endpoints are of the same shape, and in the ordinary case
t_p and t_q are both multiples of a common growing power of two.

### Ordinary endpoints

For q=1+2^t, x₁=1+2^(t−k₁) is itself a growing Fermat
prime. If it is p, the two distinct powers of two t and t−k₁
would have the same two-adic valuation, impossible. Otherwise
apply the binomial case above starting at x₁. Its proof needs
only a growing power of two for the initial exponent and the
endpoint normalisation D_p=1, except in its last k=1 subcase
where ν₂(a)→∞ already follows from q.

Now m_q≥2. For m_q=2 the ordinary polynomial is Φ₆, so
q−1=2^t(2^t−1). Here k₁ is bounded. Otherwise the chain
from 2x₁−1 to q has unbounded length. Every fixed odd prime
r with 2 primitive modulo r eventually divides x₁−1 and
therefore q−1, since otherwise two chain blocks would vanish
modulo r. This would give r−1|t for arbitrarily many such
r simultaneously, impossible with τ(t) bounded by the Artin
density input and the preceding observation.

Thus γ(x₁)>λ=lim t/H, whether m_q=2 or m_q≥4 (use k₁≤t+O(1)
in the latter case). In (5) all added corrections are smaller
than the linear term in rate, so (6) holds. The bounded difference
t_p−t is zero since both are multiples of a common growing
power of two. Hence E₀=1, so there is just the first step.
The leading equality gives k₁=(m_q−m_p)t. This is impossible
for m_q≥4 since the next smaller possible degree is at least
two less and k₁≤t+O(1). For m_q=2 it contradicts bounded k₁.

### Second shape of degree at least four

Here γ(x₁)≥3λ. Formula (6) holds again. If γ(x₁)>3λ
the cubic comparison gives E₀² a_p=a_q, forcing E₀=1.
Hence t_p=t and k₁=(m_q−m_p)t, impossible since the degrees
are even and k₁≤t+O(1).

In the equality case m_q=4, v=3 and k₁=t+o(H). The small
approximant to x₁ is now C=1+c_q 2^(t−k₁), which must be −1
by the same argument as for the borderline cubic term above.
Thus c_q=−√2 and 2^k₁=2^t/√2. The quadratic coefficient of f_q
is 1 since that of ln f_q is zero, so ν₂(x₁+1)=t+O(1) and
every later correction has rate at most −5λ. The extra first
logarithm in (5) is asymptotic to 2^(−3t)/√2. Consequently

    E₀² a_p = a_q + 1/(√2 c_q) = 2/3 − 1/2 = 1/6,

which is impossible even with E₀=1.

### Second shape of degree two

Write q=1+c 2^t+2^(2t), c=±√2. If γ(x₁)>λ then (6)
holds. Both quadratic logarithmic coefficients vanish.
Subtracting the common linear term from (5) leaves total
positive extra logarithms O(2^(−3t)). The first alone is at
least a constant times 2^(−2t) since k₁≥1, impossible.

Thus k₁=t+o(H), and the approximant 1+c 2^(t−k₁) must
again equal −1. Put W=t+1/2, so c=−√2 and

    x₁=2^W−1,           q=2^(2W−1)−2^W+1.

This x₁ cannot equal p, since its predecessor x₁−1 has
two-adic valuation one instead of positive rate. If the
next rate γ(x₂)=λ, lifting forces e₂=2 and k₂=W+o(H).
The small approximant 1−2^(W+1−k₂) to x₂ must then be −1,
so k₂=W and x₂=x₁, impossible. Therefore γ(x₂)>λ.

Restart (5) from x₁ with base correction ln(1−2^(−W)).
Write E=∏_{i≥2}e_i. Matching linear terms gives
c_p 2^(−t_p)=−E 2^(−W). Matching quadratic terms gives

    Σ_{i≥2} (∏_{j>i}e_j) ln(1+(2^k_i−1)/x_(i−1)^e_i)
      = (E/2) 2^(−2W) + O(2^(−3W)).

If e₂≥4 then γ(x₂)≥3λ by lifting and the left side is
too small. Thus e₂=2, and the positive first contribution
forces k₂ bounded. Now ν₂(x₂−1)=W+1−k₂ for large W, so
if present γ(x₃)≥3λ. The leading coefficient on the left
is therefore (E/2)(2^k₂−1). This forces k₂=1 and
x₂=(x₁²+1)/2=q, repeating a base. This completes the
simple-terminal argument for different orders.

### Combined conclusion

Subject to all the stated inputs and the two comparable-scale
arguments, **j distinct eligible indices tending to infinity
simultaneously force b≥j+2**, without separation or size bounds.
Indeed any two sharing a witnessing path would be comparable
by terminal size. They are either both repeated, or the later
is a simple terminal and the exact orders differ. The two
preceding exclusions cover these possibilities. The extra two
paths follow from Core40 as before. This argument does not
separate two positions of the same order if one is simple.

### The two signs

When a=2u with u odd, [Signs47](Signs47.md) gives two coprime
factors A_s(m) of Φ_(4m)(2) with log φ(m)+O(1) each, for
m|u. Applying the exact-order selection separately on each side
therefore gives two witnesses per diverging m. The same
simple-terminal argument works on opposite sides even at
equal order: use the sign factor containing q for C. Its
Möbius formula in Signs47 belongs to K since τ(u) is bounded
and every signed factor is a sum of three dyadic terms with
signs. Coprimality ensures p avoids this boundary. Nothing
after the exposure argument needs the two orders to differ.

Hence **b≥2j+2** for j distinct divisors m of u growing
simultaneously in this twice-odd case. For separated scales
[TwoPaths48](TwoPaths48.md) gives a shorter proof independent
of both comparable-scale arguments.
