# A lost odd valuation forces a new prime

**Exclusion for #1052.** Suppose n is unitary perfect, v₃(n)=6 and
only 3 and 5 may split. Write a=v₂(n)=2m with m odd as proved in
[SixBudget](SixBudget.md). Then **every prime divisor of m is 1 or 3
modulo 8**. In particular neither 5 nor 7 divides a. This eliminates
the entire case of the double-exponential lower bound in
[BinaryLifts](BinaryLifts.md).

The new step applies the quotient observation in [LiftAscent](LiftAscent.md)
to the binary row and combines it with [BinaryHalves](BinaryHalves.md).
There is also a pointwise result for arbitrary splitting.

## Uniform count

For w=1,2 and m odd let Y=2^(wm)+1. Let R_w(m) count distinct primes
r>5 congruent to 2 modulo 3 with v_r(Y) odd. Count prime factors
of m with multiplicity in the following sums. For **every** odd m,

    R₁(m) ≥ ∑_{p|m, p≡2 mod 3} v_p(m),
    R₂(m) ≥ 2 ∑_{p|m, p≡5,7 mod 8} v_p(m) − v₅(m).

Each R is a lower bound for v₃(σ*(Y)). For any unitary perfect n
with a=wm, each counted prime either supplies 3 or receives extra
copies from an odd row. The latter must split. Thus R is bounded
above by the number of distinct suppliers of 3 among the prime
divisors of Y above 5 plus the number of split primes counted in
R which do not supply 3. Large valuations from a single supplier
cannot pay for multiple distinct primes. The estimates strengthen
[Ascent](Ascent.md) and give the lower-tail estimates of
[SeedSieve](SeedSieve.md) directly by its multiplicative summation
with no path removal needed.

## Why the old prime cannot disappear without replacement

For x≡1 modulo 3, let r be an odd prime 2 modulo 3 dividing x+1.
The odd quotient Q=(x^r+1)/(x+1) is 1 modulo 3 and contains r
exactly once by lifting. So Q/r is 2 modulo 3 and contains some
prime s≡2 modulo 3 to odd valuation. It differs from r and cannot
divide x+1 since evaluating the alternating quotient at −1 gives r.
The order of −x modulo s is r, hence s>r and its valuation stays
odd in x^r+1.

In particular if r has odd valuation in x+1 and u is odd, either
r∤u and the old valuation is unchanged, or r|u and the argument
applied to x^(u/r) gives a prime strictly larger than r with odd
valuation in x^u+1. The proof does not assume that successive
searches keep finding new primes. It uses the last multiplication
by r in the actual finite index.

For B≡1 mod 3 the count of such primes above any fixed cutoff ≥2
in B^d+1 cannot decrease when an odd index d is multiplied by an
odd prime p. The only old prime whose parity can change is p, and
any lost prime is replaced by a larger new one.

## Proof of both uniform counts

Build m by multiplying its prime factors in nondecreasing order.
At a step from b to bp put B=2^w, p^j exactly dividing bp, and

    Q=(B^(bp)+1)/(B^b+1),     F=(B^(p^j)+1)/(B^(p^(j−1))+1).

Only p can change among old primes. For w=1 and p≡1 modulo 3
or p=3 there is no loss among counted primes. For w=2 the previous
monotonicity suffices when p≡1 or 3 modulo 8.

In the other cases F yields the following new primes above 5 to
odd valuation, each of order 2p^j at base B.

* For w=1 the alternating sum gives F≡p≡2 mod 3 and one such
  prime by [Ascent](Ascent.md).
* For w=2 the two half quotients give two such primes, except for
  p=5 where we keep one and omit 5 itself.

Every prime of F has that exact order, except possibly p itself.
Indeed any earlier order forces the prime to divide the denominator,
and the alternating sum forces it to equal p. This exception is
possible only if p divides B+1, in which case it occurs once by
lifting. All exact-order primes exceed p. They are new and their
valuations in Q equal their valuations in F since b/p^(j−1) has
no prime factor larger than p. Thus F divides Q and the exact-order
primes just selected are coprime to Q/F. For the exceptional p=5
at B=4 both F and Q contain 5 once.

If a counted old prime is lost, it is p>5, p≡2 mod 3. Here F is
coprime to p. For w=1 both F and Q are p modulo 3. For w=2 both
are 1 modulo 3. Therefore Q/F is 1 modulo 3 and contains p exactly
once. After removing p, an additional prime 2 modulo 3 occurs to odd
valuation. It is new since Q shares no old prime other than p.
It exceeds p by the order of −B^b, and differs from every prime
of F. This pays for the loss **in addition** to the new primes
already selected. Summing the increments proves both bounds.

## Applying the result when v₃(n)=6

The only suppliers of 3 are 11, 17, 23, 29 and one of 47 and 59.
In the binary row every prime is 1 modulo 4 and 17 already receives
from 67. Thus only 29 can count in R₂(m). The count forces every
prime divisor of m other than possibly 5 into classes 1 and 3
modulo 8. In particular 7∤m, so 29 does not divide 4^m+1 since
the order of 4 modulo 29 is 14. Now R₂(m)=0 and 5 is excluded too.

Alternatively, 41 and 113 have valuation one in 4^5+1 and 4^7+1
respectively. Either index dividing m forces an odd-valuation prime
above 29 by replacement, which is impossible. This direct proof
also shows that under the small additional splitting hypothesis in
SixBudget, either divisibility requires a split prime above 29 in
the binary row. Without the no-additional-splitting hypothesis that
possibility is still open.

For **every** d|m, R₂(d)=0 by monotonicity. In particular no prime
r>5 congruent to 2 modulo 3 divides both m and 4^m+1. Otherwise
apply the quotient observation at x=4^(m/r), using Fermat to get
r|x+1. Any such r dividing 4^m+1 must satisfy 2^(r−1)≡1 mod r²,
by even valuation, r∤m, and lifting from the order of 2.

## A further restriction on f=v₅(n)

Write f=2^s u with u odd. SixBudget gives s=2 or s≥4. Every odd
prime of 5^f+1 is 1 modulo 8 by order, so among the suppliers of 3
only 17 could occur. It is already supplied by 67. Thus for every
d|u no prime above 5 congruent to 2 modulo 3 occurs to odd valuation
in 5^(2^s d)+1 by monotonicity with B=5^(2^s).

The witnesses already found for [LiftAscent](LiftAscent.md) at
s=5,7,9,11,13 therefore apply. At s=4 the factor 2593 cannot be
simple, as it would force 1297 to pay 11 already supplied by 43.
At s=6 the factor 769 would pay 7 already supplied by 13.
Lifting forces 2593 or 769 respectively into u, where the subindices
16·2593 and 64·769 yield the forbidden primes 259548929 and 142824833.
At s=8 the factor 1655809 must lift since it would pay 13 already
supplied by 103. Thus

    s=2 or s≥8,     s∉{9,11,13},     s=8 implies 1655809|u.

When 59 supplies 3, [BinaryHalves](BinaryHalves.md) excludes s=2,
so 256|f. None of these restrictions proves finiteness.

## Verification

Run `sh check_replacement_lean.sh` from this directory. The script
compiles the existing LiftAscent module in a temporary directory.
[Lean](Replacement.lean) proves the larger replacement prime for
even x, persistence through any odd multiplier, and the explicit
5 and 7 implications without a bound on the multiplier.
[Axiom report](Replacement.log). The application of the supplier
classification and the general counting proof are written mathematics.
[Finite checks](check_replacement.py) test both counts and the
additional witnesses at 5. [Arithmetic output](replacement_checks.log).
