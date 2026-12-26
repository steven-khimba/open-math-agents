# A quadratic level with one tree

**Proposed conclusion.** In [FractionGeneral2](FractionGeneral2.md)
the case of one occupied level and one tree is excluded also for
reduced degree two, with no restriction on the limiting share.
The proof uses the inherited weighted strip comparison, the
real-root and rotation argument of [TreeStrip](TreeStrip.md),
and the earlier complete-fibre result. It needs no new genus
calculation. Two separate trees and several occupied levels
are outside this conclusion.

## A general restriction on the roots of each tree

Let K be the small rational sequence field, and write T for the
common power-of-two variable of rate 1/d. Use the fixed seed
factor F(T), a degree-D polynomial in K[T], with γ=D/d.
In the quadratic case write

    D=2l,       F(T)=a₀+a₁ T^l+a₂ T^(2l),      γ≤2/3,

where a₁ and a₂ are nonzero. The factor and degree assertions
are those of [CompositeStrip](CompositeStrip.md). A group means
roots with one common value of T^l, and a level means roots with
one common value of F. We work after strict failure of the original
unrounded bound, with zero-share trees omitted.

Each tree polynomial Q is irreducible up to a scalar over K.
Indeed [FractionGeneral2](FractionGeneral2.md#complete-fibres-of-a-nonlinear-factor)
uses the single prime power in its evaluation to exclude two
distinct irreducible factors by their resultant, and the simple
largest positive root excludes repetitions. No selected root is
zero. In the moving case the selected fibres are simple. A fixed
level would fix the powered value of F and all the selected
monic polynomials, so the fixed-curve argument there suffices.

Here is a useful restriction even with **several levels** and
arbitrary reduced degree. For a fixed tree let ρ>0 be its largest
positive root. Its roots of modulus ρ are exactly ρ times the
g-th roots of unity, where g is the gcd of the positive monomial
exponents in that tree. Indeed equality in the reverse triangle
inequalities propagates down to every vertex as in TreeStrip.
Conversely all those rotations preserve every monomial.
Every root of Q has modulus ≤ρ.

The selected roots in the group of ρ are therefore precisely

    ρ μ_k,       k=gcd(g,l),

where μ_k denotes the k-th roots of unity. Every other occupied
group of this tree also consists of exactly one coset of μ_k.
To see this, take a Galois automorphism over K sending ρ to any
selected root, using irreducibility. It takes the full intersection
of Q's roots with the original group to the full intersection
with the image group, and preserves μ_k as a set. Thus the monic
normalisation of each tree has the form

    Q(T)=∏_i (T^k−A_i),      k divides l,

with one factor for each group it occupies. This statement concerns
a single tree, and does not assume that different trees have the
same k.

## A derivative bound at a common level

The following calculation works with any number of selected roots
at a common level F=w and with γ≤2/3. Write H for their total
number, Q for their monic squarefree product, and β̄ for the average
of their shares, counted once per root. Normalise f=F/w. Here
w∈K by the polynomial remainder of F modulo Q, and w>0 by a
positive tree root. As before we may suppose 0<z/γ<1. Set

    v=min(z/γ,1−z/γ)=j/m,    R=ceil(H/(Dv)).

If needed use f/Z as the second coordinate. This preserves the
contacts at −1 because f=1 on the entire selection. The resulting
monic relation P=Σ P_i(T) Z^i has constant coefficient f^j,
degree bound deg P_i≤Dv(m−i), and specialisation (1+Z)^m
at each selected root. The Taylor coefficient at T-order one
at a root of share β has order at least m−floor(1/β) at Z=−1.

The strict inequality for the original target implies

    β̄ > (D/H) v(1−γv).                                        (1)

Here replacing the original slope z/γ by its smaller complement
can only decrease the right side, since γ≤1. For 0≤i<R,
the coefficient P_{m−i} is constant binom(m,i) by the degree
bound <H. Necessarily R≤m since P₀ is nonconstant. Thus at
each selected root α the derivative P_T has degree ≤m−R in Z
and constant term j f′(α)≠0. We obtain floor(1/β)≥R.

Suppose all shares are equal to β, as for a single tree. Then

    β > 1/(R+1).

Indeed otherwise (1) would require (D/H)v < 1/((R+1)(1−γv)).
A direct comparison is simpler. Put x=(D/H)v≥1/R. Since H≤D
by the degree cap of FractionGeneral2 and x≤D/(2H), the function
x(1−γ H x/D) is increasing on this range. Its value at 1/R
is at least 1/(R+1) if γ H/D ≤ R/(R+1). For R≥2 this follows
from γ≤2/3. For R=1, x≥1 and v≤1/2 give H/D≤1/2, also
sufficient. Hence floor(1/β)=R at every root.

More generally, whenever all floor(1/β) equal R, comparison of
the degree and order gives

    P_T(α,Z)=j f′(α)(1+Z)^(m−R).

Consequently, writing

    P_{m−R}=binom(m,R)+Q U,       f−1=Q V,

we have U≡jV modulo Q by differentiating at its simple roots.
Also

    deg U ≤ DvR−H < H/2.                                       (2)

In fact the inequality in (2) holds even with different integer
parts, since β̄≤1/R and (1) give DvR<H/(1−γv)≤3H/2.
At any root whose integer part is R the agreement U(α)=jV(α)
still holds.

## The two groups

Suppose now that one tree occupies both groups at the single
level. Put L=l/k. By the rotational restriction,

    Q=(T^k−A)(T^k−B),       H=2k,

where A=ρ^k>0. The coefficient of T^k places B in the real
closure of K. We have |B|<A. Indeed the two groups have distinct
real l-th powers A^L,B^L with nonzero sum −a₁/a₂, so their
moduli differ, and ρ is the outer radius.

If L=1 the selection is a complete fibre and the result follows
from the complete-fibre comparison. Otherwise

    f−1=(a₂/w)(T^l−A^L)(T^l−B^L).

Thus V is a polynomial in Y=T^k. Its remainder modulo Q is
affine in Y, whereas (2) shows deg U<k. Therefore the congruence
U≡jV modulo Q forces V to have equal values at Y=A and Y=B.
Those two values are respectively

    (a₂/w) L A^(L−1) (A^L−B^L)/(A−B),
    (a₂/w) L B^(L−1) (A^L−B^L)/(A−B).

They differ since |B|<A and L≥2. This gives the contradiction
at the original degree, without changing T or the weight group.

If there is just one occupied group the earlier linear or
binomial-tree comparison already applies. If two trees occur at
a single quadratic level, their positive roots must belong to
different groups, and there cannot be a third. The smaller-radius
tree is supported only in its own group by the outer bound.
Its common l-th power belongs to K by irreducibility, so the
other l-th power does also by the fixed sum. Hence the other
irreducible tree is confined to the other group. Both are then
single binomials by the rotational argument.

## Checks

I checked the denominator, average-share and degree inequalities
exactly for 588,800 pairs of parameters with 1≤l≤80, k|l,
2≤m≤80 and 1≤j≤m/2, setting γ=2/3. Of these, 172,439 passed
the necessary strict test 1/R>(l/k)v(1−γv), and all satisfied
(2). I also checked the differing quotient values in 16,128
cases from the same l,k range with L≥2, 2≤A≤8 and 0<|B|<A
integral. The geometric and limiting arguments are written proofs.
