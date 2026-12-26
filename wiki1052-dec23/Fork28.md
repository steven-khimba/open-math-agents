# Two independent paths from each odd starting exponent

Use the hypotheses on a, the limiting fields and the heights of
[Runs27](Runs27.md), with finite radical rate R. Let Δ be the
diffuse rate, G the visible rate at exponents coprime to six and
U the visible rate at primes one modulo four whose exponents
are odd multiples of three. Then

    Δ + G + U/6 ≥ 1.

More precisely the weight w=2/3^(j+1) of each binary start j can
be covered by one of the following charges, disjoint across starts.

* At least w from Δ or G.
* At least 8w from U when the starting prime has even exponent.
* At least 6w from U when the starting prime has odd exponent
  divisible by three, from two distinct terminals of rates at
  least 4w and 2w.

This improves the denominator four in Runs27. The extra path
uses a variable number of linear steps, switching at the first
negative residue modulo three. This keeps the original factor
three in the denominator to exactly the first power.

## Main path

Use the last construction of Runs27, with one Q allowed
immediately after the seed before the next T. A missing mark
or a prime with exponent coprime to six pays at least w.
Otherwise the path stops at an unsupported mixed step after
Q and pays at least 4w from U. If the seed already has even
exponent its first Q is never removed. The only possible
two-step prefix ending in Q in that case is QQ. The gap of
two after the seed is admitted, so a stop needs at least
three retained steps, giving 8w. This also applies if the
first retained step becomes Q by peeling.

## Second path and the affine prefix

Suppose the seed prime p=P(x)/(3J) has odd exponent divisible
by three, where x=2^(a/3^(j+1)) and P(X)=X²−X+1.
In addition to the main mark P(p), use p+1. Follow y+1
as long as y has odd exponent divisible by three and y≡1
modulo three. Stop on any missing mark or exponent coprime
to six. Otherwise the new prime is (y+1)/M with M even,
prime to three and of negligible log rate, as in
[OddChain13](OddChain13.md). The successive values are

    y=(X²−X+C)/B,      C←C+B,      B←BM,

starting with C=1 and B=3J. Every mark has full rate w
by OddChain13. Their increasing C and bounded R preclude
infinitely many such steps. At the end, after at least one
linear step,

    ν₃(B)=1,     C≡1 mod 3,     ν₂(B)=ν₂(C)=s≥1.

The last equality follows from the actual odd prime value
since the power of two x dominates the coefficient heights.
The critical value c=(4C−1)/(4B) has the actual residue of y
at three since x≡−1 and x−1/2 is divisible by three. More
precisely y−c=(x−1/2)²/B has positive order. Also 0<c≤1
by the recurrence c←(c+1)/M.

## Leaving the affine prefix

If y has even exponent take Q steps until the first odd exponent.
Otherwise y≡−1 modulo three and its exponent is an odd multiple
of three. Begin with T₋ and take consecutive mixed steps, then
Q steps until the first odd exponent after a Q. Stop in either
phase for a missing mark or a good exponent. At a square after
one or more consecutive T₊ with denominator one, peel them
as in Runs27. This never removes the initial T₋. Only Q steps
are used after the first retained Q.

Here are the changes to the irreducibility argument in Runs27
needed for this new seed. Write Y for the inverse output of
the affine prefix. The discriminant of the equation for X is

    4B(Y−c).

At a power endpoint the propagated critical value is a unit
at three. Indeed it starts in the actual residue and remains
there by the rules for T₋, T₊ and Q. The rational norm test
of Runs27 applies unchanged. At the very first mixed endpoint
we have c≡−1 and ν₃(4B(ζ−c))=3/2 for a primitive sixth root
ζ. Thus the discriminant cannot be square in ℚ(ζ). At later
mixed endpoints stop the norm before the last mixed map. Its
input has the actual critical residue and both last-map tests
of Runs27 apply, since the multiplier is rational. All internal
inversions are the same as in Runs27.

