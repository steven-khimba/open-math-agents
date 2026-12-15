# An internal unit chain leaves off-spine budget

Let

\[
 N=2^a\prod_{p\ {\rm odd}}p^{e_p}
\]

be a unitary perfect number. Let \(F\) be its actual simple binary
forest, stopped at repeated odd bases. Suppose one simple ancestry path
contains \(L\ge1\) consecutive multiplier-two edges

\[
 x_j+1=2x_{j-1}\qquad(1\le j\le L),
 \tag{1}
\]

where \(y=x_0\) is an actual odd prime and \(r=x_L\) is the top of the
run. Thus

\[
 x_j=1+2^j(y-1),\qquad r=1+2^L(y-1).
 \tag{2}
\]

The run may be internal: no bound is imposed on the ancestry prefix
between its seed root and \(r\), and that prefix may branch and carry
arbitrary repeated output.

Let \(z\) be the simple seed root above \(r\). On the unique simple path
from \(z\) to \(r\), exclude \(r\) and let \(H\) be the sum of the
dyadic costs of the remaining prefix rows. Let \(C_{\rm bin}\) be the
total dyadic cost of \(F\), let \(D\) be its complete odd transfer, and
put

\[
 b=\lceil\log_2D\rceil,
 \qquad
 C_{\rm rest}=C_{\rm bin}-H-L,
 \tag{3}
\]

with \(b=0\) when \(D=1\). The cost \(C_{\rm rest}\) includes every
off-path row, the endpoint \(y\), and all rows below it.

Then

\[
 \boxed{
 C_{\rm rest}+b
 \ge1+\left\lceil\log_2(L+1)\right\rceil .
 }
 \tag{4}
\]

Equivalently,

\[
 \boxed{
 L\le2^{C_{\rm rest}+b-1}-1.
 }
 \tag{5}
\]

Thus a multiplier-two run cannot absorb all but bounded cost and
transfer budget even when an arbitrary branching prefix lies above it.

## Compressing the arbitrary prefix

At a prefix row \(u\), select the unique simple child \(v\) on the path
to \(r\) and fold every simple sibling and every repeated output into
the integer \(A_u\). The exact row equation is

\[
 u+1=A_uv,
\]

where \(A_u\) is even and \(v_2(A_u)\) is exactly the dyadic cost of
\(u\). Composing these equations gives

\[
 z=Pr-V,
 \qquad
 v_2(P)=H,
 \qquad
 0\le V\le P-1.
 \tag{6}
\]

The last bound follows inductively because every path multiplier is at
least two. For an empty prefix the convention is \(P=1\), \(V=H=0\).
In particular,

\[
 z\ge P(r-1)+1
   \ge2^{H+L}(y-1)+1.
 \tag{7}
\]

Let

\[
 d=\frac{\operatorname{ord}_z(2)}2.
\]

Seed divisibility gives \(d\mid a\), with \(a/d\) odd, and
\(z\mid2^d+1\).

There is a separate order bound at the bottom of the run. If
\(s=\operatorname{ord}_y(2)\) and \(s\le L\), equation (2) gives

\[
 x_s=1+2^s(y-1)\equiv0\pmod y.
\]

This row is larger than \(y\), contradicting its primality. Hence

\[
 L<\operatorname{ord}_y(2)\le y-1,
 \qquad y-1\ge L+1.
 \tag{8}
\]

Combining (7)--(8) with \(z\le2^d+1\) proves

\[
 d\ge H+L+\left\lceil\log_2(L+1)\right\rceil.
 \tag{9}
\]

Finally the exact binary balance is

\[
 a+1=C_{\rm bin}+b=H+L+C_{\rm rest}+b.
\]

Since \(a\ge d\), inequality (9) gives (4), including its extra one.

## Every odd endpoint factor is large

The endpoint also gives a local restriction independent of the seed
prefix. Let \(\ell\) be any odd prime divisor of \(y+1\). Reduction of
(2) modulo \(\ell\) gives

\[
 x_j\equiv1-2^{j+1}\pmod\ell.
 \tag{10}
\]

If \(L\ge\operatorname{ord}_\ell(2)-1\), the corresponding row in
(10) is a multiple of \(\ell\). It is larger than \(y>\ell\), so it
cannot be prime. Therefore

\[
 \boxed{
 L\le\operatorname{ord}_\ell(2)-2\le\ell-3,
 \qquad \ell\ge L+3.
 }
 \tag{11}
\]

This applies simultaneously to simple children and repeated outputs of
the endpoint.

The repeated-packet instance of (11) is the zero-lower-segment case of
the modular tariff in
[mediated runs](erdos1052-mediated-run-tariff.md#a-long-unit-run-restricts-its-bottom-residue).
It is included here to make the endpoint consequences of the internal
run explicit. The new ingredient of this note is the prefix-independent
off-spine estimate (4).

Several endpoint cases follow.

1. If \(q\) is a repeated receiver with \(q\mid y+1\), then
   \(q\ge L+3\). In particular a fixed repeated prime cannot be charged
   at the bottom of an unbounded unit run. Since \(q\mid D\), one also
   has

   \[
   b\ge\left\lceil\log_2(L+3)\right\rceil.
   \tag{12}
   \]

2. If \(y\) is an uncharged unary row and the unit run is maximal, then
   its equation has the form

   \[
   y+1=2^c w,\qquad c\ge2,
   \]

   for its unique simple child \(w\). Equation (11) gives
   \(w\ge L+3\) and
   \(\operatorname{ord}_w(2)\ge L+2\). Thus a maximal unit run may
   continue through a nonunit unary edge, but only to another large
   prime; it need not end at a fork. There is no lower bound \(c>L\)
   in this case. The actual prime chain

   \[
   73\longrightarrow37\longrightarrow19,
   \qquad 19+1=2^2\cdot5,
   \]

   has \(L=2\) and \(c=2\).

3. If \(y\) is an uncharged fork, every one of its simple children is
   at least \(L+3\) and has base-two order at least \(L+2\).

4. If \(y\) is an uncharged terminal, then \(y+1=2^c\). Since \(y\) is
   a Mersenne prime, \(\operatorname{ord}_y(2)=c\). Equation (8) gives

   \[
   c\ge L+1.
   \tag{13}
   \]

   Hence a terminal below an unbounded unit run itself triggers an
   unbounded dyadic row cost.

If \(y\) is explicitly the first nonordinary row below a maximal
ordinary run, the charged, fork, and terminal cases are exhaustive. For
a merely maximal multiplier-two run, case 2 is an essential fourth
possibility.

## Scope and remaining escape

Equation (4) is a real tightening of the pure-chain branch: the cost
forced outside the spine remains logarithmic even after an arbitrary
prefix is included in the spine. It does not bound \(a\), because the
off-spine forest can pay this logarithmic amount.

Nor does it close alternative 4 of the
[linear-scale frontier](erdos1052-seed-linear-scale-frontier-new.md).
That alternative supplies a long ordinary run whose positive dyadic
costs may vary; it need not contain an unbounded multiplier-two
subrun. Even for a unit run, (4) permits the logarithmic off-spine
budget. The endpoint alternatives left open are a moving large receiver,
an uncharged fork with large children, or a nonunit unary continuation
to a large child. Additional control of those descendant branches is
still required.
