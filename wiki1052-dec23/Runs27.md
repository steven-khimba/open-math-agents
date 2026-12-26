# Arbitrarily many consecutive mixed steps and repeated switches

Use the binary starts and conditional accounting of [Orders18](Orders18.md).
Here is a pointwise polynomial result independent of the height inputs.
Write P=X²−X+1. The seed is T₋=P/(3J). After the seed use

    Q=(X^H+1)/(2D),     T₋=P/(3J),     T₊=P/J,

with H a power of two ≥2, J,D positive odd, J≡1 mod 3 and 3∤D.
Both T maps output residue one modulo three. Choose T₋ on residue
−1 and T₊ on residue one. Q outputs D modulo three. The new map
T₊ is the mark at an odd exponent divisible by three on residue one.
Its denominator satisfies these rules since every prime divisor
of P(q) other than three has order six for q, and 3∤P(q) here.

**Theorem.** Allow arbitrary runs of T steps, including directly
after the seed, and any final run of Q steps. Between successive T
steps (including the seed and the tested numerator) allow

* zero Q steps,
* three or more Q steps,
* two Q steps if the first Q has H≥4 or the preceding T is T₋
  or the second Q outputs −1.

For the next numerator subject to these rules, the polynomial in
the original variable remains irreducible on every substitution
X=2^b Z^N with b≥0, N≥1, b odd if N even, and gcd(b,N) having
no odd prime divisor except possibly three. There is one exception
at the tested numerator, a square step immediately after T₊ with
J=1. In that case use the factor described below. An internal map
is allowed even if its own numerator previously split. The claim
concerns the final numerator after the seed.

## Tracking the critical points

Invert from ζ, a primitive sixth root at a P endpoint or a primitive
2H-th root at a power endpoint. At any earlier T=P/B with output U
the discriminant is 4B(U−c), c=3/(4B). Assume downstream degrees
are full. For any segment R from U to Y, the norm to ℚ(Y) is

    (−4B)^deg(R) (R(c)−Y)/lc(R).

This includes the identity segment. All inverse values generate
their downstream values. This formula follows by evaluating the
monic minimal polynomial at c.

The critical output c reduces to one for T₋ and zero for T₊.
At the next consecutive T₊ both zero and one go to one. In a Q
run the first Q sends zero to −D and either unit to D. The second
Q therefore restores agreement, maintained thereafter. In
particular at every later T₋ the critical input is −1 and the
output one, using P(−1+3z)/3=1−3z+3z². All critical values are
integral at three. These assertions apply to each earlier T separately.

## Power endpoint

After at least one intervening map the final critical input C is
a unit. Taking the norm all the way to ℚ forces C^H+1 square
if the discriminant splits, impossible modulo three. The same
holds immediately after T₋. Immediately after T₊ the necessary
condition is that (4J)^H+3^H be a square. The two legs of the
primitive right triangle are (4J)^(H/2) and 3^(H/2). The coprime
odd factors obtained by subtracting and adding the even leg to
the hypotenuse have product 3^H. Hence

    2(4J)^(H/2)=3^H−1.

The two-adic orders H+1 and 2+ν₂(H) agree only at H=2, giving J=1.
There the genuine splitting is

    P(Y)²+1=(Y²+1)((Y−1)²+1).

Select Y²+1. This is the ordinary power endpoint on the shorter
prefix. At the prime graph level Y is the input prime of T₊.
The selected factor divides the actual payment of P(Y) and has
the same rate as P(Y). If it supplies a visible prime, replace
the T₊ and square by one Q on Y for further polynomial work.
The prime is distinct from P(Y) since Y²+1−P(Y)=Y. Use the
gap rules on the shortened word. Consecutive exceptional T₊
steps require the additional argument below.

Peel the entire terminal run of T₊ with J=1 when H=2. At every
peel the new numerator divides the previous one. The eventual
Y²+1 is irreducible on subdivision by the nonexceptional result.
For r peels its rate is 2 times the rate at Y, or 2^(1−r)
times the rate at the last peeled output. Thus one cannot count
the full original rate in general. One may discard the peeled
outputs from the selected path. Replacements keep at least
the last Q, so that the retained path grows in degree at each
new retained step. In a long run of T steps the original mixed
rates already grow geometrically until the power endpoint.

