# A small-prime order-spectrum sieve for the `D = 243` core

## Assumptions

Assume the residual `D = 243` branch, so the binary seed satisfies

\[
 W_3(2^a+1)=5,
\]

and, for every odd prime `l != 3,31,61`,

\[
 W_l(2^a+1)\le 1,
\]

while `W_31(2^a+1)=W_61(2^a+1)=0`.  The Pratt weights are completely
additive and nonnegative.

Suppose additionally that `v_2(a)=1`, and write `a=2m` with `m` odd.

## Divisor lemma

If an odd prime `q` divides `m`, put `d=2q`.  Then `d|a` and `a/d` is
odd, so

\[
 2^d+1\mid 2^a+1.
\]

Complete additivity and nonnegativity give

\[
 W_l(2^d+1)\le W_l(2^a+1)
\]

for every prime `l`.  Thus it suffices to find one forbidden weight in
`2^(2q)+1`.

The standalone replay proves the following exact statements. Run it with `python3 erdos1052-v2-one-order-spectrum-replay.py` (PARI/GP required).

* `q=5,7,11` give `W_5(2^(2q)+1)=2,3,4`, respectively.  Each violates
  `W_5(2^a+1)<=1`.
* For every prime

  ```text
  q = 13,17,19,23,29,31,37,41,43,47,53,59,
      61,67,71,73,79,83,89,97,
  ```

  the value of `W_3(2^(2q)+1)` is, in the same order,

  ```text
  10,10,10,11,13,10,22,23,22,20,25,29,
  28,29,33,36,47,43,39,46.
  ```

  Every value is greater than five.

Therefore, when `v_2(a)=1`, the odd part of `a` has no prime divisor
between 5 and 97 inclusive.  Separately,

\[
 W_3(2^{54}+1)=8,
\]

so `3^3|a` is impossible: take `d=54`, for which `a/d` is odd.  Hence
the odd part of `a` has 3-adic valuation at most two and every other
prime divisor is at least 101.  In particular, if `a>80`, then

\[
 a\ge 2\cdot101=202.
\]

The especially short new progression is `d=26`:

\[
 2^{26}+1=5\cdot53\cdot157\cdot1613,
\]

with individual 3-weights `1,3,1,5`, hence total 10.  It excludes

\[
 a\equiv26\pmod {52}.
\]

## Seven-terminal local countermodel

The replay also checks the following all-prime tree.  Let

```text
t1 = 7
t2 = 131071 = 2^17-1
t3 = 2147483647 = 2^31-1
t4 = 127 = 2^7-1
t5 = 8191 = 2^13-1
t6 = 2305843009213693951 = 2^61-1
t7 = 524287 = 2^19-1

D = 7516135423
C = 32281555819059855361
B = 8597814827329732751334047743
E = 2417556491324078995538047
A = 41571406094026821606692125656929507264980977341955841
P = 43590695573638080439415588968589201150870163335364004020733
```

Their exact successor relations are

```text
D+1 = 2^13 * t1 * t2
C+1 = 2    * D  * t3
B+1 = 2^21 * C  * t4
E+1 = 2^7  * t5 * t6
A+1 = 2    * B  * E
P+1 = 2    * A  * t7.
```

All thirteen displayed numbers are proven prime by PARI `isprime`.
Every terminal successor is a power of two, every nonterminal successor
has exactly the displayed children, and each non-root node is used once.
No node is 3, 31, or 61.  Consequently the tree has seven terminals and

\[
 W_3(P)=W_{31}(P)=W_{61}(P)=0.
\]

Its total dyadic Pratt cost is

\[
 (3+17+31+7+13+61+19)+(13+1+21+7+1+1)=195,
\]

and indeed `W_2(P)=195`.  This zero-3-weight component fits within the five-unit allowance, but it is not itself a complete D=243 seed. Zero 31/61 weight, unique supply, local primality, and the five-unit allowance alone do not force a terminal cap of five or six. This example does not prove that the terminal count is unbounded.

The root is even locally compatible with being a binary seed factor:
`P mod 8 = 5`, and the replay proves that 2 is a primitive root modulo
`P`.  With `a0=(P-1)/2`, therefore `2^a0=-1 mod P`, so
`P | 2^a0+1` and `v_2(a0)=1`.

But this local model is globally excluded.  Its half-order has
`13|a0` and `v_2(a0)=1`, hence `a0=26 mod 52`; therefore `2^26+1|2^a0+1`, and the
preceding `W_3=10` certificate contradicts the required global weight
five.  This makes the example useful in both directions:

1. the charge budget plus a local seed-order condition cannot alone force a terminal cap of six; but
2. combining a dust root's exact order with the infinite Pratt sieve can
   eliminate locally admissible large trees.

The natural next experiment is therefore an order-spectrum sieve: for
each locally admissible uncharged root, factor the half-order of 2 and
test its small divisors against certified Pratt-weight progressions.