At two the affine quadratic has simple branches zero and one.
When t=ν₂(Y−1) is positive, it is less than one with odd
numerator and denominator equal to the absolute ramification
index e, an even power of two. On the zero branch the order
of X is s+t, since C/B is an odd dyadic unit. Thus e(s+t−b)
is odd for any integral subdivision offset b. When t=0 the
index is one and the unit branch suffices for b odd if N
is even. In both cases the unit branch leaves only cubes
as possible odd subdivision obstructions. At three the roots
of the affine quadratic reduce to −1 and are conjugate with
sum one, so the trace proof of Runs27 applies. This proves
persistence under subdivision.

As a result a continuing path must reach the first retained
Q and then terminate, since each step grows the rate by at
least two except for peeling, which occurs only once. If
neither Δ nor G has been used the terminal prime has exponent
an odd multiple of three and divides a power of even degree
plus one. It contributes at least 2w to U.

## Separating the paths

For every root of every second-path mark after the seed,
the original seed coordinate p satisfies ν₂(p−1)≥1.
Indeed the inverse values after the affine prefix are integral
at two by monic equations. The first linear step reads
p=M y₁−1 with even M and integral y₁. This also covers a
mark in the affine prefix, starting the inversion at zero.

No main-path mark has such a root. The seed itself has p=0
at its roots. Both Q and T preserve the condition ν₂(p−1)≥1
in the forward direction. For Q use that p^H−1 has order at
least two and D is odd. For T use P(p)≡1 modulo two and an
odd denominator. Neither a primitive sixth root nor a primitive
root of order 2H has distance order at least one from one.
The argument holds at every dyadic place and survives all
common subdivisions.

Thus the two paths cannot share a full-rate visible factor
by the polynomial accounting of Thirds13. Equivalently a
common large prime would divide a nonzero resultant of
negligible log size. Across starts all the chosen rates
are powers of two times their own w, so distinct three-orders
separate them. For early stops choose just one missing or good
mark at each such start. Missing polynomials are coprime on
common refinements and their sum charges Δ as in Runs27.
Summing the stated alternatives over finite initial sets
and passing to the limit proves the bound.

## When the two paths pay eight units

There is a further restriction on the six-unit alternative.
Let i≥1 be the number of linear steps on the second path.
If i is odd we can require **at least 8w in total** instead,
unless an early charge from Δ or G is available.

Indeed write B_j,C_j for the coefficients after j linear
steps and A_j=(4C_j−1)/3. For j<i the actual output has
residue one modulo three, so B_j/3≡A_j modulo three by the
critical residue calculation. We have

    A₀=1,     A_(j+1)=A_j+4 B_j/3 ≡ −A_j mod 3.

For i odd this gives A_i≡−1. If the second path begins its
nonlinear steps at T₋, it already pays at least 4w upon reaching
an odd exponent after Q. Otherwise take its first Q, of power
H. The only possible premature stop with rate below 4w is
an odd multiple of three on the immediate Q output with H=2.

We can pass that mixed test, in fact for every H. When the
Q output is −1 modulo three the critical input matches, and
the full norm to the sixth-root field has half-integral
three-order as in Orders18. For output one the Q inverse
V^H=2Dζ−1 generates a totally ramified local extension of
ℚ₃(ζ) of degree H. The affine discriminant is

    −3 (A_i − 4(B_i/3)V).

The bracket reduces to −1 in 𝔽₃ and −3 is square. The
discriminant is therefore nonsquare. The dyadic argument is
unchanged. Continue with consecutive T maps and then pure
steps. Critical agreement is preserved, so all subsequent
mixed endpoints after a T and power endpoints pass with the
same proof as above. If a final square causes peeling it leaves
at least the initial Q and one further Q. Thus a second-path
terminal in U pays at least 4w in these cases.

Consequently any shortfall from 8w without early stop requires
all of the following. The main retained prefix is T₊ followed
by a square with the first unsupported mixed test there.
The side path has a positive even number of linear steps,
then a square followed immediately by an odd multiple of
three. In particular the first side prime (p+1)/M must have
residue one modulo three and exponent an odd multiple of three.

## Checks

[Exact polynomial checks](fork28.py) cover 12 affine prefixes,
312 irreducibility tests and 468 comparisons of roots between
the paths via polynomial gcds. These are formal examples.
They do not test the height hypotheses or assert prime values.

