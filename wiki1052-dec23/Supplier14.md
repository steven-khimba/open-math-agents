# A lower bound on every odd supplier of a quadratic chain prime

Use [OddChain13](OddChain13.md) with its conditional rational-point
height and sequence-field inputs. Assume bounded log radical divided
by a, without tightness. At any fixed stage including the first
even vertex, write

    x=2^A,   A=a/3^(j+1),   q=(x²−x+C)/B,    w=2/3^(j+1).

Here A is odd, ν₃(A)→∞, the least prime divisor other than three
tends to infinity, B,C are positive of log o(a), and C=1 initially
or C even later. For **any odd** prime base u of n paying q put
m=ν_q(u^e+1) where e=ν_u(n). Then b=lim log₂ u/a satisfies

    b ≥ w,       and if C is even then b ≥ m w.                     (1)

At C=1 we also have b≥(m−1)w. Thus every first even vertex
needs an odd supplier of rate at least w in addition to its
designated parent, since that parent contributes a single copy.

## Reduction to one variable

Use [PrefixTorus](PrefixTorus.md) and [SpineFields](SpineFields.md)
with small field k and K=k(U). Full log heights are O(a) by
rational abc, so m is fixed. If b=0 then u^e lies in U,
independent of x over k by distinct prime supports and positive
full rates. Mark the axes and respectively x²−x+C and the
shift by one on the two lines. The axes cost o(a) and the two
marks cost at most their heights minus the common log q,
contradicting the truncated inequality as in [ThirdStep10](ThirdStep10.md).
Thus b>0 and e is fixed. If u is transcendental over K use
the same product on x,u with mark u^e+1. The u-axis adds
ba+o(a) and the loss is at least m log₂ q from repetition
and overlap. Thus b≥mw.

Otherwise u belongs to K by relative algebraic closedness. It is
a Laurent polynomial in finitely many U coordinates over k by
PrefixTorus. Include x and use a basis of their lattice modulo k*
with first direction T satisfying x=cT^N. Choosing positive signs,
T/2^floor(A/N) has small height by taking its N-th power. Rescale
to T=2^floor(A/N), c=2^r, r=A mod N. Write the other coordinates
as Y. Put Q(T)=(cT^N)²−cT^N+C.

This is irreducible over k by OddChain13 for C even and by
Thirds13 for C=1. In the Laurent ring

    Q(T)^m divides u(T,Y)^e+1.                                      (2)

