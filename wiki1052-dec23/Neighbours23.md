# A subpower exceptional set at a single fixed threshold

Use the hypotheses of [Packing22](Packing22.md). There are fixed
η,c>0 for which the conditional conclusion

    Σ_{v∈B, d_v>a^η} log₂ X_v ≥ c a                                (1)

holds outside a set of **X^o(1)** possible binary exponents a in
[X,2X]. Here a=ν₂(n) for a unitary perfect n, X_v=v^ν_v(n),
d_v is the odd part of X_v+1, and B contains the odd rows with
at least two odd targets or at least nine copies of 2 in X_v+1.
More precisely, given any fixed ε>0 choose η,c sufficiently small
in terms of ε. Put Y=log₂(2X), J=log* (2X). The count is at most

    2^( O_ε( Y / (log₂ Y)^(c₁/J^ε) ) )                            (2)

for some fixed c₁>0 depending on ε. In particular **η and c do
not need to shrink** to obtain a bound below X^δ for every δ>0.

As in [Audit23](Audit23.md), the argument from a family of disjoint
whole-seed paths of total top log ≥c₀ a to the exceptional set
needs only the path and analytic inputs for that family. The
reduction from failure of (1) to the existence of such paths
uses the earlier proposed geometric arguments. The count is for distinct
values of a, not the number of n above each a.

One consequence is that the sum of a^(−δ) over the possible
exceptions converges for every δ>0. Indeed (2) bounds the count
in the ith dyadic block by 2^(iδ/2) for sufficiently large i.
This statement concerns exponents, with no multiplicity from n
or from the choice of paths.

## Choose a short gap with a small rational quotient

By the reduction in Audit23, a failure gives a set E of distinct
integer positions u in [0,R], with R≪√(aY), and

    N=|E| ≫ a/(J R),       2^u d_u ≡ A_u mod g_u,
    g_u odd,    g_u|a,     a/g_u ≤ Y^13,       A_u ≤ Y.

Here d_u is an odd terminal output ≤a^η and A_u is positive odd.
We have selected the smallest run length at each position having
at least three lengths, exactly as there. Put b_u=A_u/d_u<1.

The vectors z_u=(ν_p(b_u))_p, on their finite union of supports,
have rank 1≤s≤C_ε J^ε by the last section of Packing22. Give their
real span the norm

    ‖z‖ = Σ_p |z_p| log₂ p.

Then ‖z_u‖≤2Y. We use **nearby** vectors rather than waiting
for an equal pair. Set Z=log₂ Y and λ=Z^(−1/(s+1)).
The ball of radius 2Y is covered by at most (1+8/λ)^s balls
of radius λY/2. Indeed take a maximal separated set with this
separation and compare the disjoint balls of radius λY/4 to
the containing ball of radius 2Y+λY/4, using volume on the span.

A single ball contains ≥N(λ/9)^s positions, tending to infinity.
Two consecutive ones u<u' in it have

    Δ=u'−u ≪ (R/N)(9/λ)^s ≪ J 9^s Y Z^(s/(s+1)),
    b_u'/b_u = B/D in lowest terms,     log₂(BD) ≤ λY.             (3)

The norm identity used here is
‖z_u'−z_u‖=log₂(BD). The rank bound makes
J 9^s = Z^o(1/(s+1)) since (s+1)(s+log J)=o(log Z).

## Preserve the modulus when reducing the quotient

