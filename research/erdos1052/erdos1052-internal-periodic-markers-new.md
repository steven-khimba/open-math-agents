# Periodic inverse markers survive an arbitrary ancestry prefix

The inverse-marker argument for a seed-rooted ordinary path extends through
an arbitrary ancestry prefix. Factoring the exact power of two from the
compressed prefix turns the apparent prefix carry into the numerator of an
odd rational number. The compression bounds put that rational number in
the interval \([-1,0)\), so its 2-adic binary expansion is purely periodic:
there is no preperiod and no loss of path bits in an actual binary forest.

The resulting theorem bounds every internal ordinary path in terms of an
explicit order modulo the seed cofactor times the prefix's odd multiplier.
If the path has small maximum cost, it also forces the normalised prefix
defect to be visible at that scale. This is a genuine extension of
[the seed-rooted marker bound](erdos1052-seed-rooted-periodic-markers-new.md).
It narrows the internal cost-flat escape, but does not exclude its two
remaining alternatives.

## Exact setup

Let

\[
 x_0=y,x_1,\ldots,x_n=r
\]

be odd primes, with \(n\ge1\), satisfying

\[
 x_i=2^{c_i}x_{i-1}-1,
 \qquad c_i\ge1\quad(1\le i\le n).                  \tag{1}
\]

Thus the internal ordinary path is read upwards from its lower endpoint
\(y\) to its top \(r\). Put

\[
 C=\sum_{i=1}^n c_i,
 \qquad T=\max_{1\le i\le n}c_i.                   \tag{2}
\]

Let \(z\) be the simple binary seed root above \(r\). Compress the unique
ancestry prefix from \(z\) down to \(r\), excluding \(r\), as

\[
 z=P_0r-V,
 \qquad P_0=2^sL,
 \qquad L\ \text{odd},
 \qquad 0\le V\le P_0-1.                            \tag{3}
\]

Here \(s\) is the sum of the dyadic costs on the prefix. The odd integer
\(L\) contains every odd multiplier folded into those prefix rows,
including simple siblings and repeated output. For a nonempty prefix,
the affine composition gives \(0<V<P_0\). For an empty prefix the
convention is

\[
 s=0,\qquad L=1,\qquad V=0,\qquad z=r.              \tag{4}
\]

Suppose

\[
 z\mid2^a+1,
 \qquad K=\frac{2^a+1}{z}.                          \tag{5}
\]

In the actual binary forest one automatically has

\[
 a\ge s+C.                                          \tag{6}
\]

Indeed, the prefix rows of total cost \(s\), the internal-path parent
rows of total cost \(C\), and the simple row \(y\), whose cost
\(c_y=v_2(y+1)\) is positive, are disjoint. Hence

\[
 s+C+c_y\le C_{\rm bin}.
\]

The exact binary balance \(a+1=C_{\rm bin}+b\), with \(b\ge0\), gives

\[
 a\ge s+C+(c_y-1)+b\ge s+C.
\]

Thus (6) holds even when the odd transfer is one.

## The prefix numerator

As in the seed-rooted case, composing the internal path gives

\[
 r=2^Cy-A,                                          \tag{7}
\]

where \(A\) is odd, \(0<A<2^C\), and its one-bit positions are

\[
 0,\ c_n,\ c_n+c_{n-1},\ldots,C-c_1.               \tag{8}
\]

Substituting (7) into (3) and then into (5) gives

\[
 K\bigl(2^{s+C}Ly-2^sLA-V\bigr)=2^a+1.             \tag{9}
\]

By (6), reduction modulo \(2^{s+C}\) yields

\[
 K(2^sLA+V)\equiv-1\pmod {2^{s+C}}.                 \tag{10}
\]

Reducing first modulo \(2^s\) shows that

\[
 W=\frac{1+KV}{2^s}                                 \tag{11}
\]

is an integer. Dividing (10) by \(2^s\), and putting

\[
 Q=KL,
\]

gives the exact marker congruence

\[
 \boxed{QA\equiv-W\pmod {2^C}.}                     \tag{12}
\]

Since \(A\) and \(Q\) are odd and \(C\ge1\), equation (12) makes \(W\)
odd. The compression bound \(V\le2^sL-1\) gives

\[
\begin{aligned}
 1+KV
 &\le1+K(2^sL-1)\\
 &=2^sKL-(K-1)
 \le2^sQ.
\end{aligned}
\]

Consequently

\[
 \boxed{1\le W\le Q,\qquad W\ \text{odd}.}          \tag{13}
\]

The exact, unreduced equation also gives

\[
 Qr-W=2^{a-s}.
\]

