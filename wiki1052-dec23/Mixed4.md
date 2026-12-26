# Fractional transfers from powers of a seed

**Proposed extension of [FractionAll](FractionAll.md).**
Keep its hypotheses on the prime-power seed Z, the bounded list
of trees and their odd prime-power roots Q_i=q_i^e_i. Fix an
integer E≥2 and instead assume

    q_i^f_i | Z^E+1,       1≤f_i≤e_i.

Then, with z=lim log₂ Z/a>0, the proposed bound is

    Σ f_i log₂ q_i ≤ E a z(1−z)+o(a).                            (1)

This is proposed for every a and all the bounded trees of
FractionAll. The recipient exponents e_i and shares are unrestricted.
Here E is fixed, or may vary in a fixed finite set. This research
draft depends on the earlier strip, tree, formal-series, monodromy
and arithmetic geometry arguments. It gives no uniform error term
for unbounded E or arbitrarily long lists of trees.

**Stronger input form.** It suffices that W, in place of Z^E,
is any odd prime power dividing a multiplier of log size o(a)
times (2^a+1)^E. Put z=lim log₂ W/(Ea)>0 and take selected
payments from W+1. In particular W need not be a perfect E-th
power. The last application below removes the small seed excess
hypothesis in the simultaneous loss estimate of FractionAll,
with a factor of two in the guaranteed loss.

## A weighted seed jet

Use W=Z^E as the parent coordinate. Write τ_i for the limiting rate
of Q_i and β_i for the limiting fraction f_i/e_i. As in FractionAll
discard zero payments in the limit. Before rationality of the tree
rates, let 1/d generate the rational part of their weight group
together with 1. Put T=2^floor(a/d). Take the unique irreducible
factor F of 1+2^s T^d carrying the prime of Z, with s=a mod d fixed,
D=deg F and γ=D/d. This localisation, including the negligible
fixed denominators, is justified in [FractionBinomial](FractionBinomial.md).
Thus W divides a small multiple of F(T)^E and z≤γ. For the
stronger input form apply this localisation directly to the base
of W. Only divisibility by a small multiple of F(T)^E and the
rate Ez are used below.

Under strict failure use (F^E,W)^k as the first ideal and the
weighted child jets of [Fraction3](Fraction3.md) at W=−1.
The seed cost is at most Eγ k(k+1)/2 in the normalised count,
with gain Ezk. The strip slope is Ez. For rational test shares
b_i just below β_i put

    B=E z²/γ + Σ b_i τ_i > Ez.

For strip width L take orders just above Lz/(γ B) at the seed
and L b_i/B at child i. The total cost L²/(2B)+O(L) gives a
relation. The child quotient comparisons are unchanged and force
a monic minimal relation P(T,W) of W-degree m and maximum upper
weight mEz. For each Laurent factor of a tree the specialisation
is (1+W)^m, with weighted contact at the limiting share as usual.

For precision about the first quotient comparison, let j_α be
the minimum of ord_α(P_i)+Ei over coefficients P_i=[W^i]P, at
each of the D simple roots of F, working over transverse parameters.
In local coordinates the monomials of (F^E,W)^k have weight ≥Ek
with weights 1,E. Quotienting also by P leaves at most
k j_α+O(1) slots by subtraction of weighted triangles. The
transverse argument of [DigitStripBound](DigitStripBound.md)
is unchanged. At k just above L/(Ez), the strip image mL+O(1)
therefore gives Σ j_α≥dmEz. This exhausts the entire weight range
of P₀. Consequently P₀ is a small scalar times F^j, with

    j/(Em)=v₀=z/γ,       deg_T P_i≤DE v₀(m−i),
    F^max(j−Ei,0) divides P_i.                                  (2)

Indeed the zero transverse widths and the least weight of P₀
follow from equality, and the conjugate multiplicities are equal
as rational constants are relatively algebraically closed in the
small rational field. Every tree factor divides P₀−1. The
[tree comparison](TreeStrip.md) thus forces rational rates and
univariate trees. The same comparison as in FractionAll gives
irreducible, mutually coprime tree polynomials. If v₀=1 then W
is a small positive scalar times F^E, impossible at a positive
tree root. A fixed level gives the fixed-curve argument of
[AstraFraction](AstraFraction.md): the polynomial parametrising
W now divides a fixed power of the seed polynomial, still with
no positive zero. The same prime-power resultant argument then
contradicts contact at −1.

