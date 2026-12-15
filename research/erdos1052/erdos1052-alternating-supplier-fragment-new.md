# A seed-compatible alternating supplier fragment

This note records a finite actual-prime obstruction to extending the
fixed-multiplier unary sieve directly to a finite set of multipliers.
It is a local component fragment, not a unitary perfect number, and it
makes no claim that chains of this type have unbounded length.

## The seven prime rows

Read the following list from child to parent:

\[
 \begin{aligned}
 p_0&=229459,\\
 p_1&=458917,\\
 p_2&=6424837,\\
 p_3&=12849673,\\
 p_4&=179895421,\\
 p_5&=359790841,\\
 p_6&=5037071773.
 \end{aligned}                                         \tag{1}
\]

All seven integers are prime.  Their unary successor equations are

\[
 p_{i+1}+1=K_i p_i,
 \qquad
 (K_0,\ldots,K_5)=(2,14,2,14,2,14).                  \tag{2}
\]

Thus the rows at \(p_2,p_4,p_6\) each supply one copy of 7 through
their multiplier 14.  The bottom row supplies another copy, since

\[
 p_0+1=229460=2^2\cdot5\cdot7\cdot11\cdot149.         \tag{3}
\]

The intervening multiplier-two rows supply only their simple child.
The fragment therefore contains four physical supplier sites for the
fixed receiver 7, separated by pure unary edges.

## Exact seed compatibility

Put

\[
 a=839511962=2\cdot43\cdot659\cdot14813.              \tag{4}
\]

The exact base-two orders at the seven rows are

\[
 \begin{array}{c|rrrrrrr}
 p&p_0&p_1&p_2&p_3&p_4&p_5&p_6\\ \hline
 \operatorname{ord}_p(2)&
 229458&458916&2141612&6424836&179895420&35979084&1679023924.
 \end{array}                                           \tag{5}
\]

The top order is \(1679023924=2a\), so

\[
 2^a\equiv-1\pmod {p_6}.
\]

The top occurs to seed valuation exactly one.  Direct modular
exponentiation gives

\[
 2^a\equiv7685814972528910718\not\equiv-1
       \pmod {p_6^2}.                                  \tag{6}
\]

None of the six lower rows divides the seed.  Their residues
\(2^a\bmod p_i\), in increasing chain order, are

\[
 224612,quad40182,quad4733176,quad2402808,quad
 115097174,quad168312596,                              \tag{7}
\]

and none is \(p_i-1\).  Hence the seed supplies the top simple column
once and supplies none of the lower chain columns.  Within the seven
rows there is no duplicate simple supply.

The companion replay
[`erdos1052-alternating-supplier-fragment.py`](erdos1052-alternating-supplier-fragment.py)
checks primality by trial division, reconstructs the orders by modular
order reduction, verifies every successor equation, and checks (6)--(7)
using integer modular arithmetic.  Run it from the research worktree:

```sh
python3 research/erdos1052/erdos1052-alternating-supplier-fragment.py
```

## The compulsory status of 5

Equation (3) does create an additional global requirement.  Since
\(a\equiv2\pmod4\),

\[
 5\mid2^a+1.
\]

In fact \(a/2\) is odd and not divisible by 5, so odd-prime LTE at
\(2^2+1=5\) gives

\[
 v_5(2^a+1)=1.                                        \tag{8}
\]

The bottom row supplies a second copy of 5.  Therefore 5 cannot be a
simple column in any embedding of this fragment: it must be a repeated
base, receiving one copy from the binary seed and one from \(p_0+1\).
This is compatible with a repeated exponent at least two, but the row
at that repeated power and its successor are not supplied here.

The intended receiver 7 must likewise be repeated, because four rows
in the fragment supply it.  It does not divide the seed:
\(\operatorname{ord}_7(2)=3\) is odd.  The other bottom factors 11 and
149 do not divide the seed at this exponent.  They may be simple
children uniquely supplied by \(p_0\), or may be repeated bases, but
either choice requires descendant or residual completion outside this
fragment.

## Why the first modular sieves do not apply

The fixed- or variable-multiplier prime-run sieve applies when every
multiplier is one modulo one common odd prime.  Here

\[
 \gcd(2-1,14-1)=1,
\]

so there is no such prime.

Compress one multiplier-two edge followed by one multiplier-fourteen
edge.  On the even-indexed rows the two-step recurrence is

\[
 F(x)=14(2x-1)-1=28x-15.                              \tag{9}
\]

For a periodic affine block \(F(x)=Ax-B\), a prime
\(\ell\mid A-1\) with \(\ell\nmid B\) turns repeated blocks into a
nonzero translation modulo \(\ell\), which eventually forces a zero
residue.  In (9), however,

\[
 A-1=27,
 \qquad B=15.
\]

The only prime divisor of \(A-1\) is 3, and it also divides \(B\).
Consequently

\[
 F(x)\equiv x\pmod3,
\]

and the block produces no decrement sieve.  Indeed every row in (1)
is one modulo 3.  This is the concrete congruence-automaton obstruction:
the pure edges reset the residue behaviour that bounded one fixed
charged multiplier.

## Scope

The fragment proves that alternating multipliers \(2,14\) can support
seven consecutive prime rows, four fixed-7 supplier sites, and a simple
top seed root without supplying a lower chain prime from the seed.  It
also shows why a common-residue sieve and the first periodic-block
translation test do not handle this pattern.

It does **not** prove that arbitrarily long alternating chains exist.
It does not specify the remaining prime factors of \(2^a+1\), the
repeated rows at 5 and 7, the closure below 11 and 149, or any global
valuation and abundance balance.  Any one of those missing pieces may
exclude the fragment from a unitary perfect number.  A global argument
must use those completion constraints or a stronger automaton/order
sieve; local primality and seed compatibility alone do not suffice.
