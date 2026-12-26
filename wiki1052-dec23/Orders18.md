# A single path escaping two classes of exponents

Use the hypotheses and conditional field and height arguments of
[Graph15](Graph15.md). In particular a=ν₂(n) tends to infinity
through odd integers with ν₃(a) tending to infinity and least
other prime divisor tending to infinity, allowing an empty minimum.
Call an odd prime base q of exponent e removable if

    2 | e       or       (3 | e and q ≡ −1 modulo 3).

After deleting **any fixed number of removable bases** the
remaining log₂ radical is at least (1−o(1))a. This allows
arbitrarily many changes between the two kinds of steps.
In particular under bounded tight radical, there are infinitely
many distinct primes of odd exponent satisfying

    3 does not divide e    or    q ≡ 1 modulo 3.

The gain over [Graph15](Graph15.md) is that any odd exponent
divisible by three at a prime congruent to −1 can now be passed
on the same path. It leaves odd multiples of three at primes
congruent to one. The argument does not give simultaneous
avoidance of both two and three.

## Maps

Fix a start X=2^m, m=a/3^(j+1) for fixed j≥0, and let
P(Y)=Y²−Y+1. As in Graph15 a successful initial mark is

    q₀=P(X)/B,      B=3b₀ odd,     b₀≡1 modulo 3,    q₀≡1 modulo 3.

For each even exponent take its 2-part H≥2 and use the step

    Q(Y)=(Y^H+1)/(2D).

For an odd removable exponent take

    T(Y)=P(Y)/(3J).

Here D and J are the positive odd cofactors after removing
the indicated factors two and three and the next prime.
All cofactors have negligible log at every fixed successful
step. The initial and T-output primes are 1 modulo three by
order six. In particular a T step cannot follow another T
step or occur first. At a T step J≡1 modulo three, by
P(−1+3t)=3(1−3t+3t²). At a Q step D is prime to three
since the input is a unit there. The output is congruent to
D modulo three.

The following pointwise assertion ensures the steps succeed
until a missing mark or a nonremovable prime. Given any such
prefix, write q_i=F(X) for its final polynomial. For the next
step, use the numerator

    F(X)^H+1      or      P(F(X))

as prescribed above. It is irreducible on every substitution
X=2^b Z^N where the only possible odd prime dividing both N
and b is three. The congruences at three are required also
for the input of the next step. In particular if the next
step is T the current input is −1 modulo three.

## Full global degree by two different local tests

Invert the next numerator starting at a primitive root ζ
of order 2H or 6 respectively. Put K=ℚ(ζ). An earlier
Q step requires a power inversion

    V^H = 2D U−1

where H now denotes that earlier step's 2-part. Each earlier
T step, including the initial mark with J=b₀, requires

    P(V)=3J U.

At two start with t=ν₂(ζ−1), equal to 1/H for an even
ending and zero for a mixed ending. In the latter case the
first inverse is necessarily a Q inversion. Each Q inversion
changes 0≤t<1 to (1+t)/H, by the repeated-squaring argument
of Graph15. Whenever a T inversion occurs, at the selected
dyadic place t lies strictly between zero and one. The
quadratic reduces to a polynomial with the two distinct roots
zero and one. Choose the root reducing to one. Its distance
from one has order t since ν₂(3J U−1)=t.

Consequently, once all downstream inversions have full degree,
the next Q inversion also has full degree. At the selected
place the absolute ramification index before this inversion
equals the reduced denominator of t, a power of two: it
starts this way, the selected quadratic branches are split
locally, and each Q inversion multiplies the denominator by H.
For the first Q after a zero initial order the new denominator
is H as well. This gives the required local degree H, hence
full global degree. The dyadic root choices are justified by
the following global nonsquareness test at each T inversion.

