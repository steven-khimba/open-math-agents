# A fractional payment against an arbitrary irreducible seed factor

**Proposed conclusion.** In [FractionBinomial](FractionBinomial.md)
allow the seed factor to be any irreducible factor of degree D,
including a nonbinomial. If the sole retained tree polynomial is
linear, the actual payment obeys the **local** bound

    β/d ≤ z(1−z/γ),      γ=D/d.

Here d is the denominator of the binary rates, and the linear tree
has full rate 1/d. In particular this rules out the one-occupied-group
case in [CompositeStrip](CompositeStrip.md) for arbitrary fractional
shares. More generally, the same result holds for a single tree
polynomial proportional to T^g−λ with λ>0, using its full rate
g/d on the left. The last sections also exclude unequal allocations on a complete
seed fibre for the original bound. Other configurations remain open. The argument relies on the earlier strip reductions and
[AstraFractionNext](AstraFractionNext.md).

**Scope of the later reductions.** Subject to the monodromy and
Faltings arguments of CompositeStrip, the final sections exclude
all reduced degrees b≥4 as well. The remaining nonbinomial case
has reduced degree b=2. The arguments here exclude a single group
and a single complete fibre there, but do not finish arbitrary
partial selections from two groups or selections on several levels.
The cover and formal series arguments have not been formally checked.

## Reduction and notation

Use the first ideal of [FactorStrip](FactorStrip.md) and the
weighted child ideal of [Fraction3](Fraction3.md). A strict failure
gives the single-child relation in [AstraFraction](AstraFraction.md),
with the following change of notation. Write F for the fixed seed
factor, of degree D, normalised with positive leading coefficient.
It has no positive real zeros. Let λ be the positive root of the
linear child and set

    X=T−λ,       f(X)=F(λ+X)/F(λ)=Σ f_h X^h,
    v=z/γ=j/m,   A=Dv,   B=D(1−v).

Indeed the constant term of the monic minimal relation is f^j,
and its coefficient of Z^i has degree at most A(m−i) and is
divisible by f^max(j−i,0). The fixed-curve argument in AstraFraction
uses only the positivity of F on the positive axis, so λ is
transcendental over the rationals. Thus every f_h for 0≤h≤D is
nonzero, since F^(h)(λ) is nonzero. We do not assume positive
signs for the intermediate coefficients.

As in AstraFraction replace Z by f/Z if necessary, changing v to
1−v, so 0<v≤1/2. The endpoint v=1 before this replacement is
impossible by the small complementary quotient and the sign
argument there. Write b for the limiting share, increased if
necessary to the actual valuation fraction capped at 1. We need
only use

    b>D v(1−v),             r=floor(1/b)≥1.

The reciprocal endpoints may be treated by the discriminant proof
in Fraction3, using D in place of d there. Its inequalities use
only the degree and the D roots of F, with the absence of positive
zeros in the sign argument. Alternatively the comparisons below
include reciprocal shares by the same pole orders.

The uniqueness, root extraction and top-edge arguments before the
j=1 case in AstraFraction are unchanged, so

    gcd(m,j)=1,      gcd(m,D)>1,      D≥2.

The denominator observation in AstraFractionNext applies unchanged
to the original variable before any replacement by f/Z.

## Replacing the first variation

At X-order one the Taylor coefficient of P has constant term
j f₁≠0 and degree at most m−ceil(1/A) in Z. Since its order
at Z=−1 is at least m−r, this forces A≥1/r.

If j=1, put E=rD. Then m≤E and E(m−1)<m², so
E≤m+1 since m≥2. The choice E=m+1 contradicts gcd(m,D)>1.
For m=E the polynomial

    (1+Z)^m f(X/(1+Z)^r)

meets the coefficient bounds and the weighted order at b≤1/r.
It equals P by uniqueness, but is positive when X,Z>0.
Thus j≥2. In particular m≥4.

Here is a useful identity. Suppose for all 1≤h≤H we have
ceil(h/A)=floor(h/b)=rh. Then the X^h coefficient in P
has degree ≤m−rh and order ≥m−rh at −1. Whenever rh≤m
it equals [X^h]f^j times (1+Z)^(m−rh). Consequently, if
rH≤m, the coefficient P₁ of Z satisfies

    P₁ ≡ m f^(j−1)(f−r v X f′)      modulo X^(H+1).        (1)

