# Match the entire long prefix against the cut output

**Conditional draft.** Under the entropy-equality assumptions of
[Layers64](Layers64.md) and the earlier theta reductions, each
incoming row extra has height at most **19/46** in original units,
or **19/23 of the incoming mass**. This rules out the 24/29 case
left by [Offset138](Offset138.md). It gives no general bound on
the binary exponent of a unitary perfect number.

## Range and notation

Use sixteenth units and suppose a row reaches 7−h for 0<h<9/23.
It suffices to treat h≥11/29 by [Complement132](Complement132.md).
Use only the placement, truncation and first congruence of Offset138,
not its conclusion about the order of the departure. Those steps
extend here since 9/23<2/5. In particular 3−5h>1 and
2−h−3(3h−1)/2>1 in the common-input exclusion, and
3h−1/4<1 in the earlier-input case. The stronger condition
13h<5 was used for the last sign comparison, which we replace.

In this remaining case the short jump f reaches four, the physical
return y below two divides the short extra I, and ht y=1+v.
The paired departure W has height 1+x and occurs on a long row
with multiplier jump g. Write a=F A where F is the long multiplier
product through that row and ht A=u. Put η=3h−1. We have

    p+s+w+q=1+h,   w≥1,   0≤v≤w−1,   j≤p,
    2≥l≥2−η+j+2(w−1)+q,    1+x≤g≤j+p+w<2,
    l−1−x≤8v+w−1.                                           (1)

Here l is the full long multiplier height, j the short multiplier
height after f. The last inequality uses the degree-nine estimate
in Complement132 with W itself removed from the common divisor.

## The odd integer

Use the definitions of D,E,Rₜ,ρ,S₀ in Offset138. In particular

    D=A P₀ H−t² Rₜ,    E=D S₀−t(A P₀ K+T Rₜ)m₀ I,
    A P₀ H=A P₀ Q I J₀+(A/a₁)P₀ Q I t R₁+A t M m R₀.

The short segment after f contains the receiver of y, so m₀ is
even and S₀ odd. If the interval strictly between the W row and
the large long input row is nonempty, Rₜ is odd and A/a₁ even.
If empty, Rₜ=0, A/a₁=1 and R₁ is odd. Since a₁ includes the
large input row's even multiplier, A is even in either case.
Thus D and E are odd. No parity is required of the shortened
offset S' representing S₀ modulo y.

From the truncation and the identity F A M m=t+P Q I we have

    F E ≡ t² ρ S' (mod y),    ht |E|≤j+p+w−g,
    ht ρ≤p+l−u−g,             ht S'≤j+w−1−v.                 (2)

## Match before reducing

Let O₂ be the whole physical output at the cut just below two.
As y enters that core, O₂≡T₂ modulo y, where the defect T₂
is odd of height zero. Write O₂/F=N/C in lowest terms.

All substantial multiplier payments in F cross this cut because
the long jumps are strictly below two, by endpoint filling and
the negligible aggregate of small payments. Thus ht C=0 and
ht N=2−l+u. Crucially, every binary factor in F occurs in O₂,
and the short row receiving y supplies at least one more. Hence
C is odd and N even, regardless of which odd payments cancel.

Multiply (2) by N and use N F=C O₂. This gives

    C T₂ E ≡ N t² ρ S' (mod y).                              (3)

The two integers have opposite parity. Their upper heights are

    j+p+w−g,    1+j+p+w−g−v.

The first is below 1+v since j+p+w<2 and g≥1. For the second,
(1) gives

    j+p+w−g−2v ≤ j+p+2w−l−1+6v
                ≤ h−1+η+5(w−1)
                ≤ h−1+7η/2 = (23h−9)/2 < 0.

Thus (3) forces equality, a contradiction. This proves the claimed
draft bound (7−9/23)/16=19/46. At h=9/23 the second estimate can
tie. In particular, replacing a strict height comparison by a
nonstrict one there would be invalid.

## Checks

Run `uv run --with z3-solver --with sympy python check_match139.py`.
The [log](match139.log) covers the placement inequalities, the
polynomial identity for the residue before matching, both final
height tests and sample parity cases. The earlier limiting path
and cut assumptions are not verified by these computations.
