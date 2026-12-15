# A fixed finite odd-prime sieve does not bound a pure `q=3` path

This note gives an elementary limitation on residue sieves for pure unary
paths in the binary simple forest.  For every fixed finite collection of odd
test primes, there are arbitrarily long **residue-admissible** cost words that

* begin above an endpoint whose successor contains exactly one copy of 3;
* avoid divisibility by every test prime at every row;
* have costs bounded by a constant depending only on the finite sieve; and
* end in the seed-eligible quadratic class `5 mod 8`.

The construction does not assert simultaneous primality of the rows, does not
put the top row in the actual seed `2^a+1` for the binary exponent of a unitary
perfect number, and does not satisfy the global transfer or abundance
identities.  It therefore proves no existence result for unitary perfect
numbers.  Its conclusion is only that finite zero-divisibility tests, even
when combined with the quadratic-character condition at the top, cannot by
themselves bound the length of this local path.

## The construction

Let `M>1` be any odd integer containing all odd prime powers used by a fixed
finite sieve, and replace it by

\[
 M_0=\operatorname{lcm}(M,9).
\]

Choose an odd integer `x_0>M_0` such that

\[
 2x_0\equiv1\pmod {M_0}.                            \tag{1}
\]

Such integers exist because adding the odd modulus `M_0` changes parity.
In particular, (1) modulo 9 gives

\[
 x_0\equiv5\pmod9,
 \qquad v_3(x_0+1)=1.                              \tag{2}
\]

If one wants the endpoint itself to be prime, let `r` be the unique odd
class modulo `2M_0` satisfying (1).  It is coprime to `2M_0`, so Dirichlet's
theorem supplies infinitely many primes `x_0` in that class.  This optional
use of Dirichlet controls only `x_0`; it says nothing about primality of the
later affine values.

Put `L=phi(M_0)`.  Since `M_0>=9`, the integer `L` is even and at least six.
Start the pure unary recurrence with the cost-two edge

\[
 x_1=2^2x_0-1.                                     \tag{3}
\]

Equations (1) and (3) give

\[
 x_1\equiv1\pmod {M_0}.                            \tag{4}
\]

Now choose an arbitrary word of any length `h>=0` in the two costs

\[
 u=1+L,
 \qquad v=1+2L,                                    \tag{5}
\]

and apply the recurrence

\[
 x_i=2^{c_i}x_{i-1}-1                              \tag{6}
\]

at those costs.  Euler's theorem gives

\[
 2^u\equiv2^v\equiv2\pmod {M_0}.
\]

Thus the residue 1 in (4) is fixed by every step in (5):

\[
 x_i\equiv1\pmod {M_0}                             \tag{7}
\]

throughout the arbitrary word.  Finally append one cost-one edge and call
the resulting top value `p`.

The initial value `x_0` is a unit modulo `M_0`, and every later value is 1
modulo `M_0`.  Since the recurrence is strictly increasing above `x_0>M_0`,
no row is equal to, or divisible by, any test prime dividing `M_0`.  The cost
alphabet

\[
 \{2,1+L,1+2L,1\}
\]

is bounded independently of `h`.  The two middle costs are distinct odd
integers, so the construction also permits arbitrary nonperiodic interior
words; there are `2^h` residue-admissible words of interior length `h`.

## The top quadratic class

Every cost in (5) is at least three.  A step of cost at least three sends an
odd input to `7 mod 8`, and the final cost-one edge sends `7 mod 8` to
`5 mod 8`.  When `h=0`, (3) instead gives `x_1=3 mod 8`, and the same final
edge again gives

\[
 p\equiv5\pmod8.                                   \tag{8}
\]

If `p` happens to be prime, Euler's criterion and (8) imply

\[
 2^{(p-1)/2}\equiv-1\pmod p.                       \tag{9}
\]

Consequently `p` divides the binary seed `2^a+1` for
`a=(p-1)/2`.  Equivalently, the multiplicative order of 2 modulo `p` has
2-adic valuation exactly two.  This is only seed eligibility for an exponent
chosen from `p`; it does not identify that exponent with the global binary
exponent attached to the path in a unitary perfect number.

The first cost in (3) is even and all subsequent costs are odd.  Hence the
word also has the exact parity pattern imposed by the endpoint receiver 3:
an even first edge moves the state from `-1` to 1 modulo 3, after which odd
costs fix the state 1.

## A prime three-row illustration

Take `M_0=315`.  The three primes

\[
 x_0=17483,
 \qquad x_1=69931,
 \qquad p=139861
\]

satisfy

\[
 x_1=4x_0-1,
 \qquad p=2x_1-1,
 \qquad (x_0,x_1,p)\equiv(158,1,1)\pmod {315}.     \tag{10}
\]

Moreover,

\[
 x_0+1=2^2\cdot3\cdot31\cdot47,
 \qquad \operatorname{ord}_{p}(2)=15540.
\]

For `a=7770`, exact modular arithmetic gives

\[
 2^a\equiv-1\pmod p,
 \qquad
 2^a\equiv5388284885\not\equiv-1\pmod {p^2}.      \tag{11}
\]

Thus this finite fragment even has prime rows and a top seed factor of
valuation one.  It uses no interior word from (5), and it provides no evidence
that prime fragments of unbounded length exist.

## Exact scope

The construction generalises the endpoint residue automaton in
[`erdos1052-ordinary-path-endpoint-rigidity-new.md`](erdos1052-ordinary-path-endpoint-rigidity-new.md),
which already shows that one receiver modulus cannot bound path length, and
the modulo-15 cost-word example in
[`erdos1052-near-saturated-binary-forest-new.md`](erdos1052-near-saturated-binary-forest-new.md).
The added points here are simultaneous avoidance of any prescribed finite
odd-prime sieve, the exact `q=3` endpoint parity pattern, and the conditional
quadratic seed eligibility of the top.

It does not defeat an arbitrary modular argument.  In particular it does not
enforce the seed-marker congruence for a preassigned global exponent, the
factorisation of every successor, simultaneous primality, the complete odd
transfer, or the unitary abundance equation.  Any successful use of the
bounded-mean subrun must therefore add one of those genuinely global inputs,
rather than rely only on finitely many forbidden odd divisors and the top
quadratic character.