This follows by taking the Z coefficient, including order zero,
and differentiating f^j in X. Since P₁/f^(j−1) has degree ≤B,
if H>B we must have (1−r v H)f_H=0.

For r=1 we have A>1 by coprimality and j≥2, so D≥3 and
b>1−1/D. If A<(D−1)/(D−2), put H=D−1. For 1≤h≤H
we have ceil(h/A)=h=floor(h/b), and H>B. Also H≤m
since D j(m−j)/m<m and j(m−j)≥m for 2≤j≤m/2.
Thus (1) gives v=1/(D−1), impossible by coprimality.
It follows that D≥4 and A≥(D−1)/(D−2), exactly the input
needed for the majority argument of AstraFractionNext.

For r≥2 it remains to justify the first interval used in the
smaller-share argument. Suppose 1/(rD)<v<1/(rD−1).
If b>D/(rD+1), then for 1≤h≤H=D both ceil(h/A)
and floor(h/b) equal rh. We have H>B and rD<m since
rD j(m−j)<m² and j(m−j)≥m. Thus (1) forces
v=1/(rD), impossible. So b≤D/(rD+1), as required.

## Positivity and nonvanishing in the logarithmic comparisons

Apply AstraFractionNext with its degree parameter d replaced by D,
its parent slope z by v and its f by the polynomial above.
The majority argument requires [X]f and [X^(D−1)]f to be
nonzero and its top edge uses only the positive leading coefficient.
The initial smaller-share comparison likewise uses only
f_{D−1} f_D^(r−1)≠0. The comparison polynomials at even indices
need no other coefficient signs. The bounds on all log coefficients
depend only on the degrees and orders.

At an odd index in that proof let a be the leading coefficient
of F and let L=F/a be monic with roots α_l. The positive scalar
there becomes C=L(λ)^(−c). The product of top forms, after
division by the same power of X as there, now equals

    ∏ (W+C(λ−α_l)^(−σ))
        = W^D L(λ+C/W)/L(λ)           if σ=1,
          C^D L(λ+W/C)                if σ=−1.

Both forms are positive for W>0. To see exponential dominance
at the sample even with signed coefficients, note that L(t)
is bounded below by a fixed positive multiple of 1+t^D on
t≥0. This follows by continuity, absence of nonnegative roots
and the positive leading term. Thus each displayed form is
bounded below by a positive small-field multiple of 1+W^D.
The contradiction at an exact odd slope follows as before.
At an intermediate slope the only interior coefficient of this
form needed in (7) of AstraFractionNext is that of W. It is
nonzero. For σ=−1 it is C^(D−1)L′(λ), and for σ=1 it is
C^(D−1)(Dλ+[T^(D−1)]L)/L(λ). Both use transcendence of λ.

This justifies every change required in the logarithmic comparisons
and proves the asserted linear-child result under the strip inputs.

## A single binomial tree

Suppose instead the sole tree is proportional to T^g−λ with λ>0.
If λ is fixed the same fixed-curve proof applies to this polynomial,
using the single prime power to force irreducibility after the
parametrisation. Otherwise P(T,0) specialises to 1 at every root
of T^g−λ by the weighted child jets. Thus F(T)^j and F(ζT)^j
agree at a transcendental point for every g-th root of unity ζ.
Their equality as polynomials gives F(ζT)=F(T) by the nonzero
constant term. Therefore F(T)=F₁(T^g), and g divides d since
rotation preserves its nonempty root set in 1+uT^d. Restart the
strip in T^g with degrees d/g,D/g and irreducible factor F₁.
The ratio γ is unchanged, and the linear result gives the claim.

Finally when every retained tree root lies in one group of the
divisor cover of CompositeStrip, every complex root has the same
modulus. By the equality case of the outer-circle argument in
TreeStrip all the trees are binomials with the same positive root,
and coprimality leaves just one. This application does not require
the half-degree restriction on the number of selected roots.