If F has nonnegative coefficients, the largest positive tree
root λ satisfies |F(α)|=F(λ) at every root α of every tree,
because their j-th powers coincide. Strict increase on the
positive axis gives a common positive root for the trees, hence
only one tree by coprimality. Every root has modulus at most λ
and therefore exactly λ by the triangle inequality. The
outer-circle equality case makes the tree a binomial. The stated
condition on a gives a binomial seed factor by FractionBinomial.
For one binomial tree T^g−c the rotation argument of
[FractionGeneral2](FractionGeneral2.md) allows a restart in T^g:
at the moving positive root F(ζT)^j=F(T)^j forces polynomial
invariance for ζ^g=1, and F(0)≠0 removes the scalar. Thus we
may assume the sole tree is T−λ up to scalar.

## One linear centre

Normalise f=F/F(λ), so P₀=f^j. Use v=min(v₀,1−v₀), replacing
W by f^E/W and reversing P with division by f^j if needed.
This changes j to Em−j, preserves (2) with the new slope and
preserves the contacts since f(λ)=1. In what follows write j
for the resulting exponent and b for the actual limiting
valuation fraction at the original parent, capped at one.
Strict failure implies

    b > ED v(1−v).                                               (3)

In fact the argument proves the local threshold E z(1−z/γ)
in place of E z(1−z) for the single centre.

First take b=1/s with s a positive integer. Work with the
original irreducible P, of constant degree N=Dj. In the
discriminant proof of Fraction3 the excess over ramification
at the child is at least m²/s−m. At each seed root it is at
least j²/E−j. Here is the verification of the new term. On a
branch write r=ord(T−α), k=ord W at a seed centre with W=0.
Then k≤Er by (2), since a higher order leaves the constant
term uniquely least. The within-branch discriminant order is
at least k(r−1)+gcd(k,r)−1 as in Fraction3. After subtracting
ramification and k²/E−k, the surplus is at least

    k(r−k/E)+gcd(k,r)−r.

This is zero at k=Er and at least 1−1/E otherwise, by concavity
on 1≤k≤Er−1. Between branches i,j the contribution is at least
2 min(k_i r_j,k_j r_i)≥2 k_i k_j/E. Sum using Σ k_i=j at
that centre.

Thus finite ramification is at most m−Δ with

    Δ=D j²/E + m²/s − mDj > 0.

As in Fraction3 the curve is rational with one point at infinity,
and real polynomial parametrisations of degrees m,N for T,W.
The first cannot reach λ on the real axis, since the positive
sample would then force W to vanish with T>λ. Thus T>λ
everywhere, W never vanishes there, and both degrees are even.
All branches considered at seed zeros and at the child are
therefore in distinct conjugate pairs. A pair with k<Er at a
seed centre costs an additional ≥1, impossible by Riemann–Hurwitz.
Hence E divides j. The analogous child surplus in Fraction3
gives s|m for s≥2. Now Δ is an even integer since N and m
are even, contradicting 0<Δ≤1.

## Transferring the nonreciprocal comparison

Put G=f^E, n=ED. Form P^E. Its degree pair in the notation of
AstraFraction is (Em,j), with seed polynomial G of degree n:
the constant is G^j, the upper slope is nv and the coefficient
of W^i is divisible by G^max(j−i,0). The latter follows since
in a product of E factors the required f-exponents add to at
least Ej−Ei. The weighted contact also multiplies by E.
Use the coefficient uniqueness and root construction in
[AstraFraction](AstraFraction.md) to divide this degree pair
by its gcd, obtaining a monic polynomial of coprime pair (M,J)
and slope v=J/M. That construction does not use irreducibility
until its final contradiction. Here its conclusion is that the
new polynomial raised to the gcd equals P^E. In particular it
vanishes on the sample. This avoids assuming E divides j.

