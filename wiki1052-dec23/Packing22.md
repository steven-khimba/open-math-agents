# Translating the occupied positions by a rational of maximum height

Use [Binary19](Binary19.md), including its analytic inputs, and
write L=log₂ a and J=log* a. Let W lie between L/J² and η₀L
for a sufficiently small absolute constant η₀. Take disjoint
whole-seed paths as in that note, with terminal odd output d≤2^W.
I obtain the uniform estimate

    Σ log₂ P ≪ a ( W/L + J (W/L)² ) + o(a/J).                     (1)

Here P is the top power supplied by 2^a+1. The factor J from
repetition now multiplies a **square**. Consequently, in (2) of
Binary19, with the same additional conditional geometric inputs,

    D = a^(c/√J),        a ≪ 1 + Σ_{v∈B, d_v>D} log₂ X_v             (2)

for some absolute c>0. As there, X_v is the full power, d_v the
odd part of X_v+1, B the odd rows branching or paying at least
nine copies to 2. This does not yet yield a fixed power of a.

## Reduction to one circle

Use the [short and long run bounds](Binary19.md#a-fixed-power-outside-a-sparse-set-of-binary-exponents)
with W in the range above, making η₀ small after fixing r and C₁.
The long bands cost O(a/W²)+a^(1/2+o(1)), the small terminal
exponents cost O(a^(0.8+η₀)), and the deletions of tops on bases
dividing a and T<√a/L^5 cost o(a/J). The cases γ=0 or bounded h
cost O(a W/L)+o(a/J). For each remaining pair of bounded words,

    P=2^T d−C,   C+1=α2^h−γ,   j=ν₂(C+1)=ν₂(γ),    h≤C₁W,
    T,log₂ P ≤ R=C₃√(aW),      C+1,d ≤ 2^D₀,      D₀=(C₁+3)W.

At each T there are O(J) entries by the cluster bound in Binary19.
For each entry put u=T−j, A=(C+1)/2^j and b=A/d. Both A and d
are odd. By (7) there,

    2^u d ≡ A mod g_T,       g_T | a,       g_T ≥ a/L^13.

The odd modulus may depend on the entry. The ratio b is unique
at each T by cross multiplication and size, without cancellation.

First remove b≥1. Here log₂ d≤h+O(1). On H≤h<2H the order
bound of [SeedPathMass](SeedPathMass.md#2-a-bound-on-each-payment)
gives T,log₂ P ≪ √(aH). There are O(1) entries per T in this
band since consecutive lengths differ by at least 2^(c₁ H^0.49)
for sufficiently large H. Distinct T have spacing ≫L. The cost
is O(√(aH)+aH/L), summing to O(aW/L) over dyadic H.

For the remaining T use the progression argument of Binary19 (8).
If no interval of M=⌊2^(L^κ)⌋ integers contains M/L³ distinct T,
the weight is O(J R²/L³ + J M R)=o(a/J). Otherwise we have
an odd G|a with G≥√a and V=ord_G(2)≤2^(L^0.2). Indeed the
uncancelled denominator there has at most rD₀ bits up to rounding,
and the index before removing it is at most L^(26r).
Write F for the occupied residues of u modulo V. For equal residues
the rational b is identical by comparison modulo gcd(G,g_T,g_T').

## Disjoint translates

Choose u₀ in F with the largest log₂(1/b₀)>0, and a representative
entry for each residue. Consider all positions on the circle

    u + i u₀ mod V,       u∈F,       0≤i≤K=⌊L/(32 D₀)⌋.

Their labels are b b₀^i, in the disjoint intervals
[b₀^(i+1), b₀^i). I claim all positions are distinct and have
circular separation at least L/4.

Indeed if a directed difference is 0≤z<L/4, the associated
positive fractions satisfy, after cross multiplication,

    2^z A A₀^i d' d₀^i' ≡ A' A₀^i' d d₀^i

modulo gcd(G,g_T,g_T',g₀), with g₀ the selected entry's modulus.
This is at least √a/L^39 even for growing K since only three
entries occur. Both sides are below it by
z+(2K+2)D₀ < 0.4 L, on reducing η₀. Equality forces z=0 by
oddness and i=i' by the disjoint intervals, hence u=u' modulo V.

Therefore |F|≤4V/((K+1)L)≪VW/L². Each residue occurs at most
1+R/V times as an integer u. The total log is bounded by

    O(J R (1+R/V) V W/L²) = O(J a W²/L²),

since V=o(R). This proves (1). For (2) put W=cL/√J and take c
small enough that the O(c²a) cost can be absorbed as in Binary19.
Equivalently one can use the first-stop lower bound of
[Binary20](Binary20.md#a-large-family-of-paths) with constants
uniform in this range. All deductions involving that step still
require its geometric hypotheses.

## If a fixed power fails, one prime receives nearly √(a/L) suppliers

Use the hypotheses for (2). There are fixed η,c,c' >0 such that
for every sufficiently large a, either (2) holds with D=a^η
and right-hand sum at least ca, or some odd prime p≤a^η receives

    ≥ c' √(a/L) / J                                                   (3)

distinct simple suppliers. In particular e_p is at least this large.
This is a sharper individual threshold than in Binary20. We also
improve its simultaneous repetition estimate below.

Take W=ηL. If the first alternative fails, use the whole-seed
lower bound of Binary20 and discard the preliminary cases and b≥1
above. Choose η,c small enough to leave Ω(a) total log in one
fixed pair of bounded words. The remaining terminals are simple
by [Binary18](Binary18.md#tracing-back-from-every-small-output-row).
Let E be the set of distinct integer u, N=|E|. Then

    NJR ≫ a,      R ≪ √(aW),       |E+E| ≪ R/L.                     (4)

For the last bound compare two sums of two u each. If their
nonnegative difference is <L/4, the four corresponding moduli
have common gcd ≥ a/L^52. Cross multiplication as above is
an equality since L/4+4D₀<L/2. Oddness makes the difference zero
and the products of the two ratios agree exactly. No period
hypothesis is needed for (4).

Take the points (u, valuations of b_u) in a real vector space
with just the finitely many relevant prime coordinates. Their
pairwise sumset has size |E+E| by the exact equality. If their
affine dimension is l, its size is at least N+lN/2. Indeed
triangulate their convex hull using all points as vertices.
Start with a spanning simplex, cone to visible boundary faces
when inserting exterior points, and subdivide every simplex
containing the minimal face of an inserted boundary or interior
point by starring that face at the point. In the resulting
triangulation each vertex has ≥l neighbours, and edge midpoints
are distinct from one another and from vertices. Doubling these
points gives the bound.

Hence the linear rank s of the valuation vectors alone satisfies

    1 ≤ s ≤ l+1 ≪ R/(LN) ≪ J W/L.

Restricted to their span, the functional log₂ b is a positive
combination of prime coordinate functionals with coefficients
log₂ p. It can be represented with at most s such functionals
and nonnegative coefficients. Indeed while dependent, subtract
a multiple of a dependence, orienting it with a positive entry
and going just far enough to zero a coefficient while keeping all
nonnegative. Every b<1 thus has a negative valuation at one of
these s primes. This prime divides the actual d. The paths give
at least a constant times a/R distinct terminals by disjointness.
Pigeonholing gives (3).

## Many independent outputs

For each fixed k≥1 there are constants η,c,C>0 such that failure
of the first alternative above forces k multiplicatively independent
odd outputs d≤a^η each occurring at least

    √a / L^(C J)                                                     (5)

times at distinct simple terminals. Indeed project the valuation
vectors injectively onto s prime coordinates by choosing a nonzero
minor. Each coordinate has at most 2D₀+1 possible integer values,
so there are at most L^O(J) possible ratios. As h has O(L)
possibilities and b,h determine d, this is also a bound for the
number of d. Removing those occurring less than (5) costs o(a)
for sufficiently large C by the bound R. The constants for the
rank estimate can be taken uniform over sufficiently small η,c
because the surviving lower bound is uniform. If the remaining
outputs had rank <k, the [unit-equation argument of Binary20](Binary20.md#large-multiplicity-in-a-cluster-forces-large-rank)
would give O_k(1) entries per T, hence total O_k(R²/L)=O_k(ηa).
Choose η small enough in terms of k to contradict retention.
Every prime dividing one of the selected outputs receives at
least (5) distinct suppliers. None of these deductions prohibits
the required concentration.

## Arbitrarily small powers of J in both repetition bounds

In (3) and (5) one can in fact replace J in their denominators
by J^ε for **any fixed ε>0**, allowing the constants to depend
also on ε. To see this fix an integer m≥1/ε, m≥1, and take η
small enough that (6m+2)D₀<L/4. Use the same E and s. Choose
s vectors among the valuation vectors of b_u giving a basis of
maximum absolute determinant in fixed coordinates on the span.
All vectors have coordinates in [−1,1] in this new basis by
column replacement. Write u_i for the chosen positions.

If s≥m, for every m-element subset I of the basis indices take

    u + 3 Σ_{i∈I} u_i,           u∈E.

All these integers are in [0,(3m+1)R] and pairwise separated
by ≥L/4. Indeed congruences for the two sums involve at most
2m+2 distinct entries, so the common modulus is ≥a/L^(26m+26).
A smaller gap forces exact equality by cross multiplication and
then zero gap by oddness. Equality of products forces I identical
since translates of the coordinate cube by these vectors of
threes and zeros are disjoint. Thus u too is identical. Hence

    binom(s,m) N ≪ mR/L,          s ≪_m 1+(JW/L)^(1/m).

This also covers s<m. Repeating the two arguments with this
rank estimate gives the claimed improvement. The proof here
is on an interval and does not need the Fourier progression step
for the short runs.

[Finite checks](check_packing22.py) test modular comparisons,
including nonunits, and disjoint translates of coordinate cubes
([output](packing22.log)). They do not verify the asymptotic or
geometric arguments.