Indeed q has positive rate, sees no coordinate or small coefficient
as a zero or pole, and has order one on Q. It cannot meet the
intersection of Q with any coprime residual factor by the torus
codimension-two argument of [Path4](Path4.md#detecting-every-divisor-on-the-torus).
Here the Y have negligible radical, so just use the axes: their
count is o(a), and blowing up a smooth codimension-two centre off
them adds positive discrepancy while the count stays o(a). Stratify
and spread out over the small coefficients as there.

Every collected monomial has real log rate between zero and b
by the interpolation bounds of PrefixTorus §§3–4. In detail the
finite-place estimate gives negligible denominator termwise
since u is integral, and the real estimate gives the upper bound.
Thus T-exponents within any one Y-coefficient span at most
2Nb/w. Modulo Q the image of u must be constant in Y, since
its e-th power is −1. It is also constant in Y modulo Q^m:
if u₀ is its Y-constant coefficient, expand modulo Q^(i+1)
at u₀ when u−u₀ is divisible by Q^i. All nonconstant coefficients
vanish to the next order since e u₀^(e−1) is a unit modulo Q.
Hence if b<mw all nonconstant Y-coefficients vanish identically
by degree span.

In that case u=f(T) is a polynomial over k of degree 2Nb/w,
since negative T powers have negative rate. Its constant term
is nonzero since otherwise its value would have positive
2-adic order on scale a. Also Q^(m−1) divides f′ by (2),
giving the weaker multiple bound. It remains to examine f
modulo Q. All these identities specialise to rational coefficients
on the ultrafilter.

## Roots of unity in the two binomial extensions

Let β be a complex root of Q, α=cβ^N, E=ℚ(α) and L=ℚ(β).
Thus [L:E]=N. Over M=E(μ∞) adjoining β has cyclic Galois
group of order d dividing N, acting by rotations. Consequently
β^d∈M and L∩M=E(β^d) by [M(β):M]=d. The latter intersection
is abelian over ℚ since E is quadratic.

**Even C.** The field E is imaginary quadratic split at two
and contains no roots of unity beyond ±1. Put t=N/d. If an odd
prime p divides t, E(β^(N/p)) is Galois of degree p over E
and contains μ_p, impossible since the degree of adjoining μ_p
divides p−1 and exceeds one. If 2|t the quadratic subextension
E(β^(N/2)) has at the unit place of α a square root of an
element of odd order since r is odd. Locally it is ramified and
does not contain i since the square classes of −1 and α/c differ
by valuation. If 4|t, the pure quartic extension E(β^(N/4))
is abelian and contains i. The automorphism taking its generator
z to −z fixes i, since it commutes with one sending z to iz.
Thus i belongs to E(z²), just ruled out. Hence t≤2.

No extra roots of unity occur even for t=2. A primitive odd
prime root would require p=3 or 5 by the degree over ℚ.
For p=5 the quartic cyclotomic field has real quadratic
subfield only. For p=3 its local quadratic field at two is
unramified, impossible. Fourth roots were excluded above.
Therefore f(β)=−1, since f(β)^e=−1. For odd e this root is
simple in X^e+1, so Q^m divides f+1, contradicting b<mw.

**C=1.** Suppose b<w. Write N=gs where g is the full power
of three in N. Then g|r and gcd(s,r/g)=1 since A is odd
and has no other fixed prime factors. The element
θ=2^(r/g)β^s has g-th power α and is primitive of order 6g.
If s is odd, β^s belongs to M. If s is even, β^(s/2) is in M
because it is a root of unity times a rational power of two
with denominator at most two in the exponent. Conversely
β^d∈M implies 2^(rd/N)∈M by removing a root of unity.
The reduced denominator of rd/N is at most two: the positive
real root of two of any degree above two generates a nonnormal
extension by Eisenstein, and Bézout removes its coprime
numerator. Hence d=s for odd s and d=s/2 otherwise.

For odd s the intersection is ℚ(θ). For even s it is
ℚ(θ,√−2) since r/g is odd and θ is minus a root of odd
order. In the second case there are still no extra roots of
unity. This field is contained in the field of 24g-th roots,
and it does not contain i. Indeed the field of 3g-th roots
is unramified at two, where −2 and −1 have different square
classes even over its completion (−1 remains nonsquare by
ramification of ℚ₂(i)). Thus every root of unity is a power
of θ in either case.

Now f has degree below 2N. By reducing powers of θ via
θ^g=α and α²=α−1, the unique representatives are among

    ±(2^(r/g)T^s)^j times 1, cT^N, or cT^N−1,     0≤j<g.

The nonzero constant term and positive degree force f=±(cT^N−1).
This gives u=2^A−1, composite since 3|A and A>3. The
contradiction proves (1).

## No return from either of two successive shifts

Suppose also that Δ=0, and let u be an odd supplier as above.
Then u cannot divide q²+1. If q'=(q²+1)/(2D) is a visible
prime with D odd of negligible log, u cannot divide q'+1 either.
In these statements require respectively that q²+1 divides q^e_q+1,
and for the second claim that q' has odd exponent, as holds on
the short paths where they are used. The result applies also to
a split quartic. It controls suppliers regardless of their exponent.

Write the proposed value as V=(q²+M)/L, with (M,L)=(1,1)
or (1+2D,2D). Here M is odd, B²M>1 (at C=1, 3|B),
V is even and ν₂(V)=o(a). For the latter assertion V is
a polynomial in x with nonzero constant and small coefficients.
If u divides V, the prime u belongs to K since it detects K
and Δ=0 by Mixed9. Both u and V/u are polynomials f,g on a
common subdivision T with small coefficients and nonzero constant
terms, by the one-variable Laurent argument of Rotation9.
Indeed both integers have negligible denominators, their product
is a polynomial in x with nonzero constant, and widths in all
other directions vanish. In removing a possible monomial unit
the lowest terms of both factors have small denominators and
product of negligible height, so they too have negligible height.
Thus

    f g=(Q²+B²M)/(B²L),     f(β)=ξ,    g(β)=(M/L) ξ^(-1),

where ξ is a root of unity by (2). The degrees sum to 4N
and deg f≥2N by (1).

If deg g<2N the unique representative of ξ^(-1) must have
nonzero constant. It is ±1 or, only for C=1, ±(x−1), with
x=cT^N. In either case its evaluation is odd. Hence the even
integer V/u has 2-order −ν₂(L)≤0, impossible.

If both degrees are 2N write

    f=l Q+R,      g=l' Q+(M/L) S,

where R,S are the degree-below-2N representatives of ξ and
ξ^(-1). Write κ=M/L. We have ll'=1/(B²L)>0 and

    lκ S + l' R + κ (RS−1)/Q = 0.                                  (3)

If ξ=±1 then R=S=±1 and the first two terms cannot cancel.
Otherwise C=1. In the description above R and S have exponents
in opposite residue classes modulo N. Their product, and hence
(RS−1)/Q, has only exponents divisible by N. If the class of R
is nonzero, its additive order divides g₀=3^ν₃(N), so the two
classes are distinct. Equation (3) is then impossible. The
remaining nonreal pair is R=±x, S=±(1−x) with matching signs,
or the reverse. Here RS=1−Q. Comparing linear and constant
coefficients in (3) forces l'=lκ and l=±1, hence ll'=κ.
This would give B²M=1, impossible. This proves both exclusions.
