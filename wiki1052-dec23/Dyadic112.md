# The short input at the eighth is dyadic or zero

In the entropy-equality draft assume x=1/8. If w>0 then
the merge extra has negligible height and

    w ∈ {1/64, 1/128, 1/256, ...}.

Use sixteenth units below. By Double105 and Merge110,

    0<w≤k=w+ℓ<1/2.

Here k is the first reverse long jump, ℓ is the merge
extra height, and the long input P has size two and is
concentrated as in Eighth94. We work directly at a dyadic
cut. The comparison does not require the two cases of
Half111.

## A comparison using the full core output

Fix any dyadic t with k<t≤1/2 and take the simultaneous
cut just below t. Stop both reverse leg sums before their
first multiplier jumps ≥t, and the forward common series
before its first extra jump ≥t. These jumps exist by
the long quarter, the short departure G and the common
return below eight. Denote the retained multiplier products
by A,m, the short offset by S and the common prefix by
F/Q. Write p,j,q for the heights of A,m,Q. In particular
p≥k and q≥ℓ. The common prefix contains the merge row.
All retained groups cross the cut up to negligible factors
by endpoint filling and the vanishing estimates. Thus
p+j≤t and q+w≤t.

Write the exact physical core output and input as A m V
and I H respectively, defining the two rational quotients.
The defect equation is

    A m V=T+I H,

with T positive small odd. Both V and H/Q have small
denominators since the retained groups are disjoint on
each side. Their heights are t−p−j and t−w−q. Moreover
V has strictly positive two-adic valuation. All powers
of two in A,m divide the physical output, and that output
also includes the binary factors at the merge. The cut
core contains all the leg and common rows.

Use the reduced long comparison of Next109 at this stopping
point. More explicitly let A₁ be the long prefix before
the quarter drop and let R₀,R₁ be the offsets for A,A₁.
Write R₁/A₁=R₀/A+P B*, allowing B*=0 when A=A₁.
The added rows are on the descent, so B* has upper height
−p−t and denominator dividing A₁ times a negligible odd
factor. Use c from Eighth94 and put

    E*=J_floor+T' R₀/A+T'(P−c) B*,     β=A E*/T'.

As in Next109, β has small odd denominator. Indeed P−c
is a small multiple of the complementary output below four
with odd denominator, which contains all the binary factors
of A₁. Its other missing factors have negligible aggregate
height. The positive difference E−E* has upper height
−p−t, since the ordinary tail at f≥4 has upper height
2−ht A₁−f. Thus ht E*=−k and ht β=p−k.

Set η=A m F−β S Q. It has odd denominator. By Quarter77
the upper heights of the errors in η after scaling by A m Q
are

    j+q+w−t,    p+q−ℓ−t,    p+j−t,

from the long, short and common truncations respectively.
Indeed the short tail has upper height w−j−t and the
common tail before the peak has upper height −q−t.
The after-peak and original comparison errors are smaller
than −t even after multiplying further by V, since their
unscaled bounds are d−(6−w) and w−6 with d≤1+a<2.
Consequently

    ht |V η| ≤ max(q+w−p, q−ℓ−j, 0) ≤ q−ℓ.                (1)

## The odd constant

Direct multiplication gives

    T F−V η=Q [β V S−I (H/Q) F].

The bracket has small denominator. By (1) and ht F=q−ℓ,
it has upper height −ℓ. Crucially it cannot vanish:
T and F are odd (only the first term of F is odd),
whereas V η has strictly positive two-adic valuation or
is zero. Thus ℓ=0. Denote the bracket by C, a nonzero
small rational. In particular

    β V S=I (H/Q) F+C.                                    (2)

Taking t=1/2 first proves ℓ=0. We may now use (2) at
any dyadic t with w<t≤1/2.

## The cut just above w

If w is not dyadic choose t with t/2<w<t. Some short
extra jump has size z≥t/2 by the input cut below t/2.
All substantial short extras occur in the retained interval
since the omitted multiplier row is on the descent. Write
I₀ for the retained extras, differing from I by a positive
small factor. The sum S/I₀ in forward order has terms
equal to preceding multipliers divided by extras through
the row, as in Intercept101.

By (2) this sum differs from a rational of denominator
height at most D=t−w−j by a term of height −w−D:
use (I/I₀)(H/Q)F/(β V), with ht(β V)=D. Stop the sum
just before the jump z, with preceding extra mass l.
Its prefix denominator has height at most l. The positive
tail has height j−l−z, since all substantial multipliers
precede the marked ascent row. This is strictly greater
than −w−D since l+z≤w and j+D=t−w>0. Hence the prefix
differs from the approximating rational by a nonzero
quantity of height j−l−z. But

    j−l−z < −l−D

because z≥t/2>t−w=j+D. This contradicts separation.

The same calculation at t=2w for dyadic w shows every
short jump is at most w, which alone is tautological.
The argument leaves dyadic w and zero open, as well as
general finiteness.
