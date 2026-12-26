# A persistent factor at the short gap after arbitrary positive mixed steps

Use [Runs27](Runs27.md), with P(X)=X²−X+1. Consider

    seed T₋,  R,  T₊,  Q₂,  Q_h,  tested T₊,

where R is **any word of Q and T₊ ending in Q**, with the
actual residue rules. The two displayed Q steps have powers
two and h respectively, h any power of two ≥2. The case R
empty is already [Adjacent28](Adjacent28.md).

The final numerator has a rational irreducible factor of at
least the degree of the input, remaining irreducible on every
allowed subdivision. This is a pointwise bypass. It gives
the full numerator unless the displayed T₊ inversion splits.
In that case the selected factor has half the numerator degree.
Under the conditional accounting it gives a payment of the
input rate, disjoint from the input prime since P(q)≡1 modulo q.
It does not yield strict growth or identify the next polynomial
after a genuine split.

## Full degrees backwards over the chosen branch

Put K=ℚ(ζ), ζ primitive of order six, and

    V^h=2Dζ−1,       Y²=2E V−1,       P(α)=JY.

Here D≡J≡1 modulo three. Both power inversions have full
degree by Runs27. At three V is a uniformiser over K and
Y generates the unramified quadratic extension locally,
with reduction θ satisfying θ²=−1. Thus K(Y) has residue
field 𝔽₉. Every nonzero rational multiplier is a local square
since −3 is square and both residue signs are squares.

Suppose first that α belongs to K(Y). Choose the branch
reducing to −θ rather than 1+θ. **Every earlier inversion
has full degree by the same norm test at three**, including
the power inversions. Indeed the critical output c is
3/(4B) at T=P/B and 1/(2B) at Q=(X^g+1)/(2B). If S is
the segment strictly after this map up to and including
the last map of R, put C=S(c), allowing the identity.
Every c is three-integral, and all maps of R have unit
denominators there. The final Q sends any of the three
residues to a unit. If S is empty the map being inverted
is itself that final Q. Hence always C≡±1 modulo three.

Assuming full degrees downstream back to α, a square
discriminant at T, or a square radicand at Q, forces a
rational nonzero multiple of C−α to be a square in K(Y).
This is the norm calculation of Runs27 applied to the
linear multiple of U−c in either test, where S(U)=α.
But the residue norm of C+θ is 2 in 𝔽₃. This excludes
a square. It also excludes negative four times fourth
powers in the power inversion, since −1 is a square
locally at this place. The binomial criterion therefore
gives the full power degree. Inducting gives the asserted
degree down to the seed.

If α does not belong to K(Y), both local branches are
available at three by simple lifting and full degree. Use
the place of K(α) with α≡−θ. The same norm argument to
K(α) works for all earlier inversions. The dyadic and
subdivision arguments of Runs27 apply directly in this
nonsplit case.

## The dyadic test in the split case

At two K(Y) has absolute index 2h, residue field 𝔽₄,
and ord₂(Y−1)=(h+1)/(2h). If α reduces to one, its
distance from one has the same order. Take the unit
branch in each earlier T and use the usual dyadic induction
of Runs27 to the seed. This also proves the same split
conclusion for prefixes with internal T₋ if the selected
α is a dyadic unit and the earlier critical T outputs all
reach the end of R as units at three. Indeed only the T
norm tests are then needed at three.

Suppose α reduces to zero, so ord₂(α)=(h+1)/(2h).
Let β be an inverse seed root with P(β)=3J₀U and R(U)=α.
To exclude a square or a negative four times fourth power
of β/2^b, take its norm to K(Y). Up to a rational square
this is

    Norm(1−3J₀U) = M(C−α),    C=R(1/(3J₀)),      M∈ℚ*.

Now C is an odd dyadic unit. Each map sends odd rational
units to odd units at two, since the Q numerator has
order exactly one. We prove that **every rational multiple
of 1−α/C is nonsquare** in this completion.

Use the integral valuation v with v(2)=2h. Work modulo
terms of order h+2, a ring of characteristic two since
h≥2. The unit 1−α/C differs from one at odd order h+1.
Odd rational units reduce to one in this quotient. We
only need to check multiplication by two, up to squares.
Put u=V^(h/2)−1, so v(u)=h and

    2/u² = 1/(Dζ−1−u).

For h≥4 the denominator on the right is a unit square
in the quotient. Indeed Dζ−1 comes from the unramified
quadratic field and reduces to a nonzero constant in 𝔽₄,
and u agrees with (V^(h/4)−1)² modulo the specified
precision. Thus the product by two has the same obstruction.

For h=2 put π=(Y−1)/u, a uniformiser, and write c for
the reduction of ζ−1 in 𝔽₄. In the quotient modulo π⁴,

    u = c π²(1+π),       α = c π³.

For the first equality use
π²(Dζ−1−u)=E+(E−1)/u−π and v((E−1)/u)≥2.
The second follows from α(α−1)=JY−1. Consequently

    c (2/u²)(1−α/C) = 1+π²+(1+c)π³.

Here 1+c is nonzero and c is square in the quotient.
The odd coefficient precludes a square. In every case the
odd-order obstruction is valid because the quotient has
the expansion in a uniformiser over 𝔽₄ up to the stated
precision, and squares have only even exponents. This proves
the dyadic norm test.

Finally a dyadic unit seed root is available by taking
unit branches backwards. Starting with small α the first
backwards Q already gives a unit. The indices are powers
of two, so only three remains among possible odd subdivision
primes by the offset condition. All inverse values are
integral at three. The two seed roots are globally conjugate,
reduce to −1, and the index at three is a power of two.
The trace test of Runs27 rules out cubes. The binomial
criterion finishes the proof.