Write F=gcd(g_u,g_u'), so a/F≤Y^26. The two congruences give

    F | 2^Δ A_u d_u' − A_u' d_u.

Let k=gcd(A_u d_u', A_u' d_u) and G=F/gcd(F,k). Since F is
odd, gcd(F,d_u')=gcd(F,A_u'). Consequently

    gcd(F,k) ≤ gcd(F,A_u d_u') ≤ A_u A_u' ≤ Y².

Thus every exceptional a admits the following certificate:

    G | a,    a/G ≤ Y^28,    G | M = |2^Δ D − B|.                  (4)

The integer M is positive since Δ≥1 and B,D are odd. This includes
B=D=1. It is essential that one need only describe the quotient,
not either of the original terminal outputs.

## Count the certificates

For fixed s, (3) allows at most 2^(2λY) pairs B,D and at most
Y² gaps for large X. For each, log₂ M ≤ H with

    H=C J 9^s Y Z^(s/(s+1))

and C sufficiently large. Uniformly τ(M)≤2^O(H/log₂ H).
Indeed primes ≤√H contribute at most √H log₂(1+H) to log₂ τ(M),
and larger primes have total multiplicity at most 2H/log₂ H.
Every possible a is a divisor of M times an index ≤Y^28.
The log₂ count at fixed s is therefore

    ≤ 2λY + O(log Y + H/Z) ≪ J 9^s Y Z^(−1/(s+1))
    ≪ Y Z^(−1/(2(s+1))).

Summation over s≤C_ε J^ε yields (2). In particular
(log Z)/J^ε tends to infinity, giving the subpower conclusion.
This improves the square-root count of Audit23, but still allows
an infinite exceptional sequence. Even (1) at every a would be
an intermediate result towards finiteness.

## Stronger path form with a vanishing error at a fixed power

This extension keeps all the short paths, including γ=0, b≥1
and positions having only one length. Put Z=log₂ Y and K=log₂ Z.
Given any fixed B₀>0 there is a fixed η>0 such that, outside at most

    2^( O( Y / 2^(c₂ K^(2/3)) ) )                                  (5)

values of a in [X,2X], **every** disjoint whole-seed family of
[Binary19](Binary19.md) ending at d≤a^η satisfies

    Σ log₂ P ≪ a / K^B₀.                                           (6)

Here c₂>0 and the constants may depend on B₀. The path statement
uses the finite and analytic inputs of Binary19, including the
primitive-root density and Dedekind zeta ERH inputs, without the
relative geometric merger argument. In particular with rational
abc, the tracing proof of [Binary18](Binary18.md#tracing-back-from-every-small-output-row)
now gives on this same complement

    Σ_{d_v≤a^η} t_v ≤ Σ_{v∈B, d_v>a^η} log₂ d_v + O(a/K^B₀),          (7)

where t_v=ν₂(X_v+1). The small-t omissions cost O(a^(0.8+η)).
For the simplicity test on the other reverse strings, log₂ d_v≤ηY
and total word cost O(Y^A) still give o(t_v) since t_v>a^0.4.
The first-stop comparison giving (1) still needs its separate inputs.

### Keeping every short case

Suppose a family has total top log ≥a/K^B₀. Use the preliminary
deletions of Packing22 through the deletion of T<√a/L^5, with
L=log₂ a and W=ηL. Their total is o(a/K^B₀) by the displayed
estimates there and the O(a/L^10) small-T estimate in Binary19.
Retain one fixed pair of bounded words carrying ≫a/K^B₀.

For *each* length h≤C₁W let j=ν₂(C+1), A=(C+1)/2^j,
u=T−j, b=A/d. Now j may vary. As in Binary19 the half-order
m divides a with odd quotient ≤Y^13. Since 2m divides P−1,
ν₂(a)=ν₂(m)≤j, using P=2^T d−C with T>j. Thus

    g_u = odd part of m,       2^u d ≡ A mod g_u,
    g_u | a_odd,               a_odd/g_u ≤ Y^13,
    2^ν₂(a) ≤ 2^D₀,            D₀=(C₁+3)W.

All A,d are positive odd and at most 2^D₀. Any fixed number l
of such moduli have common gcd ≥ a 2^(−D₀)Y^(−13l). In particular
the loss of the two-part occurs just once. At equal u the ratio
b is unique by cross multiplication. If γ=0 then C+1=α2^h
and both A and T−h are fixed for given u, fixing d and t and
therefore the terminal. If γ>0, separate bounded h from those
with j=ν₂(γ), using the cluster estimate on the latter. Thus
each u carries O(J) paths. With E the positions as above we have

    N ≫ a/(J R K^B₀),       R≪√(aY).

### Rank control without a sign assumption

Choose a fixed integer l>3(B₀+1) and take η sufficiently small
that (6l+3)D₀≤L/4. The maximum-determinant translates in
[Packing22](Packing22.md#arbitrarily-small-powers-of-j-in-both-repetition-bounds)
use only the bound on A,d and oddness. For clarity, if s≥l
choose a basis of s valuation vectors of maximum determinant,
with positions u_i, and use all sums u+3Σ_{i∈I} u_i for |I|=l.

A gap below L/4 lifts to integer equality by the common gcd
estimate for 2l+2 entries, since both sides have log at most
L/4+(6l+2)D₀. Oddness makes the gap zero. Equality of products
forces identical I because original coordinates lie in [−1,1]
and translations differ by three in some coordinate for different
I. The positions are then identical. Hence

    binom(s,l) N ≪_l R/L,     s ≪_l 1+(J K^B₀)^(1/l) ≪ K^(1/3).

### Enumerate the discarded factors rather than bounding their size

Use (3) with the extra factor K^B₀ in the gap bound and with
s replaced by max(1,s), allowing even all b=1. The proof of
(4) gives G|M and now

    a/G = 2^ν₂(a) i k₀,       i≤Y^26,       k₀ | A_u A_u'.

Indeed i=a_odd/F, and k₀=gcd(F,k) divides A_u gcd(F,d_u')
in the divisibility sense, hence divides A_u A_u'. Although
k₀ may be large, the product A_u A_u' has only O(Y²) possible
values from the two lengths and bounded words, and has O(Y)
bits. There are at most 2^O(Y/Z) choices for k₀ by the divisor
bound. The two-part has only O(Y) choices. Applying the same
bound to M, the log₂ count including all indices is at most

    O( Y/Z + J K^B₀ 9^s Y Z^(−1/(s+1)) )

with s increased to one if needed. Since log₂ Z=K and s≪K^(1/3),
the first term and all prefactors are absorbed in (5), even
summing over the ranks. This proves (6) and (7). The exceptional
set depends only on the arithmetic certificates, not any a priori
enumeration of unitary perfect numbers.

[Finite arithmetic control](check_neighbours23.py) verifies the
quotient, norm and discarded factors on 2,511,339 pairs with
different positions, including 757,489 nontrivial losses on
cancellation ([log](neighbours23.log)). It does not certify the
asymptotics or the external inputs.
