# Removing reciprocal exceptions in the digit strip

**Proposed conclusion, subject to review of the strip argument.**
Use the notation and hypotheses of [DigitStripBound](DigitStripBound.md).
For any fixed finite list of distinct primes q_i=b_i·2^t_i−1 dividing
Z+1, with b_i odd, log b_i=o(a) and t_i/a→τ_i>0, one has

    Σ τ_i ≤ z(1−z).                                                (1)

Here ZR=V(2^a+1), log V=o(a), log Z/a→z>0. For a single q the
proof does not require primality. The result uses no abc or Vojta
input. It assumes the polynomial consequences of the strict strip
inequality derived in DigitStripBound.

The first argument uses the discriminant of the minimal polynomial
to obtain a rational curve even when the small coefficients vary.
For multiple children a separate argument compares two positive
evaluation points of a fixed polynomial.

## Input from the strip

Assume strict failure of (1). By the cited note only reciprocal
rates remain. Write τ_i=h_i/d with d least, each h_i dividing d.
Pass to a fixed residue of a modulo d. Put T=2^floor(a/d),
X=uT^d=2^a with u a fixed positive power of two including 1,
and Y_i=v_i T^h_i=q_i+1. The v_i are positive elements of the
ordered field K of rational sequences of log height o(a) along
the chosen ultrafilter. Each v_i is b_i times an integral power
of two, possibly negative in the exponent.

The minimal relation from the strip is a monic polynomial

    P(T,Z) = Σ_{j=0}^m P_j(T) Z^j,     P_m=1,

with m≥1. Put n=deg P_0=dmz>0. We use four properties established
in the equality analysis there.

* deg P_j ≤ (m−j)n/m.
* P_0 divides (1+uT^d)^m up to scalar. At each root α of 1+uT^d
  let r_α be its multiplicity in P_0. The order of P at (α,0)
  is exactly r_α, and Σ r_α=n.
* At every root λ of v_i T^h_i=1, P has order m at (λ,−1)
  and P(λ,Z)=(Z+1)^m. In particular P_0(λ)=1.
* The evaluation embeds K(T,Z) subject to P=0 into the field
  of rational sequences, with T larger than every positive
  element of K and Z positive.

The field K is relatively algebraically closed in the ambient field
of rational sequences. A rational root of a fixed-degree polynomial
with coefficients in K has log height o(a) by clearing denominators
and using the rational root test, removing zero roots first.
Consequently the curve is geometrically integral, by regularity
of its function field in characteristic zero. In particular the
monic normalisation of P_0 as a polynomial in T has rational
coefficients, since all its roots are algebraic numbers.

## One child, with h=1

Here λ=1/v is positive and is disjoint from the roots α.
Let C be the smooth projective model of P and take the map
T:C→ℙ¹ of degree m. Work geometrically to count ramification.
The nonzero discriminant of P in Z has degree at most n(m−1).
Indeed the discriminant of a monic polynomial is weighted
homogeneous of weight m(m−1) with coefficient P_j of weight m−j.
For m=1 use discriminant one.

At every finite fibre, the order of the discriminant counts at
least the ramification there. At α we can additionally subtract
r_α(r_α−1) before making this comparison. At λ we can subtract
m(m−1). Here is a local verification. Work over the completed
local ring with algebraically closed residue field of characteristic
zero and parameter s. A branch of ramification e has parameter
w with s=w^e after
absorbing a unit, and gives e conjugate expansions of Z by
replacing w with ζw for ζ^e=1. These expansions together give
all m roots. The terms of the discriminant within this branch
have total order at least e−1, from the e(e−1) ordered
differences of order at least 1/e. Other differences cost
nonnegative order by monicity.

