# Full degree across an alternating suffix after a consecutive mixed pair

Use the maps, binary seed and subdivision conditions of
[Runs27](Runs27.md). Read words in forward order. Let

    B_r = Q₁ T₊ Q₂ T₊ ⋯ Q_r T₊,        r≥1,

with unrelated powers H_i≥2 and admissible cofactors. The last
T₊ denotes the numerator being tested, with no division.
In particular each Q_i outputs one modulo three.

**Full-degree cases.** Each of the following words gives the
entire numerator irreducible on every allowed subdivision.

1. Seed T₋, then a single T₊, then B_r.
2. Seed T₋, any prefix of Q and T₊ maps, then T₊ T₊ B_r.
   The prefix may be empty. It need not obey the gap rules
   of Runs27.
3. Seed T₋, any prefix of Q and T₊ maps, then Q_h B_r,
   with h≥4. Here Q_h denotes an extra pure map of power h.

Thus consecutive T₊ steps before a run of arbitrary single
pure gaps suffice even when the earlier prefix contains the
same gaps. The conclusion is pointwise and does not require
the height inputs. In particular these words can be continued
as ordinary input polynomials without the half-degree restart
of [Switch29](Switch29.md).

In cases 2 and 3 one may also allow internal T₋ in the prefix
provided the critical outputs of all quadratics in it and of
the seed stay integral at three through the prefix. This
holds, for example, if every internal T₋ there is immediately
preceded by at least two consecutive Q steps. The first Q
sends every finite residue to a unit, the second restores
agreement with the actual output, and T₋ applied to residue
−1 gives an integral unit. The same suffices if agreement at
each T₋ is checked directly.

## The alternating suffix

Use ζ a primitive sixth root, λ=√−3 and the completion of
ℚ(ζ) at three. Work backwards from the last numerator.
As in [Switch28](Switch28.md#resetting-the-uniformiser),
the last inverse V^H=2Dζ−1 has a uniformiser on the right.
Whenever V is the resulting uniformiser and the preceding
map is T₊, the equation

    P(Y)=JV,        P(X)=X²−X+1

has discriminant 4JV−3 of order one in integral valuation,
and Y+1 is a uniformiser of the extended field. Another pure
inverse Z^h=2EY−1 with E≡1 again has a uniformiser on the
right, since 2EY−1=2E(Y+1)−(2E+1). All these inversions
have full degree with residue field 𝔽₃. Thus at the input
of B_r the inverse value V is a uniformiser.

For case 1 one more T₊ inversion gives Y≡−1. The seed
discriminant is −3 times 1−4J₀Y. The latter reduces to −1,
a nonsquare in 𝔽₃, while −3 is already square. This proves
all quadratic degrees in this case.

## The consecutive pair and the preceding pure step

In case 2 the rightmost T₊ of the pair again gives Y≡−1.
The next inversion P(W)=J′Y reduces to

    (2W−1)² = −1.

It therefore has full degree, unramified with residue field
𝔽₉. Write i=2W−1 in that residue field. If a pure map
Q_h immediately precedes the pair, its cofactor E satisfies
E≡1 since the following map is T₊. Its inverse Z satisfies

    Z^h = 2EW−1 ≡ i.

Its residual roots have order 4h. Indeed h is a power of
two and i has order four. Over 𝔽₃ each such root has degree h,
by ν₂(3^f−1)=2+ν₂(f) for even f. Over 𝔽₉ its degree is h/2,
so the polynomial with i fixed need not be irreducible
locally. Full **global** power degree follows instead from
the dyadic argument of Runs27. All roots on both choices
of i are therefore available as local images. They run
through all primitive 4h-th roots. The lifts are unramified
over the preceding completion by simple reduction.

For clarity, over further pairs Q_g T₊ one can also see
the growth of the residue orders directly. If 2W−1 has
order 2^k with k≥2, then the preceding pure inverse Z
has Z^g≡2W−1 and the preceding T₊ inverse W′ satisfies
(2W′−1)²≡Z. Thus the new order is 2g times the old one.
The norm argument below avoids any restriction on the
length or form of the earlier prefix.

## One norm test for all earlier quadratics

Suppose an earlier quadratic P(X)/B has output U, and R
is the composition from U to a chosen inverse Z. Given
full downstream degrees, a square discriminant at U
would make

    (−4B)^deg(R) (C−Z)/lc(R),       C=R(3/(4B)),

a square in ℚ(Z), by taking the norm as in Runs27.
This includes the identity R. At the places used below
the residue extension over 𝔽₃ is even and −3 is square,
so every rational multiplier is square locally.

For the preceding pure inverse in case 2, the reduction θ
of Z ranges over primitive 4h-th roots. Every such θ is
nonsquare in 𝔽_(3^h), since the exact two-part of 3^h−1
is 4h. Thus C≡0 is allowed. For C≡±1 the product of
C−θ over the full set of roots is C^(2h)+1=−1 in 𝔽₃.
One Frobenius orbit has nonsquare product, so C−θ is
nonsquare in its residue field for some available image.
This proves all earlier quadratic degrees by induction.

If no pure map immediately precedes the pair, stop at W
instead. The propagated critical C reaching W is zero or
one modulo three. Indeed it is an initial critical output
or its last map is T, and P takes only zero and one on
𝔽₃. For a terminal T₋ in the prefix one uses the stated
integrality condition. The residue norm of C−W is
P(C)+1=−1, proving the same conclusion.

In case 3 the extra Q_h gives Z^h≡−1 since V is a
uniformiser. Thus θ runs over all primitive 2h-th roots,
now of even degree h/2 over 𝔽₃, nonsquare in that field.
The identical norm argument, with C^h+1 at C≡±1, handles
all earlier quadratics. This completes the local tests.

## Dyadic induction and subdivision

At two the initial ζ has residue outside 𝔽₂, and the final
pure inverse has distance order 1/H_r from one. Thereafter
choose the unit branch at each earlier quadratic. This
preserves the distance order t with 0<t<1. Every preceding
pure inverse of power h changes it to (1+t)/h and multiplies
its reduced denominator by h, forcing full power degree
as in [Runs27](Runs27.md#dyadic-inversions-and-subdivision).
This is a backwards induction interleaved with the norm tests
at three. In particular no full degree is assumed at a
quadratic before testing its discriminant.

Both seed branches are now available. The branch at zero
has odd integral order at two even after the subdivision
offset. The unit branch excludes every odd subdivision
prime except possibly three. At three the seed roots reduce
to −1 and are conjugate over the first row field, so the
relative trace argument of [Orders18](Orders18.md#subdivision-and-accounting)
excludes cubes. The binomial criterion gives the result.

## Boundary of the argument

For the bare word seed T₋ followed by B_r with r=1, use
[Descent29](Descent29.md). With r≥2 the new uniformiser V
at the input of B_r still gives 1−4J₀V locally square,
and its full norm is not the integral adjacent expression
of Descent29. The half-degree guarantee of Switch28 still
applies here. The extra pure square h=2 in case 3 is
also not covered when its critical input can be zero.
These conclusions do not establish unrestricted alternation.