## Mixed endpoint immediately after T

For the nearest T alone the discriminant has rational norm

    16B²−12B+9.

For B≥3 this lies strictly between (4B−2)² and (4B−1)²,
and for B=1 it is 13. For every earlier T stop the norm before
that nearest map, at Y with P(Y)=B_last ζ. Write C=R(c).

If the nearest map is T₊ then C reduces to zero or one. At three
the reduction of Y solves P(Y)=−1, irreducible over 𝔽₃. The
extension of ℚ₃(ζ) is unramified quadratic. The residue norm of
C−Y is P(C)+1=−1, a nonsquare. Every rational multiplier is
square there since −3 is square and the residue field is 𝔽₉.

If the nearest map is T₋ then C≡−1 and

    Y=(1 ± √−3 √(1−4J_last ζ))/2.

The second radicand reduces to −1, giving an unramified quadratic
extension of ℚ₃(ζ). Thus C−Y has valuation 1/2 with ν₃(3)=1.
A rational multiplier cannot change its odd integral order in
this field. This finishes both cases.

## Mixed endpoint after a Q run

For final residue −1 the full norm works as in Orders18, since
the critical input agrees and C−ζ has valuation 1/2. For final
residue one use the last two Q maps. The final inverse V is a
uniformiser over ℚ₃(ζ) as in Local26. At the penultimate Q of
power h, the inverse Y reduces to a root θ of X^h+1. Stop the
norm here. If the critical input of this penultimate Q is a
unit, the even-degree orbit argument of Local26 applies verbatim.

The only other possibility is zero after T₊ with precisely two
Q maps. For h≥4 the degree of θ over 𝔽₃ is h/2. Indeed for
even f the order ν₂(3^f−1)=2+ν₂(f), so h/2 is the first f
giving divisibility by 2h, and the exact two-part is 2h.
Consequently θ of order 2h is nonsquare, as is −θ since the
degree is even. Rational multipliers are squares as in Local26.
This explains the restriction at h=2.

## Dyadic inversions and subdivision

At a mixed endpoint ζ reduces outside 𝔽₂ at two. Inverting any
number of T steps before the first backwards Q preserves this
property since P sends both elements of 𝔽₂ to one. Each extension
is unramified locally by the unit derivative. Thus t=ν₂(U−1)
is still zero with absolute ramification index one. At a power
endpoint start instead with t=1/H and index H.

Each Q inversion of power h gives t_new=(1+t)/h by the repeated
squaring calculation of Orders18. The denominator multiplies by
h, forcing the full degree and the new ramification index. Once
0<t<1 each T inversion has the two simple branches zero and one
modulo two. Choose the latter to preserve t and the index. This
proves all the required power degrees jointly with the preceding
quadratic tests, by induction backwards.

At the seed use both dyadic branches when t>0 as in Orders18.
When t=0 there has been no Q and the seed roots are units with
index one. Thus division by 2^b gives odd order if N is even,
excluding squares and negative four times fourth powers. In both
cases a unit branch forces any odd subdivision prime yielding a
power to divide b. Only three remains. All inverse values are
integral at three. The seed roots reduce to −1, and the ramification
index is a power of two. If one seed root is a cube then its
conjugate is too. The relative trace s and norm v of a cube root
give s³−1=3sv with both s,v reducing to one. Expanding forces
ν₃(s−1)=1/3, impossible. This proves irreducibility by the
binomial criterion as in Orders18.

## All words of length three after the seed

For prefixes of this length the remaining cases can be filled in.
Here letters denote the three successive numerator choices, with
T indicating the appropriate sign. For the seed followed by QT,
use Orders18 for residue −1 and [Orders19](Orders19.md) for
residue one in the limiting family. In the latter case the
integral norm test leaves only bounded seed cofactors for fixed
H, and a bounded seed J is one, impossible for a split.
This is the conditional part of the argument.

For QTT, the last T inversion passes by the immediate discriminant
test. For the seed, its critical value agrees through Q, so the
mixed endpoint immediately after T argument applies for either
sign. For QTQ the earlier seed critical value likewise agrees and
the power endpoint argument applies including its stated exception.