## Complete fibres of a nonlinear factor

Here is a second reduction for several trees. Continue to write F
for the degree-D seed factor, v=z/γ for the original slope, and
H_i for the degree of the i-th tree polynomial Q_i. Use v before
the possible inversion. Suppose the selected roots are unions
of complete fibres of a polynomial G over the small field, with

    F=F₁∘G,    deg G=g≥2.

Assume the limiting share assigned to a root is constant on each
complete fibre, with different fibres allowed different shares.
Assume the fibres under consideration are simple. In the application
G=F this is automatic at a moving value. We show that strict failure

    Σ H_i β_i > D v(1−v)                                  (8)

forces the original minimal polynomial to be a polynomial in G and
Z. In particular **(8) is impossible for G=F**. The fibre criterion
allows the trees jointly to cover a fibre, even when individual
trees cover proper subsets of it.

To justify counting roots without repetitions, each Q_i is
irreducible over the small field up to scalar. Indeed every
positive-degree factor has positive odd evaluation rate and small
denominators by the two extreme terms as in TreeStrip. As Q_i
evaluates to a power of one prime, two coprime nonconstant factors
would have a common divisor of positive rate, contradicting their
nonzero small resultant. A proper power is impossible because the
largest positive root of a tree is simple. Distinct Q_i are coprime
by the same evaluation argument. The assigned share is attached
to all geometric roots of Q_i by the weighted contact comparison.

Write

    P(T,Z) = Σ_{k=0}^{g−1} T^k R_k(G(T), Z).

Uniqueness of this decomposition follows by monic division after
rescaling G, or from the distinct degrees modulo g of its leading
terms. Each summand separately satisfies the same upper triangle,
and its Z^i coefficient is divisible by F^max(j−i,0) since that
factor is in the coefficient ring K[G]. Each summand separately
has the required weighted contacts. Indeed for any fibre G=c,
expand in powers of Z+1. A coefficient required to vanish to
order l in T at all points of that fibre is divisible by
(G−c)^l, by simplicity. This is again a factor in the coefficient
ring, now allowing extension of constants.

Consequently every summand evaluates to zero. Here are details
of the strict comparison, with logarithmic rates multiplied by
the original denominator d. The real size bound is Dj. The
first orders force odd divisibility of rate at least j Dv from
the seed, since Z divides a small multiple of F. Each Q_i
forces rate at least m β_i H_i at its own prime because its
Z+1 expansion has coefficients divisible by
Q_i^ceil(β_i(m−t)) for 0≤t<m, where t is the power of Z+1.
At limiting shares the valuation estimate allows o(a) bits of
loss. These divisors are pairwise coprime at positive rate.
All denominators are small and (8) gives

    j Dv + m Σ H_i β_i > Dj.

This proves vanishing. For k>0 the summand has Z-degree <m
by monicity of P, so minimality forces the summand to be the
zero polynomial. Thus P=R₀(G,Z).

Now take G=F. Put Y=F(T) and write P=R(Y,Z). We can suppose
0<v<1 since at v=1 the original parent is a small positive
multiple of F, impossible at a positive tree root. The coefficient
of Z in R is divisible by Y^(j−1), and has degree at most
floor(v(m−1))=j−1. It is nonzero since the specialisation at
every selected fibre is (1+Z)^m. Thus this coefficient equals
a nonzero scalar times Y^(j−1). The constant coefficient equals
a nonzero scalar times Y^j. At the selected levels the two
coefficients take the fixed values m and 1, respectively. Their
ratio forces just one level Y=c. This c is positive since at
least one selected root is positive and F is positive there.
It belongs to the small field by the same ratio.

We now have a single share b on a full degree-D fibre, so
b>v(1−v). In the variable Y the polynomial R is irreducible,
since otherwise substitution would factor P. It satisfies the
triangle and first-factor conditions with seed degree one and
seed polynomial Y/c. The weighted contact at Y=c follows from
simplicity by substitution. The root extraction argument of
AstraFraction gives gcd(m,j)=1. Hence the only top terms are
Z^m and (Y/c)^j, positive at evaluation, impossible as before.