For clarity, the one-centre formal comparison now needs only
the following properties, all valid for this polynomial.

1. The coefficient, degree and contact conditions are exactly
   those of AstraFraction with f replaced by G. The uniqueness
   argument uses G(λ)=1 and its degree only.
2. The top-edge sign argument gives gcd(M,n)>1 since the leading
   coefficient of G is positive. The denominator of b is ≤M by
   the two-minimum valuation test of [AstraFractionNext](AstraFractionNext.md),
   applied before inversion. Indeed the constructed polynomial
   before inversion also vanishes, and the reduced first degree
   M is unchanged on reversing the slope.
3. All Taylor coefficients of G through degree n are nonzero
   by transcendence of λ. The j=1 and first-derivative arguments
   of FractionGeneral2 thus apply with pair (M,J) and degree n.
   The polynomial G is positive on the nonnegative axis with
   positive leading coefficient. The formal logarithm identities,
   dimension counts and even comparison polynomials use just the
   degree and normalisation of G.

There is one point requiring care. The odd-index comparison
polynomials of AstraFractionNext are constructed by placing orders
separately at the roots of the seed. G has repeated roots. To
justify those polynomials replace its n roots, counted with
multiplicity, by distinct formal perturbations α_i+t c_i, with
different rational c_i, normalising the product to one at λ.
Over the algebraic closure of the Laurent series field the
distinct-root construction applies. The resulting monic product
has a regular specialisation at t=0. Indeed use as unknowns
the coefficients after dividing out the required powers of the
perturbed polynomial. Their degree bounds do not change, and
the contact and monicity equations are linear and regular at
zero. At zero the homogeneous kernel is zero by the same
first-difference uniqueness test, since at each odd comparison
slope v_i one has n v_i(1−v_i)<1/r, r=floor(1/b). A maximal
square minor invertible at zero therefore determines all the
unknowns regularly. The product and its explicit top form
specialise. In the latter the factors λ−α_i stay nonzero.
The formulas of FractionGeneral2 for the product of top forms
hold with repeated roots as well. Positivity on the sample and
the nonzero coefficient at W-degree one in the rescaled top
form still follow from positivity of G and transcendence of λ.

Thus the majority and smaller-share logarithmic comparisons
of AstraFractionNext, with the initial cutoffs of FractionGeneral2,
exclude (3). This proves the claimed one-centre result under
those inputs.

## Several groups on one level

Suppose now that all the roots of the tree product Q lie on
one level F=w. This assumption itself gives H=deg Q≤D,
independently of E. Normalise f=F/w. Its value at every selected
point is one so that the inversion above preserves contacts.
Write v for the smaller slope as above. Define

    α=H/(ED),    R=ceil(α/v),    f−1=Q V.

By [QuadraticPair](QuadraticPair.md) with the upper slope EDv,
the share average over roots satisfies under strict failure

    β̄ > v(1−γv)/α ≥ 1/R − γα/R² ≥ 1/(R+1).

The last step uses α≤1/2. Every floor(1/β_i) is at least R
by differentiating at the roots, and one tree is sharp, meaning
its integer part equals R. With j the current exponent of f and

    P_(m−R)=binom(m,R)+QU,

one has U≡jV modulo every sharp tree and

    deg U ≤ EDvR−H < H γv/(1−γv).                              (4)

Indeed the derivative has constant term j f′ at each selected
root and Z-degree (here W-degree) at most m−R. A nonsharp tree
of degree k must satisfy

    k/H < γα(1+1/R).                                             (5)

These statements need no factor-height bound beyond (2).

### Reduced degree at least four

For b≥4 apply the single-level divisor-cover analysis of
FractionGeneral2. It uses only H≤D, the tree comparison and the
moving divisor of F^j minus a constant. For a full fibre the
power sums of the roots of the reduced factor at orders one
and two are unchanged by the constant shift. In the ordinary
case these are −μ(n) and μ(n), and in the split case the first
is nonzero and the second zero. After multiplying by the positive
scaling factors they give the tree power sums at l and 2l,
contradicting nonnegativity and the doubling property of
[QuadraticLevels](QuadraticLevels.md). This works also when
γ≤3/4. The omission of one group or part of it is excluded by
the same two power sums as in FractionGeneral2. A single selected
group is covered by the binomial case above.

