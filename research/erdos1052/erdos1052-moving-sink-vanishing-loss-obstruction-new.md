# Moving reciprocal sinks have no uniform abundance or logarithmic-loss charge

The rank-free carrier cascade terminates at a moving repeated base whose
exponent is low relative to a fixed power of that base.  A tempting next step
is to charge such a sink either by a positive abundance gap or by a fixed
proportional loss between the logarithmic mass which it receives and the mass
which its successor exports.

Neither charge is valid for one physical reciprocal block.  There is an
infinite sequence of two-row blocks with all of the following properties:

* both rows have dyadic cost one;
* the second base is a moving low-exponent sink;
* the valuation returned from the sink to the first base tends to infinity;
* the product of the two row abundances tends to one; and
* the logarithms of the external input and output differ by only
  \(\log 4+o(1)\).

The blocks are not unitary perfect numbers.  Their exterior columns remain
open.  They are a rigorous obstruction to a local closure principle: any
successful global argument must use the ancestry or closure of those exterior
columns, rather than a uniform abundance or proportional log-mass penalty at
the moving sink itself.

## Input theorem

Use the capacity-valid construction in
[`erdos1052-reciprocal-sink-capacity-new.md`](erdos1052-reciprocal-sink-capacity-new.md).
Fix an odd prime

\[
 p\equiv3\pmod4.
\]

For every positive integer \(K\), that construction gives arbitrarily large
primes \(r\), and positive integers \(d,c,t,E\), such that

\[
 \operatorname{ord}_r(p)=2d,\qquad
 c=v_r(p^d+1),\qquad E=p^t,
\tag{1}
\]

\[
 c<E,\qquad K+t<d,
\qquad v_p(r^E+1)=K+t.                                \tag{2}
\]

It also proves that both rows have exact dyadic cost one and gives the
uniform estimate

\[
 E\le \frac{p(r+1)}{2\log_p r}.                       \tag{3}
\]

Consequently, for every fixed \(B>1\) and \(C_0>0\),

\[
 E<C_0r^B                                                     \tag{4}
\]

once \(r\) is sufficiently large.

Define the positive odd exterior cofactors

\[
 F=\frac{p^d+1}{2r^c},
 \qquad
 G=\frac{r^E+1}{2p^{K+t}},                            \tag{5}
\]

and the exact external input and output of the displayed two-row cut by

\[
 I=p^{d-K-t}r^{E-c},
 \qquad O=FG.                                         \tag{6}
\]

The physical payments in the block are

\[
 p^d\longrightarrow r^c,
 \qquad r^E\longrightarrow p^{K+t}.                  \tag{7}
\]

The cited theorem proves the exact cut identity

\[
 \frac{4O}{I}
 =\left(1+\frac1{p^d}\right)
  \left(1+\frac1{r^E}\right).                        \tag{8}
\]

## A diagonal family with unbounded return

For each integer \(j\ge1\), apply the construction with \(K=j\).  Choose the
Dirichlet prime \(r_j\) beyond all thresholds required in the construction,
and additionally with \(r_j>j\).  This is possible because the construction
provides arbitrarily large primes for each fixed \(K\).

The returned valuation is

\[
 v_p(r_j^{E_j}+1)=j+t_j\ge j+1,                       \tag{9}
\]

so it tends to infinity.  The two row costs remain exactly one, hence the
whole displayed block has fixed dyadic cost two.

The order relation in (1) gives \(r_j-1\le p^{d_j}\), so \(r_j\to\infty\)
implies \(d_j\to\infty\).  Also \(E_j\ge p\), whence
\(r_j^{E_j}\to\infty\).  Therefore the displayed abundance

\[
 A_j
 :=\left(1+\frac1{p^{d_j}}\right)
   \left(1+\frac1{r_j^{E_j}}\right)                  \tag{10}
\]

satisfies

\[
 \boxed{A_j\longrightarrow1.}                        \tag{11}
\]

The two positive column deficits in (2) give

\[
 I_j=p^{d_j-j-t_j}r_j^{E_j-c_j}\ge pr_j,
\tag{12}
\]

so \(I_j\to\infty\).  Equation (8) now yields

\[
 \frac{I_j}{O_j}=\frac4{A_j}\longrightarrow4          \tag{13}
\]

and consequently

\[
 \boxed{
 \log I_j-\log O_j=\log4-\log A_j
 \longrightarrow\log4.
 }                                                     \tag{14}
\]

In particular,

\[
 \boxed{\frac{\log O_j}{\log I_j}\longrightarrow1.}   \tag{15}
\]

Finally, (3) says uniformly that the moving receiver is below every prescribed
superlinear polynomial exponent threshold: for each fixed \(B>1\) and
\(C_0>0\), all sufficiently late members satisfy

\[
 E_j<C_0r_j^B.                                         \tag{16}
\]

Thus these are precisely moving low-exponent sinks of the type left by the
rank-free cascade.

## The excluded local principles

The family proves that neither of the following uniform statements can hold
for all physical two-row reciprocal blocks of this type.

1. **Positive abundance charge.** There is no constant \(\epsilon>0\) such
   that every sufficiently large-return block has abundance at least
   \(1+\epsilon\).
2. **Proportional logarithmic loss.** There is no constant
   \(\epsilon>0\) such that every sufficiently large-return block satisfies
   \(\log O\le(1-\epsilon)\log I\).

Indeed (11) contradicts the first statement, and (15) contradicts the
second.  This remains true while the return valuation tends to infinity,
the total displayed dyadic cost stays two, and the receiving exponent obeys
every fixed superlinear low-exponent threshold (16).

There is still an exact *multiplicative* loss \(I/O\to4\), reflecting the two
dyadic cost units.  On the logarithmic scale relevant to the carrier and
capacity arguments, however, this is only an additive constant.  Iterating
such a local estimate can consume dyadic cost proportional to the number of
blocks, but cannot by itself give a bound independent of
\(a=v_2(N)\).

## Scope and next required input

This is not an asymptotic family of unitary perfect numbers.  The input
columns in \(I_j\) still require ancestors, and every prime factor of
\(O_j\) still requires a receiving row.  Those obligations are exactly the
information omitted by the two-row cut.

Accordingly the moving-sink escape cannot be eliminated by charging only
its two displayed rows.  A successful unrestricted proof must impose a
global condition on at least one of:

* the complete ancestry needed to supply \(I_j\);
* the full descendant closure needed to absorb \(O_j\);
* collisions between those two exterior systems and the binary forest; or
* the cumulative dyadic cost of a sequence of such blocks, with an argument
  that does not merely reproduce the available budget \(a+1\).

The theorem narrows the target: a fixed local abundance gap or a fixed
proportional logarithmic contraction at moving low-exponent sinks is false,
even under exact physical divisibility and exact cut identities.
