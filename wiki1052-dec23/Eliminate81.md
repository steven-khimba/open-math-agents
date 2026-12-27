# Two long drops and a smaller upper bound at the sixteenth

Assume x=1/16 under entropy equality. In original units we obtain

    15/476 ≤ w ≤ 1/24.

In what follows use units of 1/16 as in [Merge80](Merge80.md).
Thus x=1 and 1/2<w<1. Use the same names W,Z,R*,N*,C,Λ,F
as there. All congruences allow small denominators.

## Cancel a shared factor before comparing heights

Let A be the product of all multipliers on the long leg except
the row with the jump g≥2. By Merge80 it divides Z up to
small factors. Write its height as a*. We know a*≥w+ℓ
where ℓ is the merge extra height. There are small positive
rationals c,n such that

    P ≡ c,      I C=N* ≡ −n    modulo A.

Now r²=Λ F(P) and T' r=I T+M a S. Thus with the positive
small rational γ=n(T/T')²/F(c) we have

    Λ C ≡ −γ I    modulo A.                                (1)

Indeed multiply the squared congruence by C and use I C≡−n.
The sum Λ C+γ I is positive of height w. Therefore a*≤w.
This proves a*=w and ℓ=0. By Merge80 the first reverse
long drop has height w. It accounts for every substantial
multiplier apart from g. Thus there are exactly two long
drops, w then g in reverse order. In particular

    δ A=Λ C+γ I,      P=c+A U,       I C=−n+A V,            (2)

with δ positive small and U,V positive of height 1−w with
small denominators. All rational coefficients here and below
may vary with the example.

## Keep the constant-order correction

Let B=S/m and E=J+T' R/a as in Quarter77. Write O_z for
a quantity of upper height −z in the current units. In the
long sum retain exactly the terminal rows after the drop g
in forward order.
Its value is

    R₀/A = d₀ + P(d₁+d₂/A)

for positive small rationals d₀,d₁,d₂, allowing d₁=0 initially.
Indeed split at the single marked input as in Merge80.
The intervening reverse series has just one substantial
multiplier and splits into a small prefix and a positive
small numerator over A. The terminal segment gives d₀.
The full R/a has height one, and its tail beyond this
interval has height 1−w−g, so d₁>0.

Since E has height −w and P≡c modulo A, subtraction of
T' c d₂/A from J+T' R₀/A leaves an exponentially small
rational with small denominator. Thus, writing e=T' c d₂,

    E=e/A+O_{w+g−1},
    R/a=d₀+P(d₁+d₂/A)+O_{w+g−1}.

Use (1) of Floor75 and (1) of Quarter77, respectively:

    T I B=Λ T' R/a+O_{8−2w},
    K/Q=B E/T'+O_{7−w}.

Let Y=Y₀/Q₀ be the common series prefix before the first
extra jump u≥2. Its denominator product has height t≤1−w
by the input cut. Its tail has upper height −2 since
u≥2 and d−q<−2. In particular Y has height zero since
ℓ=0 and the first common term has height zero.

Multiplying these comparisons gives

    I Y = (e/T) Λ [d₁ P/A+d₀/A+d₂ P/A²] + O_{g−1−w}
          + O_{2−w}.

For the first error use ht(I B)=2w and the displayed error
in E. The error from R/a contributes at most −g, and the
other errors are smaller than or equal to −(2−w).
Since P=c+A U and ht Λ=2w−1, we conclude that

    θ=I Y−k Λ U,       k=e d₁/T,

is positive of height zero. Indeed the remaining term
(e/T)d₂ Λ U/A has height zero, while Λ/A has height w−1<0,
and g−1−w>0. The denominator of θ divides Q₀ up to small
factors. Keeping this positive term is essential.

## Eliminate I and A

From (2) put L=δ C−γ V. Then

    I L=Λ C V−δ n.

The leading term on the right has height one. Hence L is
positive of height 1−w. Substituting I Y=k Λ U+θ gives

    Λ (Y C V−k U L)=δ n Y+θ L.                             (3)

The right side is strictly positive of height 1−w. In fact
the bracket on the left has small denominator. Each substantial
constituent of Q₀ is smaller than two, fills its source and
crosses the cut below two, since its target is on the common
segment. These labels are disjoint from the return in P and
the labels of I. The vanishing inputs have negligible total.
Thus I Q₀ divides N* up to small factors and C/Q₀ has
small denominator. This clears Y in the product Y C V.
The other term already has small denominator by (2).

The bracket is nonzero by positivity, so

    2w−1 ≤ 1−w.

This gives w≤2/3 in the present units, or w≤1/24 in
the original units. The intervening range remains open.
