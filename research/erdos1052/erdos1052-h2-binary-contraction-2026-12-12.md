# Removing a single binary seed prime

Write A for the binary exponent of a unitary perfect number. The
[general cut identity](erdos1052-shifted-transfer-and-power-sum.md)
permits exact reductions of A. Here is a single-row version with a
uniform depth bound, and an application to the fixed component 3^19.

## A bounded reduction for H2

If A = a+k with a,k positive and
\((2^k-1)p=2^A+1\) for a simple prime p, remove p and change A to a.
Indeed the two affected factors satisfy
\[
  (1+2^A)(1+p)=2^k p(1+2^a).
\]
The number itself is divided by the same factor \(2^k p\).
Every other odd prime power stays fixed. Conversely the operation can
be reversed whenever p is prime and absent in the smaller number.

Only k = 1 or 2 is possible. Modulo \(2^k-1\), the original seed is
congruent to \(2^{A\bmod k}+1\), positive and at most
\(2^{k-1}+1<2^k-1\) for k at least 3. Restrict to p different from 3.
A prime seed then requires even A. A seed equal to 3p requires A
equal to 1 or 5 modulo 6 by the powers of two modulo 9. Either step
lands at an odd exponent. Two successive drops by two can only take
1 to 5 to 3 modulo 6, after which neither step works. Thus at most
three primes are removed, and the total exponent drop is at most five.

In H2 any such p differing from the repeated prime z is automatically
simple. It occurs in the successor product 2N and is odd, so it divides
N. Its square cannot divide N by hypothesis. This gives a reduction
to the subfamily with neither eligible seed type. A bound L on A there
gives L+5 on the full family. Finiteness also lifts directly, since
each smaller number has at most two inverse steps and the depth is at
most three. Seeds involving z itself are left in the reduced family.

## Consequences for the sole repeated odd component 3^19

These applications use the local computer-assisted results for
[odd exponents](erdos1052-h2-3e19-odd-layers-2026-12-12.md) and
[thirteen small supplies](erdos1052-h2-3e19-deep-cover-2026-12-12.md).
The first forces odd A to be a prime at least 257. The second gives
A congruent to 1 modulo 3 for odd A at least \(2^{169}\).

* For A odd the seed contains 3 exactly once, by expansion modulo 9.
  If its quotient by 3 is prime, A-2 must also be prime and at least
  257 by contraction. Thus A is 1 modulo 3. Moreover A-2 must be
  below \(2^{169}\), since it is 2 modulo 3. The only possible odd
  A at or above the threshold is then \(2^{169}+1\), divisible by 3.
  Hence every odd A at or above the threshold has **at least two
  distinct simple seed primes**. Distinctness follows from their
  unit supply in 2N.
* If A is \(2^t\) and the Fermat seed is prime, contraction gives
  another solution at \(2^t-1\). Thus \(2^t-1\) must be a Mersenne
  prime at least 257 and t must itself be prime. This replaces the
  [finite list of forbidden multiples](erdos1052-h2-3e19-fermat-prime-index-progressions-2026-12-10.md)
  by exclusion of every composite height in this prime-seed case.
  It places no such restriction on composite Fermat seeds.

Consequently, to bound A for 3^19 it suffices to bound the subfamily
with at least two distinct simple seed primes. This is still open.

In fact the total drop is at most three in this family. Two successive
drops by two from odd A would give the three primes A, A-2 and A-4,
all exceeding 3, but one is divisible by 3. Thus there is at most
one drop of each kind. For a bound L on the subfamily with at least
two simple roots the full bound is L+3.

## Verification scope

[H2BinaryContraction.lean](../../experiments/H2BinaryContraction.lean)
uses the pinned Formal Conjectures definition of unitary perfection.
It proves the product equivalence, the bound on successive drops with
p different from 3, and the abstract bound L+5 given the descent step.
The counting argument applying the step to H2 and the sharper 3^19
consequences above are on paper. To replay from the Formal Conjectures
project at 9097e2f90e66d2f6244209cb1c07f7120d17ec53 with Lean 4.33.1,
set FILE to the absolute path and run

    lake env lean -DautoImplicit=false "$FILE"
