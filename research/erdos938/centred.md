# All odd degrees for the centred quadratic construction

The two obstructions in [density.md](density.md) exhaust the following
construction. This conclusion needs no abc hypothesis.

Fix an odd positive integer n and rational z, and let A be any rational
polynomial. Take t=P_j(5) for positive odd j, x=P_n(t). If

    Q=A(t)²(t²−z)³

is an integer strictly between (x−2)² and x²−2 for infinitely many such t,
then z=1 and n=7 or 15, with A the corresponding polynomial from density.md
up to sign and the factor 1/8 for degree 15. Both choices work and give
powerful non-squares. This concerns fixed formulas. It does not exclude
isolated hits from formulas varying with j.

## A Legendre polynomial forces the quadratic

The square root discrepancy is bounded by 2. Choose the sign of A positive
at infinity. Then n≥3 by degrees, and A is the polynomial part at infinity
of P_n(t)/(t²−z)^(3/2), with error O(t^−3). Write n=2r+1 and let L_r
be the Legendre polynomial. The coefficient of t^−2 is

    Σ_{j=0}^r [t^(2j+1)]P_n · (2j+1) binom(2j,j) (z/4)^j
      = n L_r(z−1).

Indeed the odd Chebyshev recurrence gives the coefficient of t^(2j+1)
as (−1)^(r−j) n 2^j binom(r+j,2j)/(2j+1), by induction. Substitution gives
the shifted Rodrigues expansion
L_r(z−1)=Σ (−1)^(r−j) binom(r,j) binom(r+j,j) (z/2)^j.

Here is a short check that the only possible rational root of L_r is zero.
Write v for the 2-adic valuation. For nonzero rational w with v(w)<0,
the leading term dominates. Indeed by the usual Rodrigues formula
L_r(w)=(d/dw)^r (w²−1)^r/(2^r r!), the ratio of the coefficient at r−2i
to the leading coefficient is

    (−1)^i binom(r,2i) (2i−1)!! / ∏_{j=0}^{i−1}(2r−1−2j),

which has odd denominator. For v(w)>0 the lowest term dominates instead.
Writing r=2k+e with e=0 or 1, the ratio of the coefficient at e+2i
to that at e is

    (−1)^i binom(k,i) ∏_{j=1}^i (2k+2e+2j−1)/(2j+2e−1),

again with odd denominator. For v(w)=0 use Leibniz's rule to write

    2^r L_r(w)=Σ binom(r,j)² (w−1)^(r−j) (w+1)^j.

One of w±1 has valuation one and the other has valuation at least two
(including infinity). Exactly one end term has minimal valuation.
Thus w=0 is necessary, with r odd. We have z=1 and n=4k+3.

## Exact denominators in every degree

Put y=t²−1. Let A_k be the polynomial part for n=4k+3. Then

    Σ A_k w^k = 2(1−w) / (√(1+w) ((1+w)²−4wy²)).

To prove this, the step-four Chebyshev recurrence has multiplier 4y²−2
and initial terms P_{−1}=t and P_3=t(2y−1). Hence before taking
polynomial parts the numerator over (1+w)²−4wy² is

    (2−(1+w)s)√(1+s),     s=1/y.

At both s=±2√w/(1+w) this numerator equals 2(1−w)/√(1+w).
Subtract this common value. The difference is divisible by
s²−4w/(1+w)² in the formal power series ring in s,√w, by successively
factoring the two linear factors. Dividing by the original denominator
therefore leaves a multiple of s². This gives only negative powers of t
in each coefficient, proving the formula.

The coefficient of y^(2j) in A_k is

    2·4^j [w^(k−j)] (1−w)(1+w)^(−5/2−2j),    0≤j≤k.

Put l=k−j. Its valuation is exactly 1+2j−l−v(l!), since in the binomial
expansion the term of index l has odd numerator over 2^l l!, and the
preceding term has strictly larger valuation when present. Thus the
constant term alone has smallest valuation for integral y. Since the Pell
recurrence starts with 5,235 and has multiplier 48, t is always 3 or 5
modulo 8. Therefore v(y)=3 and

    v(Q)=11−2k−2v(k!).

This is negative for every k≥4, starting at −3. The only possible degrees
are 3,7,11,15. For degree 3, Q−x²=3t²−4. For degree 11,

    16(Q−x²)=352t^10−1760t^8+3025t^6−2035t^4+451t²−49.

Both are positive for t≥5 by pairing successive terms. The other two
degrees give exactly the verified formulas in density.md.

## Consequence for the 23 family

For x=P_{23(2i+1)}(5), any fixed finite list of these constructions
adds at most finitely many indices outside the two classes already found.
Indeed nj=23(2i+1) by composition and strict growth. The two successful
degrees therefore require 7 or 15 dividing 2i+1. In fact for the forced
polynomial parts with z=1 and n=4k+3 the exclusions work for every t≥5
on the orbit, uniformly even when n varies.

The [exact checks](all_quadratics.py) compare the two coefficient identities
against the original recurrence through degree 203. They are consistency
checks. The all-degree justification is the written proof above.