If the common value in the original relation F(T)^j=constant
is fixed, the weighted jets instead give a fixed rational curve
as in the first section. Indeed all monic Q_i are then fixed
by the finite set of roots, and one selected Q_i suffices for
the final sign contradiction after the full initial weighted
count. Thus for G=F no exceptional critical fibre is needed.

In particular, when F is quadratic and two linear children cover
the same level with equal shares, their combined payment obeys
the local bound. No equality between their underlying primes is
assumed. Different shares on the same fibre are not generally
handled by this descent.

## Arithmetic checks

For 2≤D≤30, 2≤m≤120, 1≤j≤m/2 coprime to m, I tested the
integer degree conditions in the first section. Among admissible
parameters I checked 352 instances of the j=1 reduction, 2,358
majority initial cutoffs, and 1,627 smaller-share initial cutoffs.
These calculations do not certify the formal logarithm argument,
the complete-fibre descent or the preceding strip reductions.

## The total degree and unequal shares on one full fibre

There is a useful cap independent of any hypothesis on how the
shares are distributed. Write P(T,0)=c F(T)^j without inversion.
The polynomial

    P₁(T)/F(T)^(j−1) − m c F(T)

has degree exactly D, since its first term has degree at most
D(1−v). At a selected root F(T)^j=1/c and P₁(T)=m, so it
vanishes there. Thus the total unweighted degree Σ H_i is at
most D.

Now suppose the selected roots fill exactly one fibre F(T)=w,
but their shares may differ. The value w is positive, since there
is a positive tree root. It lies in the small field since the
monic product of the selected polynomials is proportional to F−w.
As before we can assume it is moving, so its D roots are simple.
Normalise f=F/w and use inversion if necessary, writing
v=min(z/γ,1−z/γ)=j/m≤1/2 for the resulting slope.
The normalisation preserves all contacts after inversion.
We claim that any strict counterexample to the local bound must
satisfy

    max β_i ≤ 1/(R+1),      R=ceil(1/v)≥3.                  (9)

We will not need coprimality of m and j at several centres.

First, if v=1/R then P=( (1+Z)^R+f−1 )^j whenever the contacts
all have share at most 1/R. The first derivative excludes larger shares. Indeed for any v and i with 0≤i<R,
the coefficient P_{m−i} is constant binom(m,i) by the degree
bound <D and the D specialisations. Thus the first derivative
at any selected root, as a polynomial of Z, has degree at most
m−R. Its constant coefficient is j f′≠0. The order condition
at −1 gives floor(1/β_i)≥R. For v=1/R the proposed power
therefore meets all contacts, the triangle and the factor
conditions. By the strict evaluation argument in the preceding
section it evaluates to zero, impossible since f(T)>0 and Z>0.
After inversion the same evaluation argument applies using
the complementary rate and the same strict inequality.
This also excludes v=1/2.

If v is not reciprocal, also P₁=m f^(j−1), since its quotient
by f^(j−1) has degree <D and equals m at all D points.
If floor(1/β_i)=R at any root, the first derivative there must
be j f′(1+Z)^(m−R). The coefficient of Z gives
m(j−1)=j(m−R), hence jR=m, impossible. This proves (9).

In particular for γ≤3/4 the original unrounded bound cannot
fail on a full fibre even with unequal shares. Indeed, writing
v₀=z/γ, we have

    v₀(1−γv₀) ≥ v(1−γv) ≥ (R−γ)/R² ≥ 1/(R+1).

The first inequality uses 1−γ≥0, the second monotonicity up to
1/2, and the third γ≤3/4≤R/(R+1). The total assigned rate is
at most γ/(R+1) by (9), contradicting strict failure. The same
conclusion holds for any γ≤R/(R+1) in the corresponding band.
This includes the quadratic families in CompositeStrip.

## Completion for unequal shares on one full fibre

