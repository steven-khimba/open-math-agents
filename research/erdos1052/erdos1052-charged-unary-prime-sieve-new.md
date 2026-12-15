# Fixed-multiplier charged unary chains

This note gives two elementary restrictions on a unary chain of actual
prime rows.  The first uses the order of a simple seed root.  The second
is a local prime sieve and does not require a seed embedding.  Together
they show that an unbounded fixed-multiplier chain cannot be the path
escape left by the fixed-receiver antichain bound.

The multipliers below are the complete coefficients in the unary
successor equations.  Thus an edge directed from a parent to its simple
child has the form

\[
 p_{i+1}=Kp_i-1
\]

when the chain is read upwards from child \(p_i\) to parent
\(p_{i+1}\).  In a physical binary forest \(K\) is even; its odd part
contains all repeated output and any other folded odd multiplier at
that row.

## The seed-order restriction

Let \(K\ge2\) be fixed and even, let \(n\ge1\), and suppose

\[
 p_{i+1}=Kp_i-1\qquad(0\le i<n)                       \tag{1}
\]

are prime rows.  Suppose the top row \(r=p_n\) is a simple binary seed
root, so \(r\mid2^a+1\).  Put

\[
 d=\frac{\operatorname{ord}_r(2)}2.
\]

Then \(d\mid a\), \(a/d\) is odd, and \(2d\mid r-1\).  The affine
recurrence has the exact invariant

\[
 (K-1)p_{i+1}-1=K\big((K-1)p_i-1\big).
\]

After \(n\) steps this gives

\[
 (K-1)r-1=K^n\big((K-1)p_0-1\big).                   \tag{2}
\]

Reducing (2) modulo \(2d\), using \(r\equiv1\pmod {2d}\), proves

\[
 \boxed{\qquad \gcd(K^n,2d)\mid K-2.\qquad}           \tag{3}
\]

In particular, every odd prime dividing \(K\) is coprime to \(d\): an
odd common divisor of \(K\) and \(d\) would divide both \(K\) and
\(K-2\), hence would divide two.

For the fixed-receiver multiplier \(K=2q\), where \(q\) is an odd
prime, (3) gives

\[
 q\nmid d,
 \qquad
 \min\{n,v_2(a)+1\}\le1+v_2(q-1).                    \tag{4}
\]

Here \(v_2(d)=v_2(a)\) because \(a/d\) is odd.  Consequently, if

\[
 v_2(a)>v_2(q-1),
\]

then an exact seed-rooted \(2q\)-chain has at most
\(1+v_2(q-1)\) edges.  For \(q\equiv3\pmod4\), every binary phase
\(v_2(a)\ge2\) permits at most two such edges.

More generally, write \(K=2^cu\), with \(u\) odd.  When \(K>2\),

\[
 \min\{cn,v_2(a)+1\}\le v_2(K-2).                    \tag{5}
\]

If \(c\ge2\), then \(v_2(K-2)=1\), so even \(a\) permits no such
edge ending at a seed root.  This is also the immediate congruence
conflict between \(r\equiv-1\pmod4\) from (1) and
\(r\equiv1\pmod4\) from the seed order.

The pure multiplier \(K=2\) is deliberately untouched.  In that case
\(K-2=0\), so (3) is vacuous, and \(K-1=1\) supplies no prime for the
local sieve below.  Pure unary chains require the separate Mersenne and
period arguments already used elsewhere.

One part of the order restriction survives variable multipliers.  If

\[
 p_{i+1}=K_i p_i-1\qquad(0\le i<n),
\]

put

\[
 P=\prod_{i=0}^{n-1}K_i,
 \qquad
 T=1+K_{n-1}+K_{n-1}K_{n-2}+\cdots+K_{n-1}\cdots K_1.
\]

Then \(r=Pp_0-T\), and reduction modulo \(2d\) gives

\[
 \gcd(P,2d)\mid T+1.                                  \tag{6}
\]

If one fixed odd prime \(q\) divides every \(K_i\), then
\(T+1\equiv2\pmod q\), so \(q\nmid d\).  Unlike the fixed-multiplier
identity (3), equation (6) does not give a uniform length bound: the
2-adic valuation of \(T+1\) can grow through cancellations among the
varying multipliers.

## A prime-run sieve for fixed or congruent multipliers

Let \(\ell\) be an odd prime.  More generally than (1), suppose

\[
 p_{i+1}=K_i p_i-1,
 \qquad K_i>1,
 \qquad K_i\equiv1\pmod\ell.                          \tag{7}
\]

Then

\[
 p_i\equiv p_0-i\pmod\ell.                            \tag{8}
\]