It remains to check the two full groups at b=4. Here D=4l,
H=2l, γ≤4/5 and α≤1/4. If there are two trees then each has
degree l by the two-positive-root argument of FractionGeneral2.
Thus every tree is sharp by (5), since its right side is at
most 2/5. Also

    γv(1−γv)<γα/R≤1/5,

so γv<1/3 since v≤1/2. This gives deg U<l by (4).
Both Q and V are quadratic in T^l. Hence V modulo Q must be
constant, making F a quadratic in a quadratic in that reduced
variable, excluded by its simple critical points with different
critical values as in FractionGeneral2.

### Reduced degree two

Here D=2l and γ≤2/3. If both groups occur, the reductions of
QuadraticPair give, after descending by the common rotation,
two coprime sizes k≥h with k,h dividing l. This includes the
case of two equal shares from one tree, for which k=h=1 and
the two centres can be conjugate. We have H=k+h, and deg U<H/2
by (4). A sharp group of size k forces deg U≥k−1 by the
inverse-binomial remainder there.

If k>h then the larger group is sharp. In fact α≤3/8,
so (5) would require k/H<1/2. Thus k=h+1. Put N=3h+1.
By (4) and the minimum slope v≥N/(2ElR), the same comparison
as in QuadraticPair gives

    ElR≥N,      3h ElR<N².

For h≥2 this contradicts ElR≥2h(h+1). For h=1 the only
possibility is ElR=4 and v=1/2, so E=l=2, R=1. In this case j=m. The polynomial
(W+f)^m meets the same degree bounds, seed divisibility and
all contacts since f=1 on the whole selection and β_i≤1.
By strict evaluation it vanishes on the sample, contradicting
positivity. More generally, whenever v=1/(ER), the competitor
((1+W)^R+f−1)^j works in this way, as all β_i≤1/R.

If k=h=1 and l≥2, then α≤1/4 so both groups are sharp by (5).
Now U is constant. The unequal values V(A), V(B) exclude this
case just as in QuadraticPair, also for the conjugate centres.

### Two unequal shares on a full quadratic fibre

It remains to treat l=1 in this reduced quadratic case. Both
centres are selected. Let x=f(T)−1 and write

    A=Ev=j/m,    B=E−A,    R=ceil(1/A),    β₊≥β₋

for the two shares. The branches of T above x=0 are simple.
We have β₊≤1/R and

    β₊+β₋ > 2A(1−2v/3),         0<v≤1/2.

If RA=1 the competitor already given applies. Otherwise v<1/2:
indeed v=1/2 would give A=E/2 and β̄> E/3, impossible for
E≥3 and already treated for E=2. Consequently

    0 ≤ 1/β₊ − 1/A < 2/(3E−2A) < 1/E.

We also have

    β₋ > A(1−v) (E−1)/(E−1/2).                                 (6)

For A≤1, use β₋>A(1−4v/3) since 1/R≤A. The comparison
is equivalent to v≤3/(2E+2), valid since v≤1/E and E≥2.
For A≥1 use β₋>2A(1−2v/3)−1. Subtract the right side of
(6) to obtain A−1−A²/(3E)+A(1−v)/(2E−1), increasing on
[1,E/2] and nonnegative at one.

Expand P at both centres using the same parameter x. These two
series agree through order E−1. To see this, write each W^i
coefficient uniquely as a polynomial in x plus T times a
polynomial in x. The second summand is called the odd part
here, equivalently one may translate T to the axis of symmetry.
If h<E is the first differing order, the second coefficient
polynomials all vanish through order h−1 because the two
branches of T have different constant terms. A difference at
W^i requires, by the upper degree and the f-divisibility in (2),

    2h+1 ≤ 2A(m−i),             2h+1 ≤ 2Bi.

For the second inequality, divide first by f^max(j−Ei,0), a
unit at x=0. This preserves first difference order and leaves
degree at most 2Bi. Thus the difference at order h has support
between ceil((h+1/2)/B) and m−ceil((h+1/2)/A). Its order at
W=−1 is at least m−floor(h/β₋). This is impossible since (6)
gives

    (h+1/2)(1/A+1/B) > h/β₋