Take U with full downstream degree over K, so V₀(U)=ζ where
V₀ is the composition of all steps strictly between the
quadratic being inverted and the final numerator. This includes
the case V₀(Y)=Y. Put c=1/(4J). In the residue field at three,
c agrees with the actual output of the quadratic, namely one.
Following the composition from c preserves integrality and
agreement modulo three with each actual row. For Q this follows
from the unit denominator. For T the input reduces to −1 and
the identity for P(−1+3t) above gives the same output modulo
three despite division by three. Thus C=V₀(c) is integral at
three and agrees with the input of the final numerator.

The discriminant 12J U−3 is a nonzero rational multiple of
U−c. Its norm to K is a nonzero rational multiple of C−ζ,
by the full downstream degree already obtained. If it were
a square then:

* For an even ending, taking the norm further to ℚ makes
  C^H+1 a rational square, since H is even. This is impossible
  modulo three because C is a unit and C^H+1 reduces to two.
* For a mixed ending, C reduces to −1. In K=ℚ(ζ₆), the order
  of C−ζ at three is 1/2 because ζ+1 has order 1/2.
  Every rational multiplier has integral order. A square
  in this field has integral order, giving a contradiction.

Thus every required quadratic is irreducible, closing the
backwards induction. This includes the initial quadratic.
All inversions are over the rationals or the indicated fields
of algebraic numbers with actual integer cofactors.

## Subdivision and accounting

Let α be the final inverse root in X, so P(α)=B U for the
first prime value U. This last quadratic splits at the selected
dyadic completion, giving both a unit root and a root of order
t with strictly positive t<1 of exact denominator the absolute
ramification index, a power of two greater than one. The latter
root has odd integral valuation after dividing by 2^b. This
excludes squares and negative four times fourth powers. The
unit root forces any odd subdivision prime l giving a power
to divide b. Only l=3 remains.

At every place above three the inverse values are integral by
the monic inverse equations. The absolute ramification index
is a power of two because the starting cyclotomic degrees and
all subsequent extensions are built from quadratic steps.
Both α and 1−α reduce to −1. If α were a cube, the same
would hold for 1−α by conjugacy over the first row field.
Use the trace argument of [Graph17](Graph17.md).
If α=γ³, the relative trace s and norm v of γ over the
first row field are units reducing to one. Then

    s³−1=3sv.

The right hand side has order one. Expanding at one shows
ν₃(s−1)=1/3, impossible for an index prime to three.
Since 3|b in the remaining case this excludes α/2^b as well.
The binomial criterion proves the pointwise assertion.

Finally repeat the simultaneous accounting of Graph15 with
the new marks. At each step the marked binary line charges
the full degree rate. If there is a visible factor in the
initial field, persistence on every subdivision forces that
prime to take the full rate by Laurent factorisation, producing
the next map. Otherwise the diffuse radical pays the rate.
Each success multiplies the starting weight 2/3^(j+1) by
powers of two, increasing strictly at every step. Thus under
a bounded radical cap every fixed start stops and different
starts have distinct rate 3-orders. The missing marks are
coprime on common refinements by irreducibility and distinct
rates. Their costs plus the terminal prime rates sum to at
least one, and neither is removed by a fixed deletion of
removable primes. Failure of the bound would itself imply
bounded radical by Escape8, so no size cap is required.

## Finite algebra checks

SymPy confirmed irreducibility for all 103 tested substitutions
from the following recursion, including changes in both directions.
Begin with F=(X²−X+1)/3 and row residue one modulo three.
For each of at most four steps choose an even numerator
F²+1 or F⁴+1, or at residue −1 also F²−F+1. For the chosen
numerator test (N,b) among (1,0),(2,1),(3,0),(4,1), keeping
substituted degree at most 48. If continuing, keep only
unsubstituted degrees at most 24. Divide an even-step numerator
by 2D with D=1 or 5 and use residue D, or a mixed numerator
by 3J with J=1 or 7 and use residue one. These are polynomial
checks only and do not test the height assumptions.
