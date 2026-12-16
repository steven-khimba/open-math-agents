# The centre is forced in every odd degree

Let n=2r+1≥3, P_n(t)=√2 T_n(t/√2), h,z rational. If a polynomial A
satisfies

    P_n(t) − A(t)((t−h)²−z)^(3/2) = O(1)

along any sequence t→+∞, then h=0, z=1 and n≡3 mod 4.
No abc assumption is needed. The main point is exclusion of h≠0.

## Two equations

Suppose h≠0 and put w=h², u=t−h. In the expansion at positive infinity of

    P_n(u+h)/(u²−z)^(3/2),

the coefficients of u^(−2) and u^(−1) must vanish since the expression
differs from A(u+h) by O(u^(−3)). Call those coefficients nG and nhF
respectively. For a,b≥0 with i=a+b≤r put

    T_ab = (−1)^(r−i) 2^i binom(r+i,2i) binom(2i,2a) binom(2b,b) w^a (z/4)^b.

Then

    G = Σ T_ab,       wF = Σ_{a≥1} a T_ab/(b+1).

Indeed use the coefficient of t^(2i+1) from [centred.md](centred.md)
and expand (1−z/u²)^(−3/2). For the second sum the ratio of the two
binomial coefficients selecting powers 2b+2 and 2b+1 of u is a/(b+1).

Write v=v₂, W=v(w), Z=v(z), allowing Z=+∞. Since W is even the following
cases exhaust all possibilities.

## A dominant power of w or the constant term

If W≤−2 and Z≥W+2, divide by the term 2^r w^r. Each other term of G
has valuation at least

    (i−r)(1+W) + b(Z−2−W) + v(binom(2b,b)) > 0.

For b=0 omit the last two summands. For b>0 the central binomial is
even. Thus G≠0. If W≥0 and Z≥1, the constant term (−1)^r instead
dominates, since the valuation for i>0 is at least a+v(binom(2b,b)).
Zero terms are harmless throughout.

## A dominant power of z and one possible tie

Suppose Z<0 and Δ=2+W−Z≥1. Put d=r−i and let s(k) count the ones
in the binary expansion. Relative to T_0r the valuation of T_ab is

    d(1−Z)+aΔ + v(binom(r+i,2i)) + v(binom(2i,2a)) + s(b)−s(r).

This uses v(binom(2b,b))=s(b), by v(b!)=b−s(b). The middle binomial
binom(2i,2a) has the same valuation as binom(i,a). Even after multiplying
by a/(b+1) for a≥1 its valuation contribution is nonnegative, since

    binom(i,a) a/(b+1) = binom(i,a−1).

As r=d+a+b, subadditivity of s bounds both relative valuations below by

    d(1−Z)−s(d) + aΔ−s(a).

The bound is positive except for d=0 with a=0, or d=0 with a=1 and
Δ=1. In the latter case the exact relative valuation in G is 2v(r),
using s(r−1)−s(r)=v(r)−1. Thus either G has a unique lowest term, or
r is odd and the tied term is the unique lowest term of wF, since its
multiplier is 1/r and a=0 is absent there. Both sums cannot vanish.

## Integral w and odd z

It remains to treat W≥0, Z=0. Let B(z)=L_r(z−1)=Σ c_i z^i as in
centred.md, so B=G(0,z). Rescale B,G,F together by dividing by the
lowest-degree nonzero coefficient of L_r(X) in X. By the coefficient
ratios in centred.md all rescaled coefficients of L_r are 2-integral,
with lowest term X^e for e=r mod 2. Thus all c_i after rescaling are
2-integral. At the given z, z−1 is even, so B(z) is a unit if r is
even and B′(z) is a unit if r is odd.

For a≥0 the coefficient of w^a in the rescaled G is

    (4^a / binom(2a,a)) Σ_{i≥a} c_i binom(i,a)² z^(i−a).

This follows by cancelling factorials in T_ab. For a≥1 the coefficient
of w^(a−1) in F has the same expression with binom(i,a)² replaced by
binom(i,a) binom(i,a−1). The prefactor has valuation 2a−s(a), positive
for a≥1 and at least three for a≥2. The a=1 term of F is 2B′(z).
Consequently G≡B(z) and F/2≡B′(z) modulo 2. This rules out simultaneous
vanishing also in the last case.

## Consequence for consecutive powerful numbers

For h=0 the Legendre argument in centred.md finishes the claim. In
particular, among all fixed candidates Q=A(t)²D(t)³ with rational A
and monic rational quadratic D, the only ones giving integer intruders
infinitely often at t=P_j(5), j positive odd, x=P_n(t), are the two
already exhibited for n=7,15. Indeed complete the square in D and
choose the sign of A at infinity. The interval forces the bounded error
used above. Degree one for n is impossible by growth.

This applies also to a rational polynomial Q with matched leading
coefficient, no simple roots and exactly two distinct roots of odd
multiplicity. Take the monic product D of those two linear factors.
It is rational by Galois invariance. The remaining monic square has
a rational monic square root and the leading coefficient is a rational
square. The result does not classify higher degrees of D, general Laurent
expressions on covers or unrelated integer witnesses at different indices.

## A second exclusion using the derivative

The argument above used only w=h² rational of even valuation when
nonzero, and z rational. Hence the coefficient exclusion also applies
over ℂ with h in √(−23)·ℚ. Here the approximation condition is interpreted
as equality of Laurent coefficients, using the square root monic at
infinity.

For these same centres (rational or in √(−23)·ℚ) there cannot be a
polynomial A for which

    P_n(t)² − (t²−2) A(t)² ((t−h)²−z)³

has degree ≤ n. Indeed write U=P′_n/n. The identity
P_n²−2=(t²−2)U² gives, after division and choosing the sign at infinity,

    U / (u²−z)^(3/2) − A(t) = O(u^(−4)).

The factor U+A(t)(u²−z)^(3/2) has order n−1 at infinity, which accounts
for the extra power of accuracy. The three coefficients at u^(−1),
u^(−2), u^(−3) in the quotient are respectively

    2∂G/∂z,    ∂G/∂h,    G+2z ∂G/∂z.

These follow by expanding U(u+h) and using the same binomial coefficients
as before. Thus G and both partial derivatives must vanish. At h=0
this would give a repeated rational root of L_r(z−1), already impossible
by the lowest-coefficient argument (the only possible root is simple).
For h≠0 the two dominant-term cases above exclude G=0. In the possible
tie, w ∂G/∂w has a unique lowest term since a=0 disappears and a=1
remains unchanged. Hence ∂G/∂h≠0 there. In the integral case with Z=0
the rescaled ∂G/∂z reduces to B′(z) modulo 2 by the same coefficient
calculation, so either it or G is nonzero.

[Exact checks](check_shifted.py) compare the coefficients of both Laurent
expansions with the original recurrence, through odd degree 203. The
all-degree proof uses the identities above, independently of this test.