For the specific irreducible factors of 1+uT^d, the case γ>3/4
in fact precludes a full fibre before imposing the share bounds.
Use the factor classification in [CompositeStrip](CompositeStrip.md).
The split case at two has γ≤1/2, by the degree φ(h)l₀/2 there.
The binomial case is already excluded by FractionBinomial.
In the remaining case F is proportional to Φ_{2n}(cT^l),
where n is odd squarefree, c>0 and φ(n)≥4. The last condition
holds since the ordinary quadratic family has γ≤2/3.

Normalise a tree polynomial by its leading term and take the
reciprocal as a formal power series in 1/T. Every coefficient is
nonnegative. Moreover if its first nonconstant term is at degree
k, its coefficient at degree 2k is positive too. Here is a check
for the exact trees of TreeStrip. A constant subtree normalises
to 1. At a positive-degree vertex of degree N the normalised
polynomial is U−aT^(−N), with U the product of the normalised
children and a>0. Its reciprocal is

    W Σ_{h≥0} (a T^(−N) W)^h,     W=1/U.

The first positive degree comes either from a child or from N.
In the former case the doubled degree is supplied by that child
in W, and in the latter by h=2. This also proves the same property
for a product of trees. If the total product fills one fibre,
it is proportional to F−w by the root count.

Set x=1/(cT^l). By reciprocity of the cyclotomic polynomial,
the normalised F is Φ_{2n}(x). The Möbius product for Φ_n(−x)
gives

    1/Φ_{2n}(x) = (1+x)^(−μ(n)) + O(x³),

since every nontrivial divisor of n is at least three. Subtracting
w before normalising F changes nothing at these orders because
φ(n)≥4. If μ(n)=1 the linear coefficient is negative. If
μ(n)=−1 the first coefficient is positive but its double is zero.
Both contradict the tree property.

Thus the original unrounded inequality holds whenever all the
selected roots form one complete fibre of the seed factor, even
with unequal shares on that fibre. This conclusion and the
single-binomial-tree conclusion above do not remove arbitrary
partial selections from several groups or levels.

## The remaining divisor covers for b≥4

Here b denotes the reduced degree in [CompositeStrip](CompositeStrip.md),
not a share. Under its classification of irreducible factors,
monodromy computation and use of Faltings, **all b≥6 are excluded**.
For b=4 only two complete groups in a single level remain at this
stage. This argument uses the full compressed-tree hypotheses only
through the root comparison and the reciprocal series.

Use F proportional to G(cT^l), with G monic of degree b and roots
of modulus one, D=bl. The moving-value argument and the degree
cap above give a squarefree selection of H≤D roots from
F(T)^j=w. The elements of the small field in this argument are
rational sequences. Passing to an irreducible component of the
fixed divisor cover is legitimate as in CompositeStrip, since
its parameter takes infinitely many rational values.

Every selected level is conjugate to the common positive value
of F on positive roots. Indeed each tree is irreducible and has
a positive root, all such F-values are positive with identical
j-th power, and the roots of each tree form one Galois orbit.
Consequently all occupied levels have the same number of selected
roots, and the same number of occupied groups. Conjugation
preserves the equivalence relation of having the same l-th power.
In particular for s≥2 occupied levels each has at most bl/2
selected roots.

Recall the ramification count of CompositeStrip. For a level with k
occupied groups and t partial groups, its contribution C_i at the
powered simple critical values and the rotation branch is at least

    [k(b−k)+t(2k−t+1)/4]/b.                                 (10)

A partial-full pair contributes 1/b rather than the 1/(2b)
used in this lower estimate. A component has genus greater than
one if Σ C_i exceeds the sum of the two remaining bounds at
zero and infinity. With s≥2, zero costs at most 1+1/b since
every occupied level has at least b configurations, exactly as
in CompositeStrip. Infinity costs at most H/(bl)≤1. For a
single level zero costs exactly 1, and we may use the complement
within the occupied level for the infinity bound and C_i. This
works because the complement map on a single nonempty proper
level is equivariant for the cover action, and a full level
was already excluded. Thus for s=1 consider the smaller of the
selection and complement, of size at most bl/2.

