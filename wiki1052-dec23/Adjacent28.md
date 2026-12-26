# A factor at the two-square gap after the first mixed step

Use the conventions and subdivision conditions of [Runs27](Runs27.md).
For the word

    seed T₋,  T₊,  Q₂,  Q_h,  tested T₊

the tested numerator has an irreducible rational factor **of at
least the degree of the input**, irreducible also on every allowed
substitution. This covers the previously excluded gap even for an
arbitrary last power h. It is a statement about the original word,
so any shortening from a previous replacement must be handled
separately. The factor may have just half the numerator degree.

## Choose a branch at three

Write K=ℚ(ζ), ζ primitive of order six, and

    V^h=2Dζ−1,        Y²=2E V−1,        P(α)=JY,

where D≡1 mod 3 and J is the first T₊ cofactor. The first
two inversions have full degree as in Runs27. At three V
is a uniformiser over K and Y generates the unramified
quadratic extension locally, with reduction θ satisfying
θ²=−1. The residue field of K(Y) is therefore 𝔽₉.

If the equation for α is irreducible, the ordinary seed
argument works. Indeed the seed critical output is one
modulo three, as is its image under the intervening T₊.
Thus the norm to K(Y) of the seed discriminant is a rational
multiple of C−Y with C≡1 modulo three. This is nonsquare
by the residue norm 1+1=−1 and the rational multiplier
argument of Local26. The dyadic and subdivision arguments
of Runs27 now apply verbatim.

Otherwise both branches α belong to K(Y). Modulo three the
two roots of P(X)=θ are −θ and 1+θ. Select the root α
reducing to −θ. For the seed inverse

    P(β)=3J₀α

the discriminant −3(1−4J₀α) is nonsquare in K(Y).
Indeed −3 is square but 1+θ has residue norm −1.
Thus β has degree 8h over ℚ, since it recovers every
downstream value and the seed inversion has degree two.
Its minimal polynomial divides the tested numerator.
The latter has degree 16h, and its input degree is 8h.

## Either dyadic branch works

At two the field K(Y) has absolute ramification index
2h and ν₂(Y−1)=(h+1)/(2h) by the power inversions of
Runs27. If α reduces to one, then ν₂(α−1)=ν₂(Y−1)
by α(α−1)=JY−1. Both seed branches at two exist and
the usual argument applies. The branch at zero has odd
integral order h+1, the other is a unit.

If α reduces to zero, then ν₂(α)=(h+1)/(2h) instead.
Both seed roots are units, reducing to roots of P over
𝔽₄. To exclude a square of β/2^b use the relative norm

    (1−3J₀α)/2^(2b).

The numerator differs from one by an element of odd
integral order h+1<4h. Such a unit cannot be a square
in K(Y) at two. Indeed if it were x² then x reduces to
one, and (x−1)(x+1) has order either at least 4h or
twice the order of x−1. This also excludes negative four
times a fourth power since its quadratic norm is a square.

In both cases a unit branch forces any odd subdivision
prime giving a power to divide b, as the dyadic index
is a power of two. For three the seed roots reduce to
−1 and the absolute ramification index at three is a
power of two. The relative trace of a cube root therefore
gives the same contradiction as in Runs27. This proves
subdivision irreducibility by the binomial criterion.

The selected factor has the input rate in the split case.
It cannot reuse the input prime since P(q)≡1 modulo q.
This yields a distinct payment at that rate under the
same accounting assumptions, without a strict increase.
It does not prove a full-degree continuation after this
gap for arbitrary earlier words.