Since \(Q\) is odd, every common divisor of \(Q\) and \(W\) is one.
Thus \(\gcd(Q,W)=1\): the rational marker fraction is already reduced.
Furthermore,

\[
 \frac{2^{a-s}}r<Q\le\frac{2^{a-s}}{r-1}.
\]

The upper equality can occur when \(Q=W=1\); no strict upper bound is
needed below.

Equivalently, the normalised prefix defect is

\[
 \boxed{
 \frac WQ
 =\frac{V}{P_0}+\frac1{KP_0}.
 }                                                   \tag{14}
\]

## The rational marker word is purely periodic

Define

\[
 h=
 \begin{cases}
  1,&Q=1,\\
  \operatorname{ord}_Q(2),&Q>1.
 \end{cases}                                        \tag{15}
\]

If \(Q>1\), put

\[
 G=W\frac{2^h-1}{Q}.
\]

Equation (13) shows that \(G\) is an odd integer with

\[
 1\le G\le2^h-1.
\]

In the 2-adic integers,

\[
 -\frac WQ
 =\frac G{1-2^h}
 =G\sum_{j\ge0}2^{jh}.                              \tag{16}
\]

Thus the binary expansion of \(-W/Q\) is purely periodic from bit zero,
with the same \(h\)-bit block \(G\) repeated forever. When \(Q=1\),
equation (13) forces \(W=1\), and the same description holds with
\(h=G=1\): the rational number is \(-1\), whose bits are all one.

There is no preperiod. This is exactly where the bounds in (13) matter:
an arbitrary rational with odd denominator is only eventually periodic,
whereas a negative rational in \([-1,0)\) has the pure block form (16).

Equation (12) says that the lower \(C\) bits of the marker integer \(A\)
are the lower \(C\) bits of (16). Therefore the reverse path-cost word
is obtained by truncating this pure periodic marker word at bit \(C\).

## Quantitative internal-path bound

List the one-bit positions of \(G\) as

\[
 0=g_0<g_1<\cdots<g_{w-1}<h,
\]

and form its circular gap block

\[
 \Gamma=(g_1-g_0,\ldots,g_{w-1}-g_{w-2},h-g_{w-1}), \tag{17}
\]

with \(\Gamma=(h)\) when \(w=1\). Its entries are positive and sum
to \(h\).

Write

\[
 C=qh+t,\qquad q\ge0,\quad0\le t<h.                 \tag{18}
\]

The top-to-bottom cost word \(c_n,\ldots,c_1\) consists of \(q\)
complete copies of \(\Gamma\), followed by a possibly empty truncation
of the next copy having total cost \(t\). Reversing the direction,
there is a bottom partial block of cost \(t\), followed by \(q\)
consecutive copies of the fixed block \(\operatorname{rev}(\Gamma)\).

If \(q=0\), then \(C=t<h<h\,2^hy\). Assume \(q\ge1\), and let \(u\)
be the prime reached from \(y\) after the bottom partial block. If
\(t=0\), then \(u=y\); otherwise the partial affine recurrence gives

\[
 u<2^ty<2^hy.                                       \tag{19}
\]

One complete copy of \(\operatorname{rev}(\Gamma)\) is an affine map

\[
 F(X)=2^hX-E
\]

with positive integer \(E\). Modulo the prime \(u\), this is a
permutation. The orbit of zero returns to zero after some
\(\tau\le u\) iterations. If \(q\ge\tau\), the vertex after
\(\tau\) complete blocks is a strictly larger multiple of \(u\),
contradicting primality. Hence

\[
 q<\tau\le u,\qquad q\le u-1.                       \tag{20}
\]

Combining (18)--(20) gives

\[
 \boxed{C<h\,2^hy.}                                 \tag{21}
\]

The arbitrary ancestry prefix changes the period modulus from the seed
cofactor \(K\) to \(Q=KL\), but causes no loss in the path length and no
extra exponential factor in (21).

## A maximum-cost phase constraint

If \(h\le C\), at least one complete circular gap block \(\Gamma\)
occurs in the actual cost word. Every entry of that block is at most
\(T\). In particular

\[
 h-g_{w-1}\le T,
\]

so

\[
 G\ge2^{g_{w-1}}\ge2^{h-T}.
\]

Since \(G=W(2^h-1)/Q\), this proves

\[
 \boxed{\frac QW<2^T.}                              \tag{22}
\]

Using (14), the result has the exact prefix-phase form

\[
 \boxed{
 h>C
 \quad\text{or}\quad
 \frac{2^sL}{V+1/K}<2^T.
 }                                                   \tag{23}
\]

For the empty prefix, \(s=0,L=1,V=0,W=1,Q=K\), so (23) reduces to the
seed-rooted dichotomy