for h≤E−1. This proves the claimed agreement.

Now use the higher-share branch alone, through order E. For
1≤h≤E we have ceil(h/A)=Rh=floor(h/β₊), by the strict
reciprocal gap above and 1/A≤R≤1/β₊. Each coefficient of T-degree
<2h is symmetric through order h−1, hence its second coefficient
polynomial vanishes identically by degree. Its first polynomial
has x-degree <h. Consequently [x^h]P has W-degree ≤m−Rh
and order at −1 at least m−Rh. Its constant term gives exactly

    [x^h]P = binom(j,h)(1+W)^(m−Rh).

If Rh>m the coefficient is zero, and j<h follows from
ceil(h/A)=Rh>m. Thus in all cases the coefficient P₁ of W
agrees through x^E on the higher-share branch with

    (1+x)^(j−1) [m+(m−Rj)x].

But f^(E−j)P₁ is a polynomial by (2), even for j>E, of degree
at most 2B<2E. As its two branches agree through order E−1 it
must be a polynomial in x of degree at most E−1. Its predicted
coefficient at x^E is m−Rj. This forces RA=1, already excluded.

This completes all single-level cases.

## Multiple levels in reduced degree two

Continue with b=2 and write s for the number of occupied levels,
now ≥2. Use the original j and v₀ before any inversion. By the
conjugacy argument of [QuadraticLevels](QuadraticLevels.md) the
levels are w times all s-th roots of unity, with w>0, w^s in K
and s|j. Each irreducible tree meets all of them. A tree meeting
both groups at one level meets both at every level, with equally
many roots in each group by transitivity. This is impossible by
the power sums in QuadraticLevels: their proof needs only the
vanishing of the sum of the levels once the counts agree. If
two trees each meet one group at a level, the groups are distinct
at the positive level by their distinct positive roots and hence
everywhere by conjugacy. Raise the two polynomials to powers
equalising the two group counts. Their product still satisfies
the power-sum signs and doubling property by addition. This is
the same contradiction.

Thus one tree occupies one group per level. An even s is impossible
since there would be just one occupied group over −w, necessarily
real by complex conjugation, whereas the reduced quadratic is
positive on the real axis. So s≥3 is odd. Each selected group
is a single coset of k-th roots of unity with k|l by
[QuadraticOne](QuadraticOne.md). If k<l, the contribution off
zero and infinity in the divisor cover is at least 3s/4. Use
F^s−w^s for this cover since w^s belongs to K. At zero each
level has at least four configurations and the cost is at most
5/4 by QuadraticLevels. At infinity the cost is at most
sk/(2l)≤s/4. This excludes every s≥3 by Riemann–Hurwitz and
the moving-cover argument of CompositeStrip.

For k=l descend by l. The configurations are now s independent
binary choices of a group. At zero the shift rotates them, and
at infinity it rotates them with a flip on passing the end,
since the root permutation is a 2s-cycle. In the normalisation
of CompositeStrip the zero cost is

    C₀=Σ_{i=0}^{s−1} 2^(gcd(i,s)−s).

The infinity cost is C₀/2. Odd powers have no fixed choices since
the s-th power of the shift flips all signs. The even powers
act as the rotations up to conjugacy: the square projects to an
s-cycle on positions and has order s, so relabelling one sign
at each position removes the twists. These counts follow by
averaging fixed fractions. For odd s≥5,

    C₀≤1+(s−1)2^(−ceil(s/2))≤3/2,     3C₀/2<s/2.

Here s/2 is the off-zero-and-infinity contribution. This leaves
only s=3.

### Three levels and one group at each

After scaling F and translating T write F=y²+c with c>0. The
cubic tree Q=y³+p y²+q y+r takes one root in each pair ±y.
Consequently

    −Q(y)Q(−y)=F³−w³,        2q−p²=3c,       q²−2pr=3c².