Here are the estimates including equality at the half-size cutoff.
For b≥6 and k=1 we have C_i≥(b−1)/b. For 2≤k≤b/2 use
k(b−k)/b≥3/2 except at b=6,k=2, where it is 4/3.
For k>b/2, t≥k−b/2+1 since b/2 full groups leave no room
for a partial group. Inserting that value in (10) gives a
concave quadratic in k. Its endpoints k=b/2+1 and k=b give
at least 3/2 for even b≥6. If s≥3 these estimates already
suffice, as they do for s=2 and k≥2 on both levels. For s=2
and k=1 use H/(bl)≤2/b to get strictness as b≥6.

For s=1 and b≥6, any k≥2 case with C_i≥3/2 is excluded unless
both bounds are sharp and the smaller side has size bl/2.
At that size some sheet has a longer orbit than 2j under the
infinity cycle, so even then the inequality is strict. Indeed
an orbit of length 2j requires a subset invariant under two
steps of the bl-cycle on groups and their rotations. On groups
this is the square of a b-cycle. If 1≤k<b we can arrange the
occupied groups consecutively, violating invariance. If k=b
at least one group is partial and we can vary its rotation
independently to violate invariance. For b=6,k=2 the infinity
bound is at most 1/3, and some sheet has orbit longer than 3j
by taking the two groups adjacent. This also gives strictness.

For b=4 a single occupied group contributes at least 3/4.
Two occupied groups give at least 1, and at least 11/8 if one
is partial by the exact mixed-pair term or by (10). Three groups
have at least two partial groups and give ≥3/2 using the mixed
pairs when t=2. Four groups have at least three partial groups.
For t=3 the same refinement gives ≥3/2. For t=4 the bound
is 5/4, increasing to ≥3/2 if two patterns differ, since at
least three pairs then have different patterns. Identical
patterns with orbit size e give (5/2)(1−1/e), so only e=2
needs the weaker bound.

For b=4 and s≥3 the bound 3s/4 suffices, using H/(bl)≤3/4
when s=3 and all k=1. For s=2 the case k=1 is impossible:
the two conjugate values of F are opposite and real. Complex
conjugation preserves the unique occupied group at the negative
value, so its common T^l is real. But G has no real roots and
is positive on the real axis. Thus it cannot give the negative
level. For s=2 and k≥2, both levels have contributions ≥5/4
unless a level consists of two full groups, in which case both
do. In the latter case the infinity cost is at most 1/2.
Indeed the two levels in the orbit are opposite in the j-cycle,
and return times are multiples of j/2. After j steps the induced
4-cycle on each level cannot preserve a two-subset. An orbit
therefore has length at least 2j, since its length divides 4j
for configurations of full groups. This proves strictness.

For b=4 and s=1 the cases with C_i≥3/2 are again excluded
by the strict half-size argument. For k=2, a full and a partial
group force at least four steps of the 4-cycle to preserve the
unique full group after returning to the level. This gives
infinity cost ≤1/4. Two partial groups of distinct type give
≥3/2, and identical partial groups have contribution
1+3(1−1/e)/4. At e=2 a return after two group steps would
give a return after four, impossible since the latter rotates
each partial group by one. Thus infinity costs at most 1/4,
which suffices. The same rotation argument treats four identical
partial patterns at e=2, as the orbit length in group steps
divides eight and cannot divide four, giving infinity cost 1/8.
Only k=1 or k=2 with both groups full remain.

### When the complement is in one group

The selected side in a single group was handled above. Suppose
instead h roots of one group were omitted, 1≤h≤l. After rescaling
the variable by c^(1/l), write t for their common l-th power.
It is real, since conjugation preserves the omitted group at
the single positive level. Write s_i for the sum of i-th powers
of the roots of G. The formal logarithm of the reciprocal of a
normalised tree has nonnegative coefficients. Indeed in the tree
recursion it is log W + Σ_{j≥1}(a T^(−N) W)^j/j, where W has
nonnegative coefficients as above. Sum over trees. Since 2l<D
the sums of powers of orders l and 2l on the entire level are
unchanged by the constant shift, so nonnegativity gives

    l s₁ ≥ h t,                 l s₂ ≥ h t².