For TQT, the internal map is T₊. At final residue −1 the seed
test is the ordinary full norm. For T₊ itself choose a place at
three with V^H=2Dζ−1 reducing to V=−1. This is possible by
simple lifting since D≡−1 and the Q inversion has full degree.
Then 4JV−3 reduces to −1 in 𝔽₃ and is nonsquare.

At final residue one the critical output zero of T₊ goes to
−1 under Q, so the full norm passes for this T₊. For the seed
stop at the inverse Y of T₊ with P(Y)=JV. The discriminant
4JV−3 has order one in the local uniformiser V, so the quadratic
is ramified with unchanged residue field 𝔽₃. Here Y reduces to
−1. The seed discriminant 12J_seed Y−3 is −3 times a unit
reducing to −1, hence nonsquare. This proves TQT. All these
cases have the same dyadic and subdivision proofs. The other
five words are directly covered by the theorem.

## A quantitative consequence for the whole family

Under the field and height hypotheses of Orders18 and Orders19,
write R for the finite limiting binary logarithm of the radical
divided by a, Δ for its diffuse part, and G for the sum of visible
rates at primes whose exponent is coprime to six. Then

    R + 14(Δ+G) ≥ 15.

In particular under tightness, if all visible exponents are
divisible by two or three then R≥15. Equivalently a tight R<15
forces G≥(15−R)/14. This is a necessary condition, not finiteness.

Indeed follow every fixed start j of weight w=2/3^(j+1) up to
three retained steps after the seed. Stop early at an exponent
coprime to six or a missing mark. Otherwise choose Q for an even
exponent and T for an odd multiple of three. As in Graph15 all
powers used are fixed along the limiting path under bounded R
by the exponent bound for visible bases. Indeed rational abc on
q^e+1 gives q^e ≪ (q rad(n))², since all its prime factors divide n.
For a positive rate of q and bounded R this bounds e. At the exceptional
factorisation discard the peeled outputs and append Q instead.
This procedure terminates because the number of retained Q steps
never decreases and strictly increases on every replacement.
Between replacements the retained length strictly increases.

For a completed path the four retained prime rates sum to at
least (1+2+4+8)w. An early stop supplies at least w from G or
the diffuse marks. All retained rates and missing mark rates
are w times powers of two, so different starts have disjoint
rates by their three-orders. Within a completed path rates
increase strictly. Missing polynomials are coprime on common
refinements by irreducibility and distinct rates, so their
sum is charged to Δ by Orders18. If S is the sum of weights
of early stops then S≤Δ+G and R≥15(1−S)+S by first taking
finite initial sets of starts and then passing to their limit.

## Exact finite checks

[Script](runs27.py) and [output](runs27.log) cover all words
of lengths one to three after the seed and selected longer words.
There are 321 rational irreducibility checks across 100 cases
and seven exact divisibility checks for the replacement factor.
These verify examples of the polynomial argument only. The
height inputs and the limiting argument are not computer verified.

## Localising the weight left unresolved

There is a second form of the conclusion. Let U count visible
rates at odd primes p≡1 mod 4 with exponent an odd multiple of
three. Then

    Δ + G + U/4 ≥ 1.

Use a separate path selection for this estimate. Allow the
general gap rules plus a single Q between the seed and the
first later T. This extra initial gap works by Orders18–19.
It preserves the tracking argument for every subsequent step
since the seed critical output agrees from the start. In the
last-map tests for later endpoints, the critical input at that
first later T from the seed therefore agrees as required.

Stop at the first missing mark, an exponent coprime to six or
the first unsupported mixed test. The latter is necessarily
just after Q and after at least two retained steps, since
the single initial Q gap is allowed. Hence the current prime
divides y^H+1 with H even, so is one modulo four. Its rate
is at least four times the starting weight. The exponent is
an odd multiple of three by the choice of mixed test.

A power endpoint never requires a new completed gap. In the
exceptional factorisation the peeled suffix leaves the earlier
completed gaps unchanged and adds a Q at the end. An infinite
path is impossible under bounded R. Infinitely many replacements
would force unbounded retained Q count, and finitely many
would eventually force unbounded retained length. Either
forces unbounded individual rate. Summing over starts as
above proves the inequality. In particular with tightness
and no visible exponents coprime to six, at least four units
of rate must occur in this narrower residue class.
