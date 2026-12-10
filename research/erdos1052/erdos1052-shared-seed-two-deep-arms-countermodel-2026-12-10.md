# Shared seed phases do not couple two deep conserved arms

This note gives the exact multiplicative-order intersection for several
binary seed roots and an unconditional two-arm countermodel to a tempting
local inference.  Two disjoint pure prime arms, with ten and nine simple rows,
can have roots in the same binary seed to valuation one while every displayed
simple column is exactly conserved, including the absence of extra binary
payments to their internal rows.  The countermodel is not a unitary
perfect number: the complementary factor of the seed and the global
abundance completion remain open.

## The simultaneous seed criterion

Let `r_1,...,r_m` be distinct odd primes for which `ord_{r_i}(2)` is even,
and put

\[
 d_i=\frac{\operatorname{ord}_{r_i}(2)}2.
\]

There is a positive integer `a` such that every `r_i` divides `2^a+1` if
and only if all the integers `d_i` have the same 2-adic valuation.  If this
holds and `L=lcm(d_1,...,d_m)`, the complete set of common seed exponents is

\[
 a=L t,\qquad t\text{ odd}.                         \tag{1}
\]

Indeed, `r_i | 2^a+1` is equivalent to `a/d_i` being an odd integer.
Necessity follows because `v_2(a)=v_2(d_i)`.  Conversely, a common value of
`v_2(d_i)` makes every `L/d_i` odd, so `L` and all its odd multiples work.

The exact seed valuation is also explicit.  Odd-exponent LTE gives

\[
 v_{r_i}(2^a+1)
 =v_{r_i}(2^{d_i}+1)+v_{r_i}(a/d_i).                \tag{2}
\]

Since `d_i | r_i-1`, the last term is simply `v_{r_i}(a)`.  Thus the shared
phase by itself does not make a root repeated: a non-Wieferich base
valuation remains one whenever the common exponent is not divisible by that
root.

A useful sufficient form avoids computing the exact order.  If
`2^{u_i}=-1 (mod r_i)` and all `v_2(u_i)` agree, then
`lcm(u_1,...,u_m)` is a common exponent, because every quotient by `u_i` is
odd.  The example below uses this Euler-exponent form.

## Exact conservation along a closed pure arm

Write a pure arm from terminal to root as

\[
 x_0,x_1,\ldots,x_d,
\]

where all entries are distinct odd primes and

\[
 x_0+1=2^{c_0},\qquad
 x_i+1=2^{c_i}x_{i-1}\quad(1\le i\le d).            \tag{3}
\]

It has no odd output at its terminal.  Every non-root simple column is paid
once by the next row, and exact cancellation gives

\[
 \prod_{i=0}^d\left(1+\frac1{x_i}\right)
 =\frac{2^C}{x_d},\qquad C=\sum_{i=0}^d c_i.        \tag{4}
\]

If roots of several disjoint arms occur simply in the same binary seed,
their root columns are paid once by the binary row and every displayed
simple column is balanced.  Equations (1)--(4) show why multiplicative order
and local column conservation can coexist without coupling the arm depths.

## Arbitrary selected depth has no congruence obstruction

There is an unconditional Dirichlet construction of two seed-compatible
selected arms of any prescribed lengths.  It deliberately does not assert
pure successors or simple seed valuation, so it is weaker than the finite
exact example below, but it shows that the simultaneous order phase adds no
depth bound.

Start the arms at terminals 3 and 31.  Construct upwards, always choosing a
new supplier larger than every prime already displayed.  At a non-root step
with child `p`, impose

\[
 q\equiv-1\pmod p,\qquad
 q\equiv1\pmod s\quad(s\ne p\text{ already displayed}),
 \qquad q\equiv7\pmod8.                              \tag{5}
\]

At the last step on each arm replace the final congruence by `q=5 mod 8`.
The Chinese remainder theorem gives one reduced residue class modulo eight
times the product of the displayed odd primes.  Dirichlet's theorem supplies
an arbitrarily large prime in that class.  Repeating constructs both arms;
when constructing the second, include every prime of the first in the
avoidance congruences.

