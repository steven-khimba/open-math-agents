# Primitive-order pruning at a saturated search state

Three late `a=55`, simple-5 search states were excluded by proving that a
forced next row creates a new coprime successor block.  The full gcd
calculation is stronger than needed.  Bang--Zsigmondy supplies one prime of
known exact order in that block, and exact order alone already proves that it
cannot be absorbed by any available physical base.

This gives a general finite-search pruning rule.  It is an arithmetic theorem
about a saturated residual state, not an exclusion of the complete `a=55`
branch.

## The saturation rule

Let the reduced residual abundance at some physical prefix be

\[
 \rho={A\over D},\qquad (A,D)=1,
\]

and let `S` be the set of odd prime divisors of `D`.  Let `U` be the set of
odd bases already used by the prefix, and suppose the odd support of `A` is
contained in `U`.  This last condition is automatic in the fixed-exponent
search: before reduction, the residual numerator is a power of two times the
product of the accepted row values.

Assume the remaining dyadic budget is

\[
 B=|S|.                                               \tag{1}
\]

Every prime in `S` must be the base of a future physical row: only a row with
that base can supply negative valuation at the prime.  Every odd row costs at
least one dyadic unit.  Consequently any completion has exactly `B` future
bases, those bases are exactly `S`, and every future row has cost one.

Suppose an eligible next row is `q^e`, where `q` belongs to `S`, `q` is odd,
and `e>=2`.  Bang--Zsigmondy applied to

\[
 q^{2e}-1
\]

gives an odd prime `r` with

\[
 \operatorname{ord}_r(q)=2e.                         \tag{2}
\]

There is no exception: `2e>=4`, while the index-six exception has base two.
Equation (2) implies `r | q^e+1`.  After accepting the row, `r` enters the
denominator of the new residual unless it cancels against `A`.  Cancellation
can occur only when `r` belongs to `U`; without cancellation, saturation
requires `r` to be one of the remaining bases `S\setminus\{q\}`.

Hence the row is impossible whenever

\[
 \boxed{
  \text{no }r\in U\cup(S\setminus\{q\})
  \text{ satisfies }\operatorname{ord}_r(q)=2e.
 }                                                     \tag{3}
\]

It is enough to test the weaker necessary conditions

\[
 2e\mid r-1,\qquad q^{2e}=1\pmod r.                  \tag{4}
\]

Thus (3) can be certified without factoring `q^e+1`.  More generally, if
every row in the complete next-row interval fails (3), the saturated state is
excluded even when the interval is not a singleton.

## The three cached states

The independently audited second, third and fourth cached-timeout
certificates each have support count and budget eighteen.  Their complete
next-row enumeration is a singleton:

| state | forced row | exact order required |
| --- | ---: | ---: |
| second | `331^48` | `96` |
| third | `11^116` | `232` |
| fourth | `11^116` | `232` |

For the third and fourth states, no prefix or remaining support base is even
`1 mod 232`.  In the second state the only available base which is
`1 mod 96` is the already used prefix base `183361`, but

\[
 331^{96}\ne1\pmod {183361}.
\]

Therefore none of the three forced successors can place its mandatory
primitive prime in an available base.  Rule (3) excludes all three states.
It uses no factorisation, compositeness test, or gcd split of the enormous
successor `(q^e+1)/2`.

[`erdos1052-a55-primitive-order-saturation-prune-replay.py`](erdos1052-a55-primitive-order-saturation-prune-replay.py)
hash-pins and runs the three existing exact-state certificates, verifies
support saturation and their singleton next-row enumeration, and checks (4)
against every prefix and remaining support base.

## Scope

This rule subsumes the arithmetic contradiction in three already excluded
exact states and is suitable as a generic cheap prune before successor
factorisation.  It does not show that every pending state becomes saturated,
does not complete a pending subtree, and does not exclude the whole simple-5
phase or `a=55`.
