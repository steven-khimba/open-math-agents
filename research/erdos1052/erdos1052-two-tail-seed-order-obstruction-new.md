# Exact seed order does not exclude two prime arms

The exact two-root theorem rules out an unbounded family of equations

\[
             D_0PQ=2^a+1
\]

when \(D_0\) and the two pure-path anchors are fixed. It does not apply
when \(P,Q\) are children below a moving seed root and the complementary
factor of \(2^a+1\) is retained. The prime component below shows that
this distinction is genuine even after imposing exact seed order and
two nontrivial prime arms, with every displayed child occurring once
in its parent equation.

## A checked prime component

Put

\[
\begin{aligned}
 x_0&=7,\\
 x_1&=2^5x_0-1=223,\\
 x_2&=2^{19}x_1-1=116916223,
\end{aligned}
\qquad
\begin{aligned}
 y_0&=31,\\
 y_1&=2y_0-1=61,\\
 y_2&=2^{19}y_1-1=31981567,
\end{aligned}
\]

and

\[
             z=2x_2y_2-1=7478328038522881.
\]

All seven displayed values are prime. Their successor equations are

\[
\begin{array}{lll}
 x_0+1=2^3, &
 x_1+1=2^5x_0, &
 x_2+1=2^{19}x_1,\\[2mm]
 y_0+1=2^5, &
 y_1+1=2y_0, &
 y_2+1=2^{19}y_1,\\[2mm]
 &&z+1=2x_2y_2.
\end{array}                                           \tag{1}
\]

Thus \(z\) forks into two pure unary prime arms, each containing two
nonterminal rows, and terminating at the Mersenne primes \(7\) and
\(31\). There is no repeated odd output anywhere in this component.

PARI gives the exact order

\[
 \operatorname{ord}_z(2)
 =339924001751040
 =2^{21}\cdot3\cdot5\cdot7\cdot29\cdot53231.          \tag{2}
\]

Consequently, for

\[
             a=\frac{\operatorname{ord}_z(2)}2
              =169962000875520,
\]

one has \(v_2(a)=20\) and

\[
             2^a\equiv-1\pmod z.                     \tag{3}
\]

The congruence does not lift modulo \(z^2\), so \(z\) divides
\(2^a+1\) exactly once. It can therefore occur as a simple binary seed
factor at exponent \(a\), not merely as a prime with a compatible
two-adic residue. This is a local component statement; a hypothetical
global completion would still have to choose \(z\) as simple rather
than as a repeated receiver, and would have to add no other suppliers
to the displayed child primes.

The companion verifier
[erdos1052-two-tail-seed-order-obstruction-new.py](erdos1052-two-tail-seed-order-obstruction-new.py)
runs the PARI certificate, proves primality, checks every equation in
(1), verifies the exact order in (2), and checks the non-lift modulo
\(z^2\).

## Why the exact two-root theorem does not apply

Let

\[
             C=\frac{2^a+1}{z}.
\]

The complete seed factorisation contains the complementary cofactor
\(C\). In a putative family there is no reason for the corresponding
cofactors to remain fixed. Substituting \(z=2x_2y_2-1\) gives the exact
identity

\[
             2C x_2y_2=2^a+(C+1).                   \tag{4}
\]

The multiplier and the additive defect in (4) both contain the
uncontrolled complementary seed factor. This is not an equation
\(D_0x_2y_2=2^a+1\) with fixed \(D_0\). The uniform fixed-seed
two-root theorem therefore cannot be invoked after simply cutting at
the fork.

This identifies a necessary distinction in the unrestricted
two-tail escape:

- if the two tail endpoints themselves exhaust the simple seed roots
  up to a fixed direct factor, the fixed-seed theorem gives finiteness;
- if the tails lie below a seed fork, exact order recovery at that
  root can coexist with both prime arms, and the complementary seed
  factor remains in the cut equation.

The example is not a unitary perfect number and does not construct
infinite prime paths. In particular it asserts neither closure of the
remaining seed factors, absence of outside suppliers, nor the global
abundance and transfer identities. Its supply relations are unique
only inside the displayed fragment. It is an exact real-prime
obstruction to a proposed local implication: seed order, primality and
the displayed two-arm successor equations do not by themselves rule
out the geometry.

One finite example does not refute an asymptotic theorem saying that
such fragments cannot exist at arbitrarily large phases, depths or arm
lengths. It only rules out a local contradiction, or any universal
finite threshold already below the displayed phase \(20\), based on
these conditions alone.

## Consequence for a global proof

Any reduction of the finite-terminal two-tail alternative to the
fixed-seed theorem must first control the complementary seed cofactor
or cancel it through a genuinely global forest identity. The
half-order congruence alone cannot do this. Equivalently, a successful
argument must use at least one of:

1. the factorisation of the rest of \(2^a+1\);
2. the exact abundance contribution of the other seed components; or
3. a global transfer or collision constraint linking those components
   to the two arms.

Terminal-path and antichain bounds only force large values inside the
component. The example already has them. They do not turn (4) into a
fixed-multiplier two-root equation, so they cannot on their own exclude
the rational-product two-tail limit.
