# Even donors force return complexity or two-step exterior capacity

Let `q^e` be a repeated odd prime-power row in a unitary perfect number,
with `e` positive and even.  An immediate odd prime receiver `r` of
`q^e+1` satisfies

\[
 q^e\equiv-1\pmod r.
\]

Since `q^e` is a square, `-1` is a quadratic residue modulo `r`, and
therefore

\[
 r\equiv1\pmod4.                                      \tag{1}
\]

In particular no direct receiver is a Mersenne prime.  This observation
alone does not remove the simple-row escape: an immediate simple receiver
has cost one and can pass its odd output to the next generation.  The
result below quantifies the resulting alternatives.

## An exact two-step output inequality

Factor the odd part of the successor as

\[
 q^e+1=2M_0\prod_{r\in P}r,                           \tag{2}
\]

where `P` is the set of immediate simple receiving bases and `M_0`
contains, with multiplicity, all immediate payments to repeated bases.
The simple factors in (2) occur only once because a simple column has
capacity one.  Put `N=|P|`.

For every `r in P`, equation (1) gives `v_2(r+1)=1`.  Separate its
possible return to `q` by writing

\[
 r+1=2q^{h_r}E_r,
 \qquad h_r\ge0,
 \qquad (q,E_r)=1.                                    \tag{3}
\]

Here `E_r` is the complete odd output from the row `r` to bases other
than `q`; it may contain both simple and repeated recipients.  Define the
two-step exterior log weight

\[
 T=\log M_0+\sum_{r\in P}\log E_r.                    \tag{4}
\]

Let `H` be the total valuation returned to `q` by all simple descendants
of the group, not just the immediate rows in `P`, and put

\[
 b=e-H>0.                                              \tag{5}
\]

Positivity is the
[strict-loss inequality for a repeated origin](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size).

The immediate return sum satisfies `sum h_r<=H`.  Taking logarithms in
(2)--(3) therefore gives

\[
\begin{aligned}
 T
 &\ge\log M_0+\sum_{r\in P}\log r
       -N\log2-\sum_{r\in P}h_r\log q\\
 &=\log(q^e+1)-(N+1)\log2
       -\sum_{r\in P}h_r\log q\\
 &>\boxed{b\log q-(N+1)\log2}.                       \tag{6}
\end{aligned}
\]

Thus direct weight that is not returned to the origin must reappear as
physical output within two steps, up to one bit for each immediate simple
root.

## Combining with the return-rank bound

Let `m` be the number of simple rows anywhere in the group that make a
positive return to `q`.  The
[phase-free ranked return bound](erdos1052-minimum-return-multiplicity.md#ranked-consequence)
gives

\[
 2^m(b-1)\ge e-1,                                     \tag{7}
\]

apart from its sole exception

\[
 (q,e,b)=(3,2,1),
\]

realised by the cycle `3^2 -> 5 -> 3`.  The trivial no-return case is
included in (7) with `m=0` and `b=e`.

Outside this exception, combining (6)--(7) yields

\[
 \boxed{
 T>\left(1+\frac{e-1}{2^m}\right)\log q
       -(N+1)\log2.
 }                                                     \tag{8}
\]

For a convenient trichotomy, fix `0<delta<1` and put

\[
 R=(e-1)^\delta.
\]

Outside the exceptional cycle, at least one of the following holds:

1. `m>(1-delta)log_2(e-1)`;
2. `N+1>R log(q)/(2log 2)`;
3. `T>R log(q)/2`.

Indeed, if the first two alternatives fail, (7) gives `b>=1+R`,
and (6) gives the third.  This statement assumes no bound on receiving
support, packet multiplicity, or branching below the immediate roots.

## Near-ceiling interpretation

Suppose the full residual abundance is `1+exp(-L)`, as in the
near-ceiling notation `exp(L)=D/G`.  Every residual physical row
`x` then satisfies

\[
 x\ge \exp(L).                                         \tag{9}
\]

When `T>0`, split the physical payments it counts between simple and
repeated receiving bases.  If the simple share is at least `T/2`, at least
one such receiver exists and (9) makes it a giant simple row at the second
step.  Otherwise the repeated share is at least `T/2`; the sum of the full
log capacities of the distinct repeated receivers is at least this share,
because their incoming valuation columns have exactly those capacities.

Consequently an even-exponent donor outside the exceptional `3^2` cycle
has the following global alternatives:

1. logarithmically many simple return marks;
2. polynomially many immediate simple roots at the scale in the preceding
   trichotomy;
3. giant simple rows within two steps; or
4. comparable capacity in external repeated receivers.

This genuinely removes direct Mersenne terminals from the first-step
export, but it does not prove a global contradiction.  A Mersenne terminal
may occur one step later: the exact prime fragment

\[
 5^2+1=2\cdot13,
 \qquad13+1=2\cdot7,
 \qquad7+1=8
\]

shows the mechanism.  More generally a small number of very large simple
roots, many returns, or moving repeated capacity can absorb the export.
The existing two-step pressure theorem gives stronger near-full export
when `2q` divides `e`; (8) instead applies to every even exponent and is
strongest when the return-mark count is below `log_2 e`.
