# Following a quartic through odd exponents

Assume [OddChain13](OddChain13.md) with bounded tight radical and
its conditional geometry. At a fixed start write x=2^A, w=2A/a,
q=W(x)/B for the first even vertex assuming exponent 2-part two,
W=X²−X+C. Thus ν₂ B=ν₂ C, 3 divides B and C≡1 mod 3.
Small positive integers have log size o(a).

Track P_K=W²+B²K, initially K=1. Each rationally irreducible
P_K gives a **single prime of rate 2w**. If its exponent is odd,
advance K to K+L where the prime is P_K(x)/(B²L). The initial
L is twice an odd small integer, and subsequent L's multiply
by even small integers. Thus all later K are 3 modulo 4.
Another even exponent or a rational split must occur in finitely
many steps.

For K=1 use [Graph15](Graph15.md), the final argument for an
even ending with full degree. Otherwise put F=ℚ(√−K). A root α
satisfies W(α)=B√−K and the relative conjugate is 1−α. At two
F is unramified since −K≡1 mod 4. The right side minus C reduces
to zero, so the two roots lift separately and one is a unit.
Thus in testing α/2^b for a subdivision X=2^b T^N, b=A mod N,
even N excludes both squares and −4 times fourth powers by odd
valuation. Any odd prime p dividing N giving a p-th power must
divide b, hence A. For fixed N eventually only 3 is possible.

This would make α=γ³ with γ integral. Its relative trace t and
norm u over F obey 1=t³−3tu. Hence t is a unit in an imaginary
quadratic field, so |t³−1|≤2. A nonzero multiple of 3 in its
integer ring has modulus at least 3. Thus t³=1, forcing u=0,
impossible. The binomial irreducibility criterion proves persistence
under every fixed subdivision.

The marked-line and rotation arguments of [Tower12](Tower12.md)
and [OddChain13](OddChain13.md) now give the prime asserted above.
Indeed P_1(x)/B²=q²+1 is supported on n. Removing its large prime
leaves L with ν₂ L=1. Subsequently P_{K+L}(x)/B²=L(v+1) for
v=P_K(x)/(B²L), with only a negligible log cost from L. The
new prime divides v+1, giving the asserted update. Distinct K
give values with only small common divisors by subtraction.
Infinitely many distinct rate-2w primes contradict bounded R.

## Splits and a trace that survives all odd steps

Suppose ν₃(4C−1)=1 (in particular zero or one preceding odd steps).
A split means α belongs to F. Its integral trace has form 1±z
with z a positive integer. The imaginary part of W(α) gives
|Im α|=B√K/z. Comparing real parts gives

    4B²K=z²(z²+4C−1),
    P_K=∏_{±}(X²−(1±z)X+C+(z²±z)/2).

Conversely the identity gives the split, and z is small. Modulo
three, 3 divides z. The identity forces ν₃ K odd, so F ramifies
at three. Both roots of W=B√−K have ν₃(2α−1)=1/2 by squaring,
hence ν₃(α+1)=1/2. Neither is a cube in F, since a cube root
would reduce to −1 and cubing would give distance valuation at
least 3/2 from −1. Here K cannot be 1. At two at least one root
is a unit since the roots sum to one. The same subdivision test
therefore works for at least one pair, and for both when z is
even since each trace is odd. Each persistent quadratic gives
its own rate-w prime by the same marked-line argument.

For even z choose t=1±z with t≢7 mod 9, possible since the two
traces sum to two. The corresponding quadratic X²−tX+D has
D≡1 mod 3 and negative discriminant. Write its prime as
(x²−tx+D)/M with M small integral. Since x≡−1 mod 3 and t≡1
mod 3, M is divisible by three. Each odd step increases D by M
and multiplies M by a small integer divisible by two. This
preserves the congruence and negative discriminant. Trace odd
always gives a unit place at two, with unramified quadratic field
by odd discriminant. To exclude cubes, if α=γ³ let r,U be the
integral trace and norm of γ. Then U³=D, t=r³−3rU, so U,r≡1
mod 3 and t≡7 mod 9, impossible. Thus every such step preserves
the whole prime rate. Increasing D ensures distinct primes as
before, forcing another even exponent.

For odd z the unit pair has even trace and loses the unit place
after an odd step. See the C=1, B=3, K=3 example in Graph15.
The argument leaves this continuation and repeated splits open.
