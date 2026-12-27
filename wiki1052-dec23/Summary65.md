# Removing the exceptional placement

This is a draft necessary condition for sequences with A/a→∞
and E/A→2 in [Entropy](Entropy.md). It says nothing directly
about sequences of higher entropy or bounded A/a.

With the normalisation and two physical paths of [Top64](Top64.md),
let x measure the long leg's additional incoming mass, u the
short leg's terminal payment, and d the log of the common
multiplier product l C, all in units H=A/2. Then

    0 < max(x,2u−1),       d ≤ max(x,2u−1).

In words, some positive additional incoming mass is needed on
at least one leg. The common side output cannot exceed the
larger of the long leg's additional input and twice the short
leg's additional input.

## Proof dependencies

1. [Physical65](Physical65.md) supplies the finite whole-payment
   trace lemma for [Layers64](Layers64.md) and [Matching63](Matching63.md).
   The final section checks exhaustion before tracing.
2. If the upper bound fails, [Top64](Top64.md) forces (7) and
   the exact offset identity (8). [Norm65](Norm65.md) converts
   this into a quadratic norm and a rational function relating
   the two positive leg sums.
3. [Dyadic65](Dyadic65.md) compares their large jumps. The final
   quadratic congruence uses opposite signs. It excludes every
   w=u−1/2>0 including the dyadic endpoints.
4. [Zero65](Zero65.md) rules out w=0 in that exceptional case.
   The two common-segment expansions have positive tails. The
   only possible exact coincidence of truncated values is
   eliminated by their small common denominator factor.
5. The remaining boundary x=0, u=1/2 would now require d=0.
   [Boundary65](Boundary65.md) excludes either leg having
   negligible side output, and [Both65](Both65.md) treats the
   case where both have positive side output by a polynomial
   comparison at two different prime powers.

[Symbolic and finite checks](check_exception65.py) and
[output](exception65.log) cover selected algebraic identities.
The limiting arguments and the full chain have not been formally
verified. In particular, the inequalities still admit ordinary
placements with positive leg inputs. These estimates do not
establish a strict global entropy gap or solve Erdős 1052.