\[
 h>C\quad\text{or}\quad K<2^T.
\]

Two useful consequences of (23) are:

1. If
   \[
   \frac{V}{P_0}\le2^{-T-1},
   \]
   then the second branch of (23), together with (14), forces
   \[
   \frac1{KP_0}>2^{-T-1},
   \qquad KP_0<2^{T+1}.                              \tag{24}
   \]
2. For a one-row ancestry prefix, \(V=1\). Therefore
   \[
   \frac{2^sL}{1+1/K}\ge2^T
   \quad\Longrightarrow\quad
   h>C.                                             \tag{25}
   \]

More generally, (23) says that a path whose individual costs are small
cannot coexist with both a short period \(h\le C\) and a prefix defect
that is invisible at scale \(2^{-T}\).

## Check on Wall's unitary perfect number

The known unitary perfect number with binary exponent \(a=18\) contains
the simple chain

\[
 109\longrightarrow11\longrightarrow3.
\]

Take the internal path \(11\longrightarrow3\), so

\[
 C=2,\qquad y=3,\qquad A=1.
\]

The one-row prefix satisfies

\[
 109=2\cdot5\cdot11-1,
\]

and therefore

\[
 s=1,\qquad L=5,\qquad V=1.
\]

The seed cofactor and the derived quantities are

\[
\begin{aligned}
 K&=\frac{2^{18}+1}{109}=2405,\\
 Q&=KL=12025,\\
 W&=\frac{1+KV}{2^s}=1203,\\
 \operatorname{ord}_{Q}(2)&=180.
\end{aligned}
\]

The exact congruence (12) reads

\[
 12025\cdot1\equiv-1203\pmod4,
\]

and \(12025+1203=13228\) is divisible by four.  Here \(h=180>C=2\),
so the example lies in the large-order branch of (23).  This finite
check illustrates the internal-prefix quantities; it does not test the
asymptotic escape.

## What this resolves and what remains

The bounded-mean subrun theorem produces internal ordinary paths with
length \(n\to\infty\) and maximum cost \(T=o(n)\). For every such path,
the present result gives the unconditional alternatives

\[
 h>C\ge n
\]

or

\[
 \frac{V}{P_0}+\frac1{KP_0}>2^{-T}=2^{-o(n)}.        \tag{26}
\]

Thus the arbitrary-prefix issue is no longer a loss of marker
periodicity. It has been localised to two explicit escapes:

* a base-two order modulo \(KL\) larger than the entire path cost; or
* a compressed prefix defect whose normalised size is not too small.

Neither escape is presently impossible. The odd prefix multiplier \(L\)
contains unconstrained siblings and repeated output, so its order may be
large. The normalised defect \(V/P_0\) may also stay bounded away from
zero, in which case the second branch of (26) is automatic even though
\(T=o(n)\). Equation (21) supplies no contradiction when \(h\) or \(y\)
grows.

For comparison, if one assumes only \(a\ge C\ge s\), rather than the
actual-forest inequality \(a\ge s+C\), reduction modulo \(2^C\) determines
only the lower \(C-s\) marker bits. Put

\[
 H=C-s,
 \qquad
 k=\left\lfloor\frac{C-s-1}{h}\right\rfloor
\]

when \(C>s\), and \(k=0\) otherwise. Only these \(k\) complete top
periods are guaranteed. If \(C\le s\), the bound below is immediate.
Otherwise put \(d=C-kh=s+(H-kh)\). The definition of \(k\) gives
\(0<d\le s+h\). The prime \(u\) at the bottom of the repeated blocks
therefore satisfies \(u<2^dy\le2^{s+h}y\), and the repeated-block
argument gives \(k<u\). Consequently

\[
 C=d+kh
 \le s+h+h(u-1)
 =s+hu
 <s+h\,2^{s+h}y.
\]

Thus the weaker bound is

\[
 C<s+h\,2^{s+h}y.                                   \tag{27}
\]

A complete period, and hence the phase constraint (22), is guaranteed
in this weaker setting only when \(C>s+h\). The positive endpoint-row
cost in the real binary forest is precisely what removes this loss and
upgrades (27) to (21).

The theorem is a structural reduction, not a proof of the uniform
binary-exponent bound. Closing the long internal-path branch now requires
a global bound on the order of \(2\) modulo the moving prefix modulus
\(KL\), a reason the compressed defect \(V/P_0\) must be exponentially
small, or a contradiction coupling these two quantities to the remaining
forest.

The subsequent [cost-flat parent bound](erdos1052-cost-flat-parent-new.md)
shows that, when this order is at most \(C\), the complete multiplier at
the row immediately above the path is less than \(2^{T+1}\). It does not
bound higher prefix rows or rule out the large-order branch.