Consider specifically the branches reducing to the indicated
Z-value, translating it to zero. Write k_i for the order of the
translated Z in branch parameter w and e_i for its ramification.
At α, Σ k_i=r_α, the order of the constant coefficient in s, by
the product of the roots. Also k_i≤e_i. Otherwise substituting
a series of s-order greater than one would leave the constant
coefficient as the unique lowest term because the total order
is r_α. At λ the constant coefficient after translation could
have order larger than m. In that case simply use k_i=e_i as
a lower bound on each actual order, since order m of the whole
polynomial forces all roots to have s-order at least one.
Thus Σ k_i=m there as well.

For one indicated branch, the contribution is at least
k_i(e_i−1), hence at least (e_i−1)+k_i(k_i−1) if k_i<e_i.
If k_i=e_i the term of degree e_i in w is identical in every
conjugate, so every difference has order at least 1+1/e_i.
This gives the same desired inequality. Between two branches
the contribution is at least 2 min(k_i e_j,k_j e_i)≥2k_i k_j.
Summation proves the extra r(r−1) claimed above, allowing
vertical tangencies. A branch identically equal to the translated
centre would force a constant root of P, impossible by
irreducibility and n>0.

The finite ramification is consequently at most

    n(m−1) − Σ r_α(r_α−1) − m(m−1) = m−Δ,
    Δ = Σ r_α² + m² − mn.