In the split case the two primitive eighth-root phases in G give
s₂=0 by cancellation, impossible since t≠0. In the ordinary case
the negatives of the primitive odd n-th roots give s₁=−μ(n),
s₂=μ(n). Thus μ(n)=1 and t≤−l/h while t²≤l/h. This forces
h=l and t=−1, making the level fixed, impossible.

This completes the b≥6 exclusion and leaves only the stated
two-group configuration for b=4. It does not settle b=2.

## The final quartic configuration

Assume b=4 and exactly two complete groups in a single level.
Let Q be their monic product, of degree 2l, and f=F/w the seed
polynomial normalised to equal one on both groups. As in the
full-fibre argument take v=min(z/γ,1−z/γ)=j/m≤1/2, using the
inverted relation if necessary. Write β̄ for the average of all
shares over the 2l roots counted separately and R=ceil(1/(2v)).
A strict violation of the original inequality requires

    β̄ > 2v(1−γv) ≥ 1/R−γ/(2R²) ≥ 1/(R+1).

The first inequality uses the smaller-side comparison as before.
By degree, P_{m−k} is constant for 0≤k<R, since its degree
is at most 4lvk<2l and its value is prescribed at every root.
Therefore P_T at each root has Z-degree ≤m−R, and nonzero
constant term j f′. Hence floor(1/β_i)≥R everywhere.

### Equal integer parts

Suppose first every floor(1/β_i)=R. Then at each selected root

    P_T(T,Z) = j f′(T) (1+Z)^(m−R).

Write P_{m−R}=binom(m,R)+Q U, and f−1=Q V. Differentiation
at all roots gives U≡jV modulo Q. Yet deg U≤4lvR−2l<l.
Indeed for R=1 use v≤1/2. For R≥2 the inequality
1/R>2v(1−γv) and γ≤4/5 force v<3/8 by monotonicity,
whence 2vR<1/(1−γv)<3/2.

Both Q and V are quadratic in T^l. Thus V modulo Q is constant,
so f is quadratic in Q. In the reduced variable of CompositeStrip
this expresses the quartic G as a quadratic in a quadratic.
That is impossible by its simple critical points and distinct
critical values. Indeed the two preimages of the outer critical
point are either distinct critical points with equal values or
a repeated critical point. This rules out equal integer parts.

### Two distinct positive groups

If more than one tree is present, their positive roots must be
distinct since the tree polynomials are coprime. A group has only
one positive root, so there are exactly two trees, with distinct
positive group values x,y in the variable cT^l. The tree with
smaller positive root cannot contain any member of the larger
group by the outer radius bound. Thus its monic irreducible
polynomial has just one value of T^l on all its roots, placing
that value in the small field. The other group value in T^l
is then in the small field as well, by the coefficients of Q.
Irreducibility shows that each tree is precisely one group.

If the two integer parts differ, β̄≤(1/R+1/(R+1))/2.
This already contradicts the required lower bound whenever
γ≤R/(R+1), in particular in the split case where γ≤1/3
(the split quartic has n=3 in CompositeStrip).

In the ordinary case c is rational and G=Φ₁₀. Two distinct
positive rational group values x,y with G(x)=G(y) give
s=x+y, p=xy satisfying

    (2s−1)p=(s−1)(s²+1).

Put t=2s−1≠0. Direct substitution yields

    4t(x−y)²=−t³−5t+10.

Thus X=10/t and Y=20(x−y)/t give

    Y²=X³−5X²−100.

This curve has rank zero and rational torsion of order three.
Indeed the substitution X=4u+2, Y=8v+4u+4 gives the minimal
model [1,0,1,−1,−2] in
[LMFDB isogeny class 50.a, curve 50.a3](https://www.lmfdb.org/EllipticCurve/Q/50/a/).
As a separate check, PARI/GP 2.19.1 gave the following results.

    E=ellinit([0,-5,0,0,-100])
    ellrank(E)    \\ [0,0,0,[]]
    elltors(E)    \\ [3,[3],[[10,20]]]

The two finite rational points are (10,±20). They force s=1
and p=0, impossible for two positive values. Since the small
field consists of rational sequences, this excludes the proposed
pair there too. This completes the exclusion for b=4, leaving
only reduced degree two among nonbinomial seed factors.
