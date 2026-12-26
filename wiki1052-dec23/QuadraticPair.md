# One occupied level of a quadratic seed factor

**Proposed conclusion.** In the remaining reduced degree b=2 of
[FractionGeneral2](FractionGeneral2.md), a single occupied level
cannot violate the original unrounded bound. Both partial groups
and unequal shares are allowed. The main argument treats two
separate trees, and the final section addresses one irreducible
tree spanning both groups. A single group was treated in the
earlier note. This uses the earlier strip, tree and contact
reductions. Several occupied levels are outside this result.

## Shape and normalisation

Suppose first there are at least two trees. Use a seed factor F
quadratic in T^l, of degree D=2l and rate
γ=D/d≤2/3. Its two groups on the chosen level have distinct
positive values of T^l. Indeed each tree has a positive root and
two trees cannot have the same positive root by coprimality.
Thus there are exactly two trees. The tree with smaller positive
root cannot include any root from the larger circle, by the
outer-radius property. Its T^l-value therefore belongs to the
small field by symmetry. The other value belongs too by their
fixed sum. Irreducibility of each tree over that field puts it
in just one group. The equality case of the outer-radius property
then gives binomials. In monic normalisation their product is

    Q=(T^k−A)(T^h−B),     k≥h≥1,    k|l, h|l,     A,B>0,
    A^(l/k) ≠ B^(l/h).

Descend by the common divisor of k,h, replacing T by that power.
The seed factor remains irreducible, d and l divide down by the
same factor, and the shares and γ are unchanged. One can restart
the weighted strip in this variable. Equivalently the complete
fibres in FractionGeneral2 with G that power force descent of
the relation itself. Thus gcd(k,h)=1. Put H=k+h, α=H/(2l).
The case l=1 fills a full fibre and is already excluded. Hence
α≤3/4, since when one group is full the other is at most half
full, and two full groups cannot remain.

Take f equal to F divided by the common level. This is a positive
polynomial on the positive axis with positive leading coefficient,
and f−1=QW where

    W=C [(T^l−A^(l/k))/(T^k−A)] [(T^l−B^(l/h))/(T^h−B)],   C>0.

Use inversion as in FractionGeneral2, writing v=j/m≤1/2 for
the resulting positive slope. The monic relation P of degree m
in Z has P₀=f^j, deg P_i≤2lv(m−i), and f^max(j−i,0) divides
P_i. Every selected root λ is simple in f−1, and
P(λ,Z)=(1+Z)^m. The coefficient of (Z+1)^i has T-order at λ
at least ceil(β(m−i)) for that tree's share β.

Strict failure would imply, with β_k and β_h labelling the trees,

    (k β_k + h β_h)/H > v(1−γv)/α.                               (1)

Here and below the labels remain separate if k=h. We will also
use the strict evaluation argument in FractionGeneral2. Any other
polynomial meeting these same upper degree, seed divisibility and
weighted contact requirements must vanish at the positive sample,
since (1) implies k β_k+h β_h>2lv(1−v).

## The first derivative

Set R=ceil(α/v). For 0≤i<R, deg P_(m−i)<H, hence P_(m−i)
is the constant binom(m,i) by the H specialisations. We have
R≤m since α≤1 and j≥1. Thus P_T at each selected root has
Z-degree at most m−R and nonzero constant coefficient j f′.
Its order at Z=−1 is at least m−floor(1/β), giving

    floor(1/β)≥R.

At any tree attaining equality, call it sharp, we get

    P_T(λ,Z)=j f′(λ)(1+Z)^(m−R).                                  (2)

By monotonicity on [0,1/2], the right side of (1) is at least

    1/R − γα/R² ≥ 1/(R+1),

since γα≤1/2. Thus some tree is sharp. If the k-tree is not
sharp then β_k≤1/(R+1) and β_h≤1/R, so

    k/H < γα(1+1/R).                                               (3)

Write P_(m−R)=binom(m,R)+QU. Then

    deg U ≤ E=2lvR−H < H γv/(1−γv) ≤ H/2,                          (4)

where strictness uses (1) and both shares ≤1/R. At a sharp
tree (2) gives U≡jW modulo its binomial.

If the k-tree is sharp then in particular

    E≥k−1.                                                        (5)

Indeed modulo T^k−A, the first quotient defining W is a nonzero
constant, and the second is a nonzero constant divided by T^h−B.
Its inverse-binomial part is proportional to

    Σ_{i=0}^{k−1} B^(k−1−i) T^(hi),

since (T^h)^k−B^k reduces to A^h−B^k≠0. The exponents run
through all residues modulo k exactly once and every coefficient
remains nonzero. Its remainder has degree k−1 as claimed.

A further useful case is 2l(1−v)<H. Then P₁/f^(j−1) has
degree <H and equals m at all H roots, so it is identically m.
At a sharp root the coefficient of Z in (2) now gives
m(j−1)=j(m−R), hence v=1/R. This is impossible. Indeed whenever
v=1/R and all β≤1/R the polynomial

    ((1+Z)^R+f−1)^j