But Δ≥n²/d+m²−mn>0 by the strict failure 1/d>z(1−z).
Thus Δ is a positive integer. By
[Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B),
finite ramification is at least m−1 since at infinity it is
at most m−1. Hence Δ=1, C has genus zero and there is a unique
point over infinity. That point is K-rational and
[C is a projective line](https://stacks.math.columbia.edu/tag/0C6L).

Put that point at infinity. Both T=A(x) and Z=B(x) are
polynomials over K because Z is integral over K[T]. Their
degrees are m and n respectively. The second degree follows
also by taking the norm of Z, namely (−1)^m P_0(T), since
there is just one pole above infinity. If m is even, Δ=1
forces n odd by reduction modulo two. Hence at least one of
A,B has odd degree.

Work in a real closure of the ordered field of rational sequences.
At the original evaluation x₀ one has A(x₀)>λ and B(x₀)>0.
If A has odd degree, it takes the value λ somewhere. If B has
odd degree, it vanishes somewhere, where A must be nonpositive
since P_0 has no positive root. Again A takes the value λ
between that point and x₀. Take the nearest such point to x₀
on this segment. There B=−1 by specialisation, whereas B(x₀)>0.
An intervening zero of B occurs with A>λ>0, impossible.
The intermediate value property used here holds for polynomials
over any real closed field. This finishes the single-child case.

## Several reciprocal children

Write H=lcm(h_i), a divisor of d. If any v_i is fixed then
the rational monic normalisation of P_0 takes a fixed value at
all the indicated λ, forcing every v_j fixed. In that case the
fixed-curve argument of [DigitStripBound](DigitStripBound.md)
already gives a contradiction. Otherwise these points move.
For each h_i-th root of unity ζ the monic normalisation takes
the same value at λ and ζλ. As λ is not algebraic over the
constant field, the polynomial is invariant under that rotation.
Consequently the monic normalisation is G(T^H), where G is
monic rational, nonconstant and divides (R^(d/H)+1/u)^m in
the variable R. All roots have modulus ρ=u^(−H/d) and none
is positive. The positive rational sequences

    x_i=v_i^(−H/h_i)

give equal values of G. They are distinct. Equality would give
(q_i+1)^(H/h_i)=(q_j+1)^(H/h_j). Thus the two shifted primes
are fixed positive integral powers of a common integer after
dividing the indices by their gcd. If either power exceeds one
this integer must be two by factorisation, impossible as both
primes grow. Equal powers contradict distinctness.

The coefficients of G have denominators supported at two,
by monicity and the displayed divisibility. At any odd prime
where one x_i has negative valuation, the leading term of G
has uniquely least valuation. Thus all x_i have the same odd
denominator part

    B=b_i^(H/h_i),       x_i=2^c_i/B

with c_i integral. In particular any two have ratio a power
of two. For a fixed ratio other than one, equality of G would
fix their values. Choose two in increasing order and write
them x and y=2^k x with k tending to infinity. The valuation
of x at two is bounded in both directions. Indeed in
G(x)−G(2^k x) the nonconstant coefficient of degree j is
multiplied by 1−2^(kj), an odd number. A zero needs two
least valuations equal. Pass to x=2^c/B with c fixed.

## The curve of equal values

Put D=2^k. The points (D,1/D,B) are integral outside 2 on
the fixed curve G(2^c/B)=G(2^c D/B), clearing denominators.
Choose an irreducible component containing infinitely many
points. It is geometrically irreducible since two distinct
conjugate components could meet only finitely often. By
[Siegel’s theorem on integral points](https://arxiv.org/abs/0907.2097)
its smooth model has genus zero and at most two points at
infinity. The zeros and poles of D supply both, so each is
unique and rational. In a rational coordinate taking them
to zero and infinity, D is a constant times an e-th power,
and B is a Laurent polynomial. Passing to fixed k modulo e
and a fixed sign, the coordinate is a fixed rational multiple
of L=2^floor(k/e), by comparison to one point. Hence

    D=C L^e,      B=B(L) in ℚ[L,L⁻¹],       C>0.

Since B is odd, the least power in B(L) is zero. By eventual
strict monotonicity of G near zero and near positive infinity,
and its boundedness on compact intervals, x tends to zero
and y stays bounded away from zero and infinity. Hence B(L)
has degree e and y tends to a positive rational r with G(r)=G(0).

Now r/ρ is an algebraic integer because the monic polynomial
ρ^(−deg G) G(ρU) has roots of unity and hence algebraic integer
coefficients. In particular (r/ρ)^(d/H)=u r^(d/H) is a positive
integer. Thus r≥ρ. Also r<2ρ, since for r≥2ρ every root of G
has distance strictly larger than ρ from r. As u is a power
of two these bounds force r to be a power of two. Indeed if
r=2^j v with v an odd positive rational, integrality first
forces v to be an integer and the two-part of u·2^(jd/H)
to be at least one, whence v<2.

The logarithmic derivative G′(r)/G(r) has positive real part
by summing 1/(r−α) over roots α of modulus ρ with α≠r.
Thus G(y)−G(r)=G(x)−G(0)=O(L^(−e)) implies y−r=O(L^(−e)).
It follows that B(L)=2^c D/r+b₀ for a nonzero constant b₀.
Consequently the polynomial identity

    G(x)=G(r−r b₀ x/2^c)

holds. The real slope has absolute value one by the leading
coefficient and cannot be +1 by nonconstant periodicity.
Thus x+y=r and B=(2^c/r)(1+2^k). Since B is odd and r is a
power of two, B=1+2^k.

This is not a proper perfect power for large k. Any odd prime
dividing its exponent would produce an odd factor above one
of 2^k by difference of powers. In the square case the two
even factors differing by two can only be 2 and 4. Thus
H/h_i=1 for every i, and minimality of d yields H=1.

Finally G is invariant under reflection in r/2. Every root
therefore lies on both circles of radius ρ with centres zero
and r. They meet in at most two points. Each root has
multiplicity at most m since G divides (R^d+1/u)^m. Hence
n≤2m and z≤2/d. Since there are at least two children,
z≥Στ_i≥2/d, so equality holds throughout. Now
(Z+1)/(q_1 q_2) is a positive integer of log size o(a), an
element of K. Thus Z is a polynomial over K in T and m=1.
This is impossible. The monic linear relation gives
Z=−P_0(T), while P_0 is positive along the positive axis by
its value 1 at the positive evaluation point and absence of
positive roots. This finishes (1).


## Scope of verification

Finite arithmetic checks covered the local contribution inequality
for all 11,325 pairs 1≤k≤e≤150 and the minimum discriminant
deficit and parity tests in 3,755 strict cases through m=17,d=10.
These checks do not certify the strip argument, the geometric
steps or the asymptotic conclusion.