Every block of \(\ell\) consecutive terms therefore contains a term
divisible by \(\ell\).  Since every term is prime, such a term would
have to equal \(\ell\).  It cannot have a predecessor in the chain:
from \(\ell=K_i p_{i-1}-1\) one gets

\[
 p_{i-1}=\frac{\ell+1}{K_i}\le1,
\]

because a positive integer \(K_i>1\) congruent to one modulo \(\ell\)
is at least \(\ell+1\).  Hence \(\ell\), if present, is the bottom
term.  The next term divisible by \(\ell\) occurs \(\ell\) edges
later and is larger than \(\ell\), hence composite.  We have proved:

\[
 \boxed{
 \begin{aligned}
 &\text{a prime chain satisfying (7) has at most \(\ell\) terms,}\\
 &\text{equivalently at most \(\ell-1\) edges;}\\
 &\text{if the term \(\ell\) is absent, it has at most
   \(\ell-1\) terms.}
 \end{aligned}}
                                                               \tag{9}
\]

For one fixed even \(K>2\), take \(\ell\) to be the least prime
divisor of the odd integer \(K-1\).  Then (9) gives a uniform bound on
the prime-run length, independent of the binary exponent and without
using seed compatibility.  The variable-multiplier form (7) shows
that exact equality of the multipliers is unnecessary: a common class
one modulo one odd prime suffices.

For \(K=2q\), this closes every unbounded exact fixed-\(2q\) path.
The seed-order restriction (4) is still useful because it often gives
a much shorter phase-dependent bound and filters which of the finite
prime chains can actually be seed-rooted.

## A seed-compatible four-prime fragment

The local and order restrictions are close to sharp at \(K=6\).  The
four primes

\[
 239,\quad1433,\quad8597,\quad51581
\]

satisfy

\[
 \begin{aligned}
 1433+1&=2\cdot3\cdot239,\\
 8597+1&=2\cdot3\cdot1433,\\
 51581+1&=2\cdot3\cdot8597,                           \tag{10}\\
 239+1&=2^4\cdot3\cdot5.
 \end{aligned}
\]

Thus \(51581\to8597\to1433\to239\) is a unary simple chain with
three exact multiplier-six edges, and all four rows supply one copy of
the fixed receiver 3.  The bottom row also supplies 5.

The following exact order data give a seed-compatible local embedding:

\[
 \begin{array}{c|rrrr}
 p&239&1433&8597&51581\\ \hline
 \operatorname{ord}_p(2)&119&179&8596&51580.
 \end{array}                                           \tag{11}
\]

At

\[
 a=25790=2\cdot5\cdot2579
\]

the top order is \(2a\), so \(51581\mid2^a+1\).  Its seed valuation
is exactly one: direct modular exponentiation gives

\[
 2^a\equiv51580\pmod {51581},
 \qquad
 2^a\equiv1578533342\not\equiv-1\pmod {51581^2}.      \tag{12}
\]

None of the lower three primes divides the seed.  The first two orders
in (11) are odd.  For 8597, its half-order is 4298, which does not
divide 25790.  Equivalently, the residues of \(2^a\) modulo
\(239,1433,8597\) are respectively

\[
 88,\quad621,\quad4,
\]

and none is minus one.  Primality of the four displayed integers and
the orders in (11) are certified by deterministic trial division and
modular order reduction using the factorizations of \(p-1\).

This is a physical prime/order/simple-supply component fragment if 3
and 5 are treated as repeated receivers.  It is not asserted to extend
to a unitary perfect number: the other factors of \(2^a+1\), all
residual successors, and the global valuation balance remain to be
completed.  It does show that a seed-compatible multiplier-six chain
of four prime terms exists and that duplicate lower seed supply is not
automatic.

For \(K=6\), the least prime divisor of \(K-1\) is \(\ell=5\), so (9)
allows at most five prime terms.  The fragment has four.  The earlier
local chain \(5\to29\to173\) is not seed-compatible at its natural top
exponent: 173 is a simple seed factor at \(a=86\), but 5 is also in the
seed and would receive a second supply from 29.

## Scope

The results bound prime chains whose fixed even multiplier is greater than 2,
and also those whose varying multipliers share a class
\(1\pmod\ell\).  They do not bound a path whose multipliers move among
uncontrolled residue classes.  In the fixed-receiver problem, a long
unary path therefore needs changing multipliers that avoid a common
class `1 mod ell`; alternating among a finite set is not excluded by
this argument. Such changes can arise through dyadic costs, \(q\)-adic
heights, or other repeated-prime cofactors. The common-\(q\)
variable-multiplier order argument still forces the top seed half-order
to be coprime to \(q\), but arbitrary 2-adic cancellations prevent the
fixed-\(2q\) length bound from carrying over directly.