meets the same requirements and is positive at the sample. In
each factor the constant coefficient is f, the upper degree
bound has slope 2l/R, and at a selected root the two terms in
the displayed sum have weighted order at least βR. This proves
the exclusion.

## Different group sizes

Assume k>h. If the k-tree is not sharp, (3) leaves only
(k,h,l,R)=(2,1,2,2). For h≥3 use α≤(1/3+1/4)/2 and
γα(1+1/R)≤7/18<1/2. For h=2 use α≤5/12 and k/H≥3/5>5/9.
Both use l≥kh. For h=1 and α≤1/2 the right side of (3) is
at most 2/3, while k/H≥2/3. Otherwise l=k, R≥2 and that
right side is at most α=(k+1)/(2k), too small for k≥3.
For k=2, R≥3 already gives at most 2/3. In the remaining
case v≥α/R=3/8, so 2l(1−v)≤5/2<H. This was excluded above.

Now let the k-tree be sharp. By (4) and (5), k=h+1. Put
M=H+k−1=3h+1. Then v≥M/(2lR), so lR≥M, and by monotonicity
in (1),

    H > M(1−γ M/(2lR)),       3h lR < M².

For h≥3 this contradicts l≥h(h+1), since
3h²(h+1)>(3h+1)². For h=2, lR is a multiple of six at
least seven, whereas 6lR<49. Thus h=1, k=2, and lR is even
with 4≤lR<16/3. Hence lR=4 and v=1/2.

If l=2 we again have 2l(1−v)<H. If l=4, R=1 and the h-tree
is sharp too, since otherwise the weighted average is at most
5/6 while (1) requires more than 8/9. Now deg U≤1 and
U≡jW modulo both binomials. But

    W/C=(T²+A)(T+B)(T²+B²)

reduces to 2A(A+B²)(T+B) modulo T²−A. Its value at B would
therefore have to be 4AB(A+B²), whereas it is 4B³(A+B²).
Equality forces A=B², contrary to distinct groups.

## Two linear trees

Finally let k=h=1. By (4), U is constant. Both trees cannot
be sharp because

    W(A)/W(B)=(A/B)^(l−1) ≠ 1.

Label the sharp tree by A. Applying (3) to the other tree gives
1/2 < (2/(3l))(1+1/R), so l=2, R=1 and v=1/2. The share at
B is at most 1/2. Consider the competitor

    [Z² + (2+W(A)Q)Z + f]^j.

Its upper slope is two and its constant coefficient is f^j.
The factor in brackets has the expansion

    (1+Z)² + W(A)Q(1+Z) + Q(W−W(A)).

It has ordinary order at least two at (A,−1), and weighted
order at least 2β at (B,−1) for β≤1/2. Taking the j-th power
therefore gives all required contacts. The coefficient of Z^i
is divisible by f^max(j−i,0) because at most i factors can
supply positive Z-degree. At the positive sample T exceeds both
roots and W(A)>0. Hence this competitor is positive, contradicting
strict evaluation. This finishes the two-tree case.

## One tree spanning both groups

Let K be the ordered small field. Let λ be a positive root of
the irreducible tree and x=λ^l. The common value of F on its
roots lies in K, since it is fixed by conjugation. Thus x has
degree two over K, its conjugate y being the other group value.
Both are real in the chosen real closure since their sum is in K.
Moreover |x|≠|y| since x≠y and the coefficient of T^l in F
is nonzero.

Over K(x), the minimal polynomial of λ has some degree k and
all its roots are λ times l-th roots of unity. Its constant term
is therefore λ^k times a root of unity, necessarily ±1 because
it is real. Hence A=λ^k belongs to K(x), and the monic minimal
polynomial is T^k−A. It divides T^l−x, so k|l. The tree over K
is the product of this binomial and its conjugate T^k−B by
degree. Here B is real and may be negative.

Descend by k as before. If l/k=1, the full-fibre result of
FractionGeneral2 applies. Otherwise in the new variable there
are two linear centres A,B of unequal moduli with equal shares.
All the derivative bounds above apply over the algebraic
closure, since the specialisations and contacts are imposed at
every root. With the new l equal to the old l/k, (4) makes U
constant and at least one tree is sharp. Both centres have that
same sharp share, forcing W(A)=W(B) by (2). But their ratio
(A/B)^(l−1) is not one. This proves the claimed extension.

**Finite checks.** Exact rational enumeration for 2≤l≤120,
coprime k≥h dividing l and 1≤R≤150 tested 230,550 choices
including the sharp and nonsharp alternatives for the larger
group (only the unequal-floor case for equal group sizes).
Testing the minimum v from the degree inequalities and the
largest admissible share bounds left exactly four tuples
(k,h,l,R,sharp): (1,1,2,1,no), (2,1,2,2,no), (2,1,2,2,yes)
and (2,1,4,1,yes). Polynomial substitution checked the contact
conditions of the final quadratic competitor on all 20 ordered
distinct pairs A,B in {1,...,5}. These checks are independent
of the asymptotic strip and divisor-cover arguments.
