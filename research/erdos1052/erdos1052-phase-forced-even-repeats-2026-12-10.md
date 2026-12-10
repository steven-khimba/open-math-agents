# Phase-forced complementary seed factors give even repeated bases (2026-12-10)

This generalises the exact two-arm example in
`erdos1052-two-arm-common-three-seed-obstruction-2026-12-10.md`.  A pair, or
any finite collection, of seed roots fixes a congruence class for the binary
exponent.  One integer computes every prime forced into all seeds in that
class.  Simple-column uniqueness then turns certain residue classes into
even-exponent repeated-base certificates.

Replay:

```text
python3 research/erdos1052/erdos1052-phase-forced-even-repeats-replay.py
```

## Exact phase coverage

Suppose the seed-root conditions reduce to one compatible class

\[
 a\equiv A\pmod L,\qquad 0<A\le L.                   \tag{1}
\]

For example, each root `r` has even order `o_r=ord_r(2)` and imposes
`a` congruent to `o_r/2` modulo `o_r`; the ordinary CRT either rejects the
roots or produces (1).  Define

\[
 G(A,L)=\gcd(2^A+1,2^L-1).                           \tag{2}
\]

Then the odd primes dividing **every** seed `2^{A+kL}+1`, `k>=0`, are
exactly the prime divisors of `G(A,L)`.

Indeed, a divisor of (2) sees `2^A == -1` and `2^L == 1`, so it divides every
seed in the progression.  Conversely, a common prime divisor of the first
two seeds divides

\[
 (2^{A+L}+1)-2^L(2^A+1)=1-2^L,
\]

and therefore divides (2).  Thus two representatives already give exact
arbitrary-modulus coverage.  No finite factorisation cutoff is involved.

In fact, (2) gives the full common divisor with multiplicities. Put
`g = gcd(A,L)`. If `L/g` is odd, raising `2^A = −1 mod G` to
that power and comparing with `(2^L)^(A/g) = 1 mod G` shows
that `G` divides 2, hence `G=1`. If `L/g` is even, `A/g`
is odd and `2^g+1` divides both inputs. Conversely choose Bézout
coefficients `u,v` with `uA+vL=g`. The coefficient `u` is odd,
so `2^g = (2^A)^u (2^L)^v = −1 mod G`. Thus `G=2^g+1`.

For a compatible collection of root conditions, each half-order is
`b_i` and `a/b_i` must be odd. All half-orders have the same
two-adic valuation. Their least common multiple `h) has that
valuation too, so the common phase is `a ≡ h mod 2h` and the
persistent seed divisor is simply `2^h+1`. Every prime power
in this divisor is mandatory. In particular any prime supplied twice
by the persistent seed already forces a repeat, even if it is outside
`F_X`. For a prime in `F_X`, its exponent is at least the least even
integer at or above its mandatory seed valuation.

## Collision-to-even-repeat lemma

Let `x` be a simple odd prime column of a unitary perfect number, and suppose
the row at `p` already supplies its unique copy with valuation one.  Let `q`
be a distinct odd prime divisor of `G(A,L)`.  If

\[
 q\equiv-1\pmod x,                                    \tag{3}
\]

then the exponent `e_q` of `q` in the unitary perfect number is positive and
even.

Positivity follows because `q` divides the binary seed, hence divides the
number by the exact unitary-perfect balance.  If `e_q` were odd, (3) would
give `x | q^{e_q}+1`.  The row at `q` would then supply a second occurrence
to the simple column `x`, contradicting its total incoming valuation one.
Therefore `e_q>=2` is even and `q` is a repeated odd base.

For a set `X` of already supplied simple columns, put

\[
 F_X=\{q:q\mid G(A,L),\ q\text{ prime},\
       q\equiv-1\pmod x\text{ for some }x\in X,
       q\ne p_x\}.                                    \tag{4}
\]

Every element of `F_X` is a distinct even-exponent repeated base.  Hence any
configuration which already forces repeated bases `R_0` satisfies the exact
lower bound

\[
 |R|\ge |R_0\cup F_X|.                                \tag{5}
\]

This applies to arbitrary arm lengths and branching shapes.  The arms enter
only through their root phase constraints and the list of simple columns
whose supplier is already fixed.

## Control: the two arms over 3

The roots 19 and 43 impose

\[
 a\equiv9\pmod {18},\qquad a\equiv7\pmod {14},
\]

so `(A,L)=(63,126)`.  The exact persistent seed integer is

\[
 G(63,126)=2^{63}+1
 =3^3\cdot19\cdot43\cdot5419\cdot77158673929.         \tag{6}

On the arms `19 -> 5 -> 3` and `43 -> 11 -> 3`, the simple column 5 already
has supplier 19.  Both 5419 and 77158673929 are `-1 (mod 5)`, so (4) forces
both to positive even exponent.  Together with repeated 3, (5) gives
`|R|>=3`.

The replay derives the CRT class, factors (6), applies (4), checks persistence
through 51 representatives, and independently verifies formula (2) for 400
small `(A,L)` classes using six representatives apiece.

## Scope and next use

The lemma is a necessary condition, not a completion theorem.  A forced
factor which is not `-1` modulo an already supplied simple column need not be
repeated by this argument.  A factor which is `-1` modulo several columns is
counted once.  The conclusion also depends on the supplier at `x` already
being fixed with its full simple valuation.

For any proposed pair of arms, the exact workflow is now:

1. combine all root minus-one phases by CRT;
2. compute `G(A,L)`;
3. test its prime factors against every fixed simple column on both arms; and
4. compare the forced-even set with the allowed repeated-boundary budget.

This either rejects the arm pair at a given repeat budget or exports a
concrete list of even-exponent repeated bases for the next successor-closure
step.  It uses the complementary seed uniformly over every admissible binary
phase, which is the global information missing from the local two-arm
counterexample.