## The shortfall also requires two unbounded seed factors

There is another path choice when y=(p+1)/M, the first side
prime, has residue one and odd exponent divisible by three.
Test P(y) immediately. If the quadratic for X over ℚ(ζ) is
irreducible, the same dyadic and trace arguments prove persistence.
Then take consecutive mixed steps followed by pure steps until
the first odd exponent after Q. This works exactly as before:
the seed critical input at y agrees modulo three and the first
T₊ preserves agreement. If peeling removes every mixed step,
use the odd-length extension above with i=1. Hence we obtain
at least 4w on this side or an early charge.

A split in this additional test forces a strong condition on
the **original** seed cofactor J in p=P(x)/(3J). The discriminant

    −3−12J + 12JM ζ

must be a square (u+vζ)² with u,v integers by integrality.
Choose v positive. Equating coefficients gives

    v²−u²=12J+3,       v(2u+v)=12JM,       ν₂(M)=ν₂(1+3J).

The last equality uses the actual odd prime y. Also J≡1 mod 3,
and every prime divisor l of J tends to infinity, uniformly
for a fixed start. Indeed ord_l(2^m)=6 implies ν₃(ord_l(2))
=1+ν₃(m)→∞, where m=a/3^(j+1). The case J=1 is impossible.
The only positive v from the first equation are 4 and 8.
Checking u=±1 and ±7 respectively leaves only M=2 integral
and positive, of incorrect two-order.

For unbounded J write J=J₁J₂ by assigning each entire prime
power to v or 2u+v respectively. This is possible since no
prime of J divides both by the first equation. Then **both
J₁ and J₂ tend to infinity**. Otherwise one equals one on
a subsequence and J divides one of v and 2u+v. Thus v≥J/3.
Put r=v−|u|. Since r≤(12J+3)/v it is bounded, so fix it
and the sign of u along a subsequence. Now

    2rv=12J+3+r².

The divisibility J | v is impossible for large J. If J divides
2u+v and u≥0, then J divides 9−r² so r=3. This gives
v=2J+2, u=2J−1, M=J+1. But exactly one of J+1 and 3J+1
is divisible by four. If u<0, then J divides 3r²−3 so r=1.
This gives 2u+v=2−v<0, also impossible.

In particular when all binary seeds used have J equal to one
or a prime power, we obtain Δ+G+U/8≥1. More generally the
eight-unit conclusion applies separately at every start where
the displayed discriminant is nonsquare or where the other
conditions for a shortfall fail.

## Three groups are actually necessary

The allocation can be sharpened without a size threshold.
Modulo three, v²−u²=3(4J+1) has order one and v(2u+v)
is divisible by three. Thus v,u are units with v≡u mod 3.
They have opposite parity and v must be even. In fact
v(2u+v) is divisible by eight and u odd. If v≡2 mod 4,
then v²−u²≡3 mod 8 instead of 7. Hence 4 divides v.
Write

    k=(v−u)/3,    l=v+u,    kl=4J+1,
    A=J₁,         B=J₂,     m=v/(2A),   n=(2u+v)/(6B).

Here k,l are positive odd, m is even, n is odd and positive,
and mn=M. Direct substitution yields

    k=Am−Bn,       l=Am+3Bn,
    k²−1=4B(A−kn),      3k²+1=4A(km−B).

If k=1 then A=n, and l=4J+1 yields v=2J+2,
u=2J−1, already excluded by the two-order of M.
Thus A>kn≥k. Consequently

    km−B=(3k²+1)/(4A)<k,      B>k.

But B divides ((k−1)/2)((k+1)/2), a product of coprime
integers both smaller than B. Both must supply a nontrivial
group of prime factors of B. Together with A this gives at
least three distinct primes in J. In the actual limiting
family each of the three groups tends to infinity.

Thus the stronger conclusion Δ+G+U/8≥1 holds if all initial
seed cofactors J have at most **two** distinct prime divisors.
This does not require the analogous restriction on internal
cofactors. The [finite log](fork28.log) also records 144
odd-prefix extension tests and the direct divisor search for
all J≡1 mod 6 below 100,000. The latter found no split with
the necessary two-order, even before imposing prime support.
