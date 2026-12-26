# Independent audit of the one-level quadratic pair

**Finding.** I found no gap in the sharp-share comparisons in
[QuadraticPair](QuadraticPair.md). The endpoint where the derivative
argument only gives a non-strict bound is disposed of by strict
failure of the proposed payment estimate. This audit assumes the
earlier strip and contact reductions. It does not check the
several-level argument.

## Degree and share bounds

Use H=k+h, α=H/(2l), 0<v≤1/2, R=ceil(α/v) and γ≤2/3.
After common-power descent the degree parameters divide by the
same integer, leaving α,γ and both shares unchanged. The inversion
is legitimate here because all roots lie on one level, so we can
use f=1 there. At a selected root the derivative in T has nonzero
constant term j f′. Since the highest R coefficients of P in Z
are constant, the derivative has degree ≤m−R. The coefficient at
(Z+1)^i can contribute to it only if ceil(β(m−i))≤1, that is
i≥m−floor(1/β). This proves floor(1/β)≥R even when 1/β is
integral. A sharp tree has equality and determines the derivative
at **every** root of its binomial.

Let a,b∈{0,1} be the sharpness indicators for the k,h trees.
Their combined payment is at most

    (HR+ak+bh)/(R(R+1)).

By v≥α/R and monotonicity of v(1−γv), the bound to be beaten
is at least H(1/R−γα/R²). Since γα≤1/2≤R/(R+1), the
latter is ≥H/(R+1), so a=b=0 fails. When a=0, subtraction
gives the strict inequality k/H<γα(1+1/R). The inequality
is strict even if both share caps are attained.

On a sharp k-tree the derivative determines U modulo T^k−A.
Here gcd(k,h)=1 and A^h≠B^k by distinct groups. Modulo T^k−A
the numerator of the second geometric quotient is a nonzero
constant, and multiplication by the inverse of T^h−B has
degree k−1 in its canonical remainder. The h case is symmetric.
Consequently

    2lvR ≥ M = H+max(a(k−1),b(h−1)).

Combining this with the payment bound and γ≤2/3 gives the
following exact necessary conditions using integers only.

    M≤lR,       (R−1)M<HR,
    3lR(HR+ak+bh)>M(3lR−M)(R+1).                            (A)

The second test uses α/v>R−1. For the last test substitute
v=M/(2lR) in 2lv(1−2v/3), increasing on the relevant interval.

## Unlimited parameters

For k>h and a=0 the estimate k/H<γα(1+1/R) excludes h≥2
since l≥kh. At h=2 the right hand side is ≤5/9 and the
left hand side ≥3/5. At h≥3 the right hand side is ≤7/18.
If h=1, l≥2k gives an upper bound of 2/3 against k/H≥2/3.
Otherwise l=k, R≥2 and k/H<α would give 2k²<(k+1)²,
hence k=2, with R=2 as larger R again gives at most 2/3.

For k>h and a=1 the upper payment H/R and strict comparison
give 2lvR−H<H/2. Thus k−1<H/2 implies k=h+1. Now M=3h+1,
and (A) implies 3h lR<M². For h≥3,
3h²(h+1)−(3h+1)²=3h³−6h²−6h−1 is positive and increasing,
so l≥h(h+1) is impossible. At h=2 the multiple lR of six
must be at least seven and less than 49/6, also impossible.
At h=1 the only even integer in [4,16/3) is four, forcing v=1/2.

At k=h=1 both sharp would force the same constant U to equal
jW at A and B, whereas W(A)/W(B)=(A/B)^(l−1)≠1.
With just one sharp, 1/2<(2/(3l))(1+1/R) gives l=2,R=1.
This last case has v=1/2 and needs the quadratic competitor.

## Endpoints and independent checks

For 2≤l≤300, coprime divisors k≥h, 1≤R≤300 and both binary
sharpness indicators, I tested (A) by integer arithmetic on
3,169,200 tuples. Of these, 1,525,254 passed the first two
tests, and 89,705 passed all three. Excluding the 89,700
equal-degree double-sharp cases by the W-ratio left precisely

    (k,h,l,R,a,b)
    (1,1,2,1,0,1), (1,1,2,1,1,0),
    (2,1,2,2,0,1), (2,1,2,2,1,1),
    (2,1,4,1,1,1).

The first two differ only by labels. In both l=2,R=2 cases,
2l(1−v)<H implies v=1/R by the coefficient of Z in the
derivative identity. The proposed power ((1+Z)^R+f−1)^j
then has the prescribed constant coefficient, degrees and
contacts, and is positive at the sample. This uses β≤1/R
at both trees, including the reciprocal endpoint.

For (2,1,4,1,1,1), exact symbolic division of
(T²+A)(T+B)(T²+B²) by T²−A gave remainder
2A(A+B²)(T+B). The difference from the original evaluated
at B is −4B(A−B²)(A+B²), nonzero under the stated assumptions.
For the remaining linear pair write the sharp tree first and
set Q=(T−A)(T−B), W=C(T+A)(T+B), f=1+QW. Substitution of
T=X+A or T=X+B and Z=Y−1 in Z²+(2+W(A)Q)Z+f gave the
following minimum monomial weights by symbolic expansion.

    centre     min(i+j)     min(2i+j)    on X^i Y^j
       A            2             2
       B            1             2

The first bound at A implies i+β_A j≥2β_A for β_A≤1.
The second at B implies i+β_B j≥2β_B for β_B≤1/2.
Taking the j-th power of the competitor adds these orders.
Its positivity and the strict evaluation principle of the
one-level argument therefore apply without a missing boundary
case. The inherited evaluation principle is essential here.
