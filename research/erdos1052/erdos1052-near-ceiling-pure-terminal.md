# A pure residual terminal consumes the near-ceiling budget

Let \(n\) be unitary perfect, \(a=v_2(n)\), \(D>1\) its binary
transfer, \(b=1+\lfloor\log_2D\rfloor\), and \(G=2^b-D\).
Let \(N\) count the physical residual rows, including both
simple rows and repeated prime powers. Suppose the transfer
dominates its binary budget and \(G\le D^{1-\delta}\) for a
fixed \(\delta>0\). Then, for sufficiently large \(a\),
\[
         s\,(N+\log(a+3))\gg_\delta
               \frac{a}{\log\log(a+3)},               \tag{1}
\]
where \(s\) is the number of repeated groups downstream of
one indirectly fed prime \(p\le(\log(a+3))^{O(1)}\).
In particular \(N\gg_\delta\sqrt{a/\log\log(a+3)}\).
This does not cap the largest repeated base. If the total
number of repeated bases is bounded, (1) instead forces
\(N\gg_\delta a/\log\log(a+3)\), with a constant depending on
that bound.

A **pure terminal** means a simple residual prime whose
successor is a power of two. If one exists, then
\[
 N\le\lceil\log_2G\rceil
 \quad\text{and hence}\quad
 \log G\gg_\delta\sqrt{a/\log\log(a+3)}
\]
for sufficiently large \(a\). Thus a smaller gap forces
every residual simple subtree to pay a repeated base.
For the exact gap \(G=1\), a pure terminal is impossible at
any \(a\). When \(G\le 2^{b/2}\), at most one pure terminal
can occur.

## An upper bound for row heights from the exact abundance

Write the ordered physical residual rows as
\(x_1<\cdots<x_N\). Their abundance is \(2^b/D=1+G/D\).
Before choosing row \(x_j\), the remaining abundance is
\(u_j/v_j>1\) in lowest terms, with
\(u_j\le2^b\prod_{i<j} x_i<2D\prod_{i<j}x_i\).
There are \(m=N-j+1\) remaining factors and each is
at most \(1+1/x_j\). Hence
\[
 \frac1{x_j}\ \ge\ (u_j/v_j)^{1/m}-1
 \ \ge\ \frac{u_j-v_j}{m u_j}
 \ \ge\ \frac1{m u_j},
\]
where the middle bound follows by integrating the derivative
of \(z^{1/m}\) from 1 to \(u_j/v_j\).
It follows by induction that
\[
              \log x_N\le 2^{N-1}\log(2ND).           \tag{2}
\]
Only the exact abundance and positivity were used.

By dominance and the assumed gap, \(L=\log(D/G)\gg_\delta a\).
The [local receiver sieve](erdos1052-local-receiver-sieve.md)
therefore supplies the prime \(p\). Every physical residual
row is at least \(e^L\), since even a single abundance factor
is at most \(1+G/D\). Apply the
[downstream determinant estimate](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components)
with this \(p\). The reduced denominator \(h_p\) there is
at most the product of the exponents of its \(s\) downstream
repeated bases. Every such exponent is at most \(\log x_N\),
so (2) gives
\[
 \log h_p\le s\log\log x_N\ll s\,(N+\log(a+3)).
\]
The determinant inequality now yields
\(L\ll\log p\,(1+\log h_p)\).
Here \(\log p\ll\log\log(a+3)\), which proves (1).
Since \(s\le N\) and \(\log a=o(\sqrt{a/\log\log a})\),
the stated lower bound on \(N\) follows.

## Pure terminals

A pure terminal is \(q=2^k-1\) with dyadic cost \(k\).
The residual also contains a repeated row, since \(D>1\).
Thus the terminal's own factor \(2^k/(2^k-1)\) is
strictly below the full residual abundance \(2^b/D\).
Equivalently \(G>2^{b-k}\). In particular \(k\le b\)
excludes \(G=1\). Two such terminals would each have
\(k>b-\log_2G\); their combined cost would exceed \(b\)
if \(G\le2^{b/2}\).

More generally the other \(N-1\) rows cost at least one
dyadic unit each, so \(N-1\le b-k<\log_2G\). Hence
\(N\le\lceil\log_2G\rceil\), which combines with (1).
Every finite simple subtree has a terminal if followed
down through simple children, so if there is no pure
terminal, that subtree must pay a repeated base somewhere.

This removes pure residual branches in a small-gap regime.
Simple rows with repeated outputs still have to be controlled.
