# A terminal-support bound for transfer to one repeated prime

Let

\[
 S=2^a+1
\]

be the binary seed of a unitary perfect number, and let `F` be its actual
simple binary forest, stopped at repeated odd bases.  Fix a repeated odd
prime `q`.  For every physical simple row of `F` which supplies `q`, write

\[
 p+1=2^{c_p}q^{h_p}u_p,
 \qquad c_p\ge1,quad h_p=v_q(p+1)\ge1,quad q\nmid u_p. \tag{1}
\]

Let `P_q` be the set of these rows, and put

\[
 T=\sum_{p\in P_q}h_p=v_q(D_1),                     \tag{2}
\]

where `D_1` is the indirect transfer supplied by the simple binary rows.
If `P_q` is nonempty, define

\[
 H=\max_{p\in P_q}h_p.                               \tag{3}
\]

The empty case has `T=0` and all conclusions below are immediate.

Let `K` be the union of the **simple** prime divisors of the cofactors
`u_p`, as `p` ranges over `P_q`, and write

\[
 s=|K|.                                               \tag{4}
\]

Equivalently, `K` is the set of simple children emitted by the
`q`-supplier rows.  Repeated prime divisors of the cofactors are deliberately
not counted in `K`: different rows may supply the same repeated base, while
a simple prime column has a unique physical supplier.

## The hybrid bound

Define

\[
 L_q(a)=\max\{n\ge0:q^n n!\le2^a+1\}.               \tag{5}
\]

Then

\[
 \boxed{
 |P_q|\le s+L_q(a),
 \qquad
 T\le H\bigl(s+L_q(a)\bigr).
 }                                                     \tag{6}
\]

To prove this, split the supplier rows into nonterminal and terminal rows
of the simple forest.  Every nonterminal supplier has at least one simple
child, and that child divides `u_p` in (1).  Choose one such child from each
nonterminal supplier.  The chosen children are distinct by unique supply
of a simple column.  This injects the nonterminal suppliers into `K`, so
there are at most `s` of them.

The remaining supplier rows have no simple children.  They are leaves of
the simple forest, and hence form an antichain.  If there are `n` such
terminal suppliers, the
[antichain seed bound](erdos1052-binary-antichain-q-spacing-new.md) and
common-floor spacing give

\[
 q^n n!\le\prod_{p\text{ terminal supplier}}p\le S. \tag{7}
\]

Indeed the integers `(p+1)/(2q)` are distinct and positive, their product
is at least `n!`, and `p>=(p+1)/2`.  Thus `n<=L_q(a)`.  This proves the
site bound in (6), and the valuation bound follows from `h_p<=H` at every
site.

For fixed `q`, Stirling's formula gives

\[
 L_q(a)=(1+o(1))\frac{a\log2}{\log a}.               \tag{8}
\]

Consequently

\[
 H=o(\log a),\qquad Hs=o(a)
 \quad\Longrightarrow\quad T=o(a).                  \tag{9}
\]

This conclusion has no hypothesis on the depth or width of the binary
forest.  In particular it excludes linear transfer to `q` when the allowed
`q`-adic heights belong to a fixed finite set of integers and the union of
the allowed simple cofactor primes is fixed, or merely has size `o(a)`.
If every cofactor `u_p` is supported only on repeated primes, then `s=0`.

## Retaining height multiplicities at the terminal sites

Let `P_0` be the terminal `q`-supplier rows, and put

\[
 n=|P_0|,
 \qquad T_0=\sum_{p\in P_0}h_p,
 \qquad c_h=\#\{p\in P_0:h_p=h\},
 \qquad r=\#\{h:c_h>0\}.                             \tag{10}
\]

If `n=0`, this section is vacuous.  Since `P_0` is an antichain, exact
height spacing gives

\[
 \boxed{
 T_0\log_2q+\sum_{h\ge1}\log_2(c_h!)
 \le\log_2(2^a+1).
 }                                                     \tag{11}
\]

The multinomial coefficient is at most the number of words of length `n`
on `r` symbols, so

\[
 \frac{n!}{\prod_hc_h!}\le r^n.
\]

Using `n!>=(n/e)^n` in (11) gives the entropy form

\[
 \boxed{
 T_0\log_2q+n\log_2\!\left(\frac{n}{er}\right)
 \le\log_2(2^a+1).
 }                                                     \tag{12}
\]

The second term may be negative when `n` is small; equation (11) is the
sharper form in that range.

At most `s` suppliers are nonterminal, so

\[
 T_0\ge T-Hs,
 \qquad n\ge\frac{T_0}{H}.                           \tag{13}
\]

The function `x log(x/(er))` is increasing for `x>=r`.  Therefore, whenever
`T_0/H>=r`, equations (12)--(13) imply

\[
 \boxed{
 T_0\log_2q+
 \frac{T_0}{H}\log_2\!\left(\frac{T_0}{eHr}\right)
 \le\log_2(2^a+1).
 }                                                     \tag{14}
\]

For example, suppose along a sequence that

\[
 T\ge\delta a,qquad Hs=o(a),qquad
 \frac{H}{\log_2a}\longrightarrow\kappa\in(0,\infty),
 \qquad r=a^{o(1)}.                                  \tag{15}
\]

Then `T_0>=(delta-o(1))a`, and (14) gives the necessary condition

\[
 \boxed{
 \delta\left(\log_2q+\frac1\kappa\right)\le1.
 }                                                     \tag{16}
\]

This strictly improves the raw dyadic condition
`delta log_2 q<=1`.  When `H=o(log a)`, the simpler hybrid estimate (9)
already excludes every fixed positive `delta` under `Hs=o(a)`.

## Scope and limitations

The support parameter in (6) is the union of the actual simple child
primes.  Merely allowing finitely many abstract support patterns does not
bound `s` if the primes occupying those patterns move from row to row.
Likewise, a bound on the number of repeated primes in the cofactors does
not bound the number of supplier rows, because repeated recipients may be
used more than once.

A finite number of possible valuation heights is also insufficient if the
values themselves can grow.  One permitted height of order `a` can carry
linear transfer at a single site, in which case neither the site bound nor
the factorial term gives a contradiction.  The theorem requires a
numerical height cap such as `H=o(log a)`, or enough residual information
for the quantitative inequality (14) to fail.  Thus (6) closes the broad
bounded-height, controlled-simple-support regime, but it does not close the
highly concentrated one-site escape in the fixed-small-receiver branch.