Every selected non-root column has exactly one displayed supplier and there
are no cross-arm payments.  The internal primes `7 mod 8` cannot divide any
binary Fermat seed, because the order of 2 modulo such a prime is odd.  The
two roots are `5 mod 8`, so their Euler exponents have 2-adic valuation one;
the least common multiple of those exponents puts both roots in one binary
seed.  Thus arbitrary selected depth is compatible with simultaneous seed
divisibility and absence of binary collisions at every internal row.

This construction leaves two real gaps.  A selected successor may have
undisplayed odd cofactors, and the roots have not been proved to occur to
seed valuation one.  The next example closes both gaps at substantial finite
depth.

## Two exact deep arms

The first arm, from terminal to root, is

```text
3
383
1531
3061
6121
12241
1604452351
210298778550271
31034621975444551519655631402303487
62069243950889103039311262804606973
```

with internal edge costs

```text
7, 2, 1, 1, 1, 17, 17, 67, 1
```

and terminal cost two.  Its total cost is `C_1=116`.

The second arm is

```text
31
61
7995391
255852511
511705021
1023410041
32749121311
4395512656358801407
8791025312717602813
```

with internal costs

```text
1, 17, 5, 1, 1, 5, 27, 1
```

and terminal cost five.  Its total cost is `C_2=63`.  PARI/GP `isprime`
certifies all 19 displayed numbers prime.  The two arms have no common row,
and the replay checks every equality in (3).

Let their roots be `R,S`.  Both are `5 mod 8`.  Euler's criterion therefore
gives

\[
 2^{u}\equiv-1\pmod R,\quad u=(R-1)/2,
 \qquad
 2^{v}\equiv-1\pmod S,\quad v=(S-1)/2.             \tag{6}
\]

Both `u` and `v` have 2-adic valuation one.  Put

\[
 a=\operatorname{lcm}(u,v).
\]

The replay finds `gcd(u,v)=18`; both `a/u` and `a/v` are odd, and `a` has
52 decimal digits, namely

```text
7578504093243195190575464619488215413826836578638962
```

Direct modular exponentiation modulo `R^2` and `S^2`
proves

\[
 v_R(2^a+1)=v_S(2^a+1)=1.                           \tag{7}
\]

Thus `R` and `S` are simultaneously simple binary roots.  The replay also
checks `2^a != -1` modulo every internal displayed prime, so the binary row
does not overpay any internal column.  The internal successor equalities
supply each of those primes exactly once, while `3+1=4` and `31+1=32` give
no odd output.  The complete selected-forest identity is

\[
 A_{\rm sel}
 =\frac{2^{116}}R\frac{2^{63}}S
 =\frac{2^{179}}{RS}
 \approx1.4042784715773184.                          \tag{8}
\]

In particular `1<A_sel<2`; there is no local abundance contradiction.

## What the countermodel disproves, and what it leaves

This is an exact counterexample to each of the following local implications:

* two deep simple arms cannot have a common binary seed phase;
* a common seed phase forces one of their roots to be repeated;
* exact conservation of all simple columns on both arms forces one arm to
  have fewer than nine rows;
* the product abundance of two such arms must already leave `(1,2)`.

It is not a counterexample to the global bounded-boundary theorem and is not
a unitary perfect number.  The full seed has the complementary odd factor

\[
 H=\frac{2^a+1}{RS}>1,                               \tag{9}
\]

whose prime-power rows and descendants are not supplied here.  The remaining
odd rows would also have to multiply the selected abundance in (8) to the
exact global target `2/(1+2^{-a})`.  Those two requirements are absent from
the countermodel.

Consequently, a proof excluding two arbitrarily deep arms must use at least
one genuinely global input: closure of `H`, a restriction on how `H` can be
partitioned between simple and repeated seed roots, or an exact abundance
identity involving those complementary components.  Multiplicative-order
intersection plus conservation of the two visible arms is insufficient.

The exact replay is
[`erdos1052-shared-seed-two-deep-arms-countermodel-replay.gp`](erdos1052-shared-seed-two-deep-arms-countermodel-replay.gp).