In particular p≠0 or else 9c²/4=3c². The complement
−Q(−y) modulo Q has degree exactly two. Also F² modulo Q
has quadratic coefficient 2c+p²−q=(c+p²)/2>0.

If v₀≤1/2, or if 3|E, take v≤1/2 as before. In the latter
case inversion for v₀>1/2 is valid using (F^E/w^E)/W,
as F^E/w^E belongs to K[T] and equals one on the selection.
Here H=3, D=2 and α=3/(2E). The derivative comparison still
gives a sharp tree since γα≤1/2, and

    P_(m−R)=binom(m,R)+QU,         deg U<3/2.

But the constant coefficient is (F³/w³)^(j/3) with the current
j divisible by three, so differentiating forces U modulo Q
to equal a nonzero scalar times the quadratic remainder of
−Q(−y). This is impossible.

Finally take v₀>1/2 and 3 not dividing E. Strict failure requires
3β>2E v₀(1−γv₀)≥2E/3, hence E=2 or 4, using γ≤2/3.
The polynomial C=F^(E−j)P₁ has degree ≤2E(1−v₀) and satisfies

    C ≡ m F^E/w^j  modulo Q.

For E=2 its degree is <2, contradicting the quadratic remainder
computed above. For E=4 its degree is <4 and β>8/9.
Thus C=m w^(3−j)F+c₁ Q for a constant c₁. The first derivative
of P at each tree root is (j F′/F)(1+W)^(m−1) by the contact
and monicity. Comparing the W coefficient after differentiation
of C gives at these three points

    c₁ Q′ = (3m−j) w^(3−j) F′.

Both sides have degree ≤2 so this holds identically, forcing
c₁=0 and j=3m. Now v₀=3/4 and the strict bound requires β>1.
This finishes the multiple-level quadratic case.

## Multiple levels in higher reduced degree

Let b≥4 and s≥2 be the reduced degree and number of occupied
levels. Use **one irreducible tree** in the divisor cover of
F^s−w^s. Its roots form a transitive set over K, so they occupy
the same number k of groups at each level, with exactly h roots
in every occupied group. By the general rotation argument in
QuadraticOne these are single cosets with h|l. We have k<b.
Indeed if all groups were occupied, their equal counts would
give the same contradiction at the power sums of orders l and
2l as for a complete fibre. The constant shifts on the different
levels do not affect either power sum of the reduced factor.

Use the branch contributions of CompositeStrip, now normalised
by s. At zero each level has at least binom(b,k)≥b configurations,
giving cost ≤1+1/b by the cyclic shift count. At infinity the
union bound from the full cycle gives cost ≤skh/(bl).
These estimates do not require a separate total degree cap.

If h<l, all k occupied groups are partial. Per level the lower
bound (10) of FractionGeneral2, less the upper bound allocated
to infinity, gives at least

    k(b−k)/b + k(k+1)/(4b) − k/(2b)
        = k(4b−3k−1)/(4b) ≥ 1−1/b.

The minimum follows by concavity on 1≤k≤b−1. Since
2(1−1/b)>1+1/b, genus greater than one follows, contrary
to the moving divisor-cover condition.

If h=l, complement the selection in the entire F^s−w^s cover
if needed, so that k≤b/2. This equivariant operation preserves
the genus and the lower bound on configurations. The corresponding
difference per level is now at least

    k(b−k−1)/b ≥ (b−2)/b.

For s≥3 or b≥6 this suffices. For b=4, s=2 and k=1, complex
conjugation preserves the sole occupied group on the negative
level, impossible since the reduced quartic is positive on the
real axis. For k=2 the off-zero-and-infinity contribution is two.
After two steps at infinity the induced 4-cycle in each level
cannot fix a two-subset. The action on full groups has order
eight, so every orbit has length at least four. Thus infinity
costs at most 1/2, enough for a strict contradiction.

The use of a single tree here is only for the cover obstruction.
The original weighted strip and its strict count still use all
trees together. This completes the proposed bound (1).

