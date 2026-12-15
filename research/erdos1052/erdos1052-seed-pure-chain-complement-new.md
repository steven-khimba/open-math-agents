# A seed-rooted unit chain leaves logarithmic complementary budget

Let \(N\) be a unitary perfect number, let \(a=v_2(N)\), and let
\(z\mid 2^a+1\) be a simple binary seed root. Suppose that a free unary
chain starts at \(z\), has lower endpoint \(p\), and every edge has dyadic
cost one. In root-to-endpoint order its row equations are

\[
 p_i+1=2p_{i+1},
 \qquad p_0=z,\quad p_C=p,
 \tag{1}
\]

where all \(p_i\) are odd primes and \(C\ge1\) is both the chain length
and its total dyadic cost. The endpoint \(p\) itself need not be free:
it may be the first charged, branching, or terminal row below the chain.

Put

\[
 d=\frac{\operatorname{ord}_z(2)}2.
\]

Since \(2^a\equiv-1\pmod z\), one has \(d\mid a\), \(a/d\) odd, and
\(z\mid2^d+1\). Then

\[
 \boxed{
  d-C\ge \left\lceil\log_2(C+1)\right\rceil .
 }
 \tag{2}
\]

Thus a long seed-rooted unit chain cannot consume its seed half-order up
to a bounded additive error.

## Proof

Reading (1) upwards from \(p\) gives the exact formula

\[
 p_{C-j}=1+2^j(p-1),
 \qquad 0\le j\le C,
\]

and in particular

\[
 z=1+2^C(p-1).
 \tag{3}
\]

Let \(r=\operatorname{ord}_p(2)\). If \(r\le C\), then the row at
distance \(r\) above \(p\) satisfies

\[
 p_{C-r}=1+2^r(p-1)\equiv0\pmod p.
\]

It is strictly larger than \(p\), so it is composite, contrary to the
chain hypothesis. Therefore

\[
 C<r\le p-1.
 \tag{4}
\]

On the other hand, (3), \(z\mid2^d+1\), and primality of \(z\) give

\[
 1+2^C(p-1)=z\le2^d+1,
\]

so

\[
 p-1\le2^{d-C}.
 \tag{5}
\]

Combining (4)--(5) gives \(C+1\le2^{d-C}\), which is (2).

The use of the endpoint prime itself as the modulus is important. One
can also test the chain modulo a prime \(\ell\) for which 2 is a primitive
root: once the chain is at least \(\ell-1\) rows long and all its rows
exceed \(\ell\), primality forces \(p\equiv1\pmod\ell\). Making the
product of such auxiliary primes grow with \(C\) needs further input:
their infinitude is the open base-2 case of Artin's primitive-root
conjecture. This is unnecessary for (2). Passing to
powers of one auxiliary prime gives no further valuation after
\(p\equiv1\pmod\ell\).

## Consequence for the unitary budget

Let \(C_{\rm bin}\) be the total dyadic cost of the actual binary simple
forest, let \(D\) be its odd transfer, and put

\[
 b=\lceil\log_2D\rceil,
\]

with \(b=0\) when \(D=1\). The exact binary balance is

\[
 a+1=C_{\rm bin}+b.
 \tag{6}
\]

The rows of (1) above \(p\) contribute exactly \(C\) to \(C_{\rm bin}\).
Since \(d\le a\), equations (2) and (6) imply

\[
 \boxed{
 (C_{\rm bin}-C)+b
 \ge 1+\left\lceil\log_2(C+1)\right\rceil .
 }
 \tag{7}
\]

Here \(C_{\rm bin}-C\) includes the endpoint row and every other binary
row. Hence a seed-rooted unit chain of unbounded length forces the
combined off-chain dyadic cost and transfer bit length to tend to
infinity. In particular it cannot be the sole carrier of all but a
bounded amount of the binary budget.

Writing \(C_{\rm other}=C_{\rm bin}-C\), the same statement has the
explicit form

\[
 \boxed{
 C\le 2^{C_{\rm other}+b-1}-1.
 }
 \tag{8}
\]

Thus bounded complementary cost plus transfer bit length gives a uniform
bound on this chain. Formula (8) does not bound the full exponent \(a\):
other branches may still have unbounded total cost.

## Limitation at the four-way frontier

This does not exclude the long pure unary run in alternative 4 of the
[linear-scale frontier](erdos1052-seed-linear-scale-frontier-new.md).
That run is obtained only after deleting the sparse nonordinary rows. It
may start below a charged or branching row, rather than at a seed root.
An uncontrolled prefix then separates the run from the exact order of
the seed root, so the divisibility \(z\mid2^d+1\) used in (5) is
unavailable for the run's top prime.

The argument also depends on every edge in the displayed chain having
cost one. For arbitrary positive costs the affine formula has a sparse
marker defect instead of (3), and (4) no longer follows from a single
power orbit. Thus (7) is a genuine obstruction to seed-rooted unit
chains with small complement, not a closure of the unrestricted internal
free-chain alternative.