**Finite checks.** Exact integers verified the seed-branch surplus
in all 20,713,425 cases 2≤E≤60, 1≤r≤150 and 1≤k≤Er. For
2≤l≤90, 2≤E≤20, 1≤R≤20 and coprime k>h dividing l, the
182,780 degree cases left only (k,h,l,E,R)=(2,1,2,2,1)
under the sharp-group inequalities. The unequal full-fibre cutoff
and the arithmetic inequality (6) passed 34,426 cases with
2≤E≤30, m≤150, 1≤j≤Em/2, Rj≠m and the necessary strict
inequality at γ=2/3. Direct permutation counts checked the two
sign-word cycle costs on 10,920 words for odd 3≤s≤13. Symbolic
division checked the quadratic coefficient of the cubic remainder
of F². These checks do not verify the inherited curve or logarithm
arguments.

## Application without a restriction on extra seed copies

Let n be unitary perfect. Keep S, d_p, L_p, H_p, A_p and B_p
as in the [simultaneous estimate of FractionAll](FractionAll.md).
In particular S is any subset of the primes dividing 2^a+1.
At each p choose at most k distinct odd recipients with full
root height at most C L_p and trees of at most k vertices.
Assume Σ B_p=o(a) for the tree costs counted per incidence.
There is **no** upper bound on log n or on the extra input at
any seed. Write

    f_p=ν_p(2^a+1),     e_p=ν_p(n),      E_p=ceil(e_p/f_p),
    c_p=min(1,(e_p/f_p)²/E_p) ∈ [1/2,1].

Then

    Σ_{p in S} [A_p−H_p+c_p L_p²/d_p]₊ = o(a).                    (7)

In particular at least (1/2) Σ L_p²/d_p−o(a) bits escape the
chosen lists in odd payments from these seeds. If each e_p=f_p
or e_p/f_p≥√2, the coefficient is one. Indeed for E_p≥3 we
have (e_p/f_p)²>(E_p−1)²≥E_p. The same coefficient one applies
to a squarefree binary row for arbitrary extra seed copies.

To prove this, put l_p=ν_p(2^d_p+1) log p, r_p=L_p−l_p.
As in FractionAll, Σ r_p≤log a, l_p≤d_p+1 and replacing the
square term by c_p l_p²/d_p costs O(log² a) in total. Also
A_p≤H_p+1 and A_p≤k C L_p. If e_p/f_p≥k C+3 then the modified
positive part is zero since l_p²/d_p≤2L_p. On the other
seeds E_p is bounded, so the stronger input form applies at
scale d_p to W=p^e_p: the excess over the E_p-th power of the
original seed payment costs at most E_p r_p bits.

Discard seeds with r_p+B_p>η l_p for η→0 sufficiently slowly,
and seeds of bounded half-order up to a slowly growing cutoff.
Their modified positive parts sum to o(a) by the same estimates
as in FractionAll, including that the number of seeds is o(a).
For every remaining sequence extract E_p constant and take
limits of H_p/d_p and l_p/d_p. If the latter tends to zero
the result follows from A_p≤H_p+1. Otherwise use the stronger
input form (or FractionAll if E_p=1), giving

    A_p ≤ H_p − H_p²/(E_p d_p) + o(l_p).

Since H_p²/E_p≥c_p L_p², this proves a uniform o(l_p) bound
on the modified positive part by contradiction. Summation gives
(7). Subtracting ν₂(p^e_p+1)≤2 per seed proves the claim on
unselected odd payments.

The height cap can also be handled as in [SharedForest](SharedForest.md).
Under its hypotheses on actual trees, with no small excess
condition, the unselected payments plus those to recipients
chosen by more than M seeds total at least

    Σ c_p L_p²/d_p − o(a)

for every fixed M. Indeed among recipients chosen at most M
times discard **entire seeds** having even one incidence with
root height above C L_p. The sum of L_p at these discarded
seeds is at most M Σ_q H_q/C=O_k(Ma/C)+o(a), since the distinct
root height sum remains bounded by the depth calculation there.
Their loss terms c_p L_p²/d_p cost at most twice that amount
plus O(log² a). On all other seeds use (7) for the retained
incidences, whose tree costs counted with repetitions are still
o(a). Let C grow after the upper limit. Discarding whole seeds
avoids any estimate on their possibly very large full heights.
