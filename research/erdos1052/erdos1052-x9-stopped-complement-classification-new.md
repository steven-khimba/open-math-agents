# Exact classification of the stopped complement at nine

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect. Form the complete binary simple forest and the stopped
reachability fixed point \(U_X\) from
[`erdos1052-low-boundary-simple-bridge-new.md`](erdos1052-low-boundary-simple-bridge-new.md),
and specialise to \(X=9\).

Let \(G\) be the union of the binary simple forest and \(U_9\), and let
\(R\) be the set of all odd physical rows outside \(G\). Then exactly one
of the following holds.

1. The row \(3^2\) is absent and \(R=\varnothing\).
2. The row at base \(5\) is simple and
   \[
   \boxed{R=\{3^2,5\}}.                               \tag{1}
   \]
   This block has exterior input \(I_R=3\), no exterior odd output, and
   abundance \(A_R=4/3\).
3. The row at base \(5\) is repeated, belongs to \(G\), and
   \[
   \boxed{R=\{3^2\}}.                                 \tag{2}
   \]
   This singleton has exterior input \(I_R=3^2\), exterior output
   \(O_R=5\), and abundance \(A_R=10/9\).

Thus all low-boundary recurrence at the smallest stopped threshold is
classified. The only possible return from the complement into the stopped
system is the exact edge

\[
 3^2\longrightarrow5^{e_5},
 \qquad e_5\ge2,                                      \tag{3}
\]

and in that case the stopped system supplies both copies in the receiving
column at \(3^2\), counting any direct contribution from the binary
origin.

The abundance of \(G\) is correspondingly one of the three exact values

\[
 A_G=
 \begin{cases}
 \displaystyle\frac{2^{a+1}}{2^a+1},&R=\varnothing,\\[6pt]
 \displaystyle\frac{3\cdot2^{a-1}}{2^a+1},
     &R=\{3^2,5\},\\[6pt]
 \displaystyle\frac{9\cdot2^a}{5(2^a+1)},
     &R=\{3^2\}.
 \end{cases}                                          \tag{4}
\]

Along an unbounded sequence these targets tend respectively to
\(2,3/2,9/5\). No other abundance share can be hidden in the complement
of the stopped system.

## The residual cost is at most four

At \(X=9\), the only possible repeated physical row at or below the
threshold is \(3^2\). If it is absent, the low repeated capacity is zero.
The stopped-closure saturation inequality gives

\[
 C_R<1,
\]

so \(R\) is empty.

Suppose henceforth that \(3^2\) is present. It is not a binary simple row
and the fixed point stops before entering it, so \(3^2\in R\). The total
low repeated capacity is \(B_9=\log_2 9\), and saturation gives

\[
 C_R<1+\log_2 9<5.
\]

Since \(C_R\) is integral,

\[
 \boxed{C_R\le4.}                                    \tag{5}
\]

Every odd input from \(G\) into \(R\) enters the sole low repeated column
at \(3^2\). Joint column capacity therefore gives

\[
 I_R\mid9.                                            \tag{6}
\]

The successor

\[
 3^2+1=2\cdot5                                      \tag{7}
\]

forces a physical row at base \(5\). We distinguish whether that row is
simple or repeated.

## A simple row at five gives the terminal 90 block

If the row at base \(5\) is simple, its unique incoming copy is supplied
by (7). It therefore belongs to \(R\), rather than to the binary forest or
\(U_9\). Its successor is

\[
 5+1=2\cdot3,                                        \tag{8}
\]

so the displayed pair already has cost two.

Any exterior odd output from \(R\) cannot enter a simple row of \(G\),
whose unique incoming copy is already supplied by its parent in the binary
forest or \(U_9\). It also cannot enter bases \(3\) or \(5\), whose
physical rows lie in \(R\). Hence every nontrivial exterior output has a
prime factor at least seven.

The cut identity

\[
 I_RA_R=2^{C_R}O_R                                   \tag{9}
\]

and the global bound \(A_R<2\) give

\[
 2^{C_R}O_R<2I_R\le18.
\]

Since \(C_R\ge2\), a nontrivial \(O_R\) with a prime factor at least
seven is impossible. Thus \(O_R=1\). Also \(I_R>1\), because otherwise
(9) would make the nonempty abundance at least two. Therefore

\[
 I_R\in\{3,9\},
 \qquad A_R=\frac{2^{C_R}}{I_R}.                     \tag{10}
\]

If \(I_R=3\), then \(1<A_R<2\) forces \(C_R=2\). The two displayed rows
already spend this cost, proving \(R=\{3^2,5\}\) and \(A_R=4/3\).

If \(I_R=9\), then \(C_R=4\) and \(A_R=16/9\). After removing the factor
\(10/9\) from \(3^2\), at most three rows on distinct prime bases would
need abundance product \(8/5\). Their product is maximised at physical
rows \(5,7,11\), but

\[
 \frac65\cdot\frac87\cdot\frac{12}{11}
 =\frac{576}{385}<\frac85.                            \tag{11}
\]

This contradiction excludes \(I_R=9\) and proves case 2.

## A repeated row at five must belong to the stopped system

Suppose the physical row at base \(5\) is \(5^{e_5}\), with
\(e_5\ge2\). First assume for contradiction that it lies in \(R\). Its
dyadic cost is one because \(5\equiv1\pmod4\), so again \(C_R\ge2\).
Every nontrivial exterior output now has a prime factor at least seven:
bases \(3\) and \(5\) both belong to \(R\), and exterior simple columns
are impossible by uniqueness. The argument after (9) again gives
\(O_R=1\) and (10).

If \(I_R=3\), then \(C_R=2\), so the only rows are \(3^2\) and
\(5^{e_5}\). Their abundance would satisfy

\[
 \frac{10}{9}\left(1+\frac1{5^{e_5}}\right)=\frac43,
\]

which forces \(e_5=1\), a contradiction.

If \(I_R=9\), then \(C_R=4\) and \(A_R=16/9\). Besides \(3^2\), there
are at most three rows. One is at least \(5^2=25\), and the other two
have distinct bases at least \(7\) and \(11\). Therefore

\[
 A_R
 \le\frac{10}{9}\cdot\frac{26}{25}
       \cdot\frac87\cdot\frac{12}{11}
 <\frac{16}{9},                                      \tag{12}
\]

again a contradiction. Hence \(5^{e_5}\notin R\), so it belongs to
\(G\).

Now the factor \(5\) in (7) is exterior output from \(R\), and therefore
\(5\mid O_R\). Equations (5)--(6), (9), and \(A_R<2\) give

\[
 2^{C_R}O_R<18.
\]

If \(C_R\ge2\), the left side is at least \(20\). Thus \(C_R=1\). The
row \(3^2\) already spends this unit, so

\[
 R=\{3^2\}.
\]

Substituting \(A_R=10/9\), \(C_R=1\), and \(5\mid O_R\) into (9) forces

\[
 I_R=9,
 \qquad O_R=5.                                       \tag{13}
\]

This proves case 3 and the exact bridge (3).

## The resulting exact 3-column budget when \(3^2\) occurs

Let

\[
 T_3(G)=v_3(2^a+1)+\sum_{x\in G}v_3(x+1),            \tag{14}
\]

where the binary-origin term and the physical-row terms count all copies
of \(3\) supplied from the stopped system into the receiving column at
base \(3\). In the two cases containing \(3^2\), the classification gives

\[
 \boxed{
 T_3(G)=
 \begin{cases}
 1,&R=\{3^2,5\},\\
 2,&R=\{3^2\}.
 \end{cases}}
                                                               \tag{15}
\]

Indeed, in the terminal pair the row \(5\) supplies one of the two copies
internally, leaving one copy for \(G\). In the singleton case, both copies
are exterior input. When \(R=\varnothing\), no analogous constant bound is
claimed: a row at base \(3\) may be absent, simple, or have exponent at
least three inside \(G\).

The binary contribution is

\[
 v_3(2^a+1)=
 \begin{cases}
 0,&a\text{ even},\\
 1+v_3(a),&a\text{ odd}.
 \end{cases}                                          \tag{16}
\]

Hence in the pair case an odd \(a\) must satisfy \(3\nmid a\), while in
the singleton case an odd \(a\) must satisfy \(v_3(a)\le1\). More
generally, every row \(p^f\in G\) with
\(p\equiv2\pmod3\) and odd \(f\) spends at least one of the at most two
units in (15). In the singleton case, if \(e_5\) is odd then the repeated
row at \(5\) alone spends

\[
 v_3(5^{e_5}+1)=1+v_3(e_5)
\]

of those two units. Thus \(v_3(e_5)\le1\), with equality saturating the
entire column outside the singleton row.

## Consequences and remaining obstruction

Dividing the full odd abundance \(2^{a+1}/(2^a+1)\) by the three possible
complement abundances proves (4). The classification gives a sharper
global reduction than the asymptotic cost statement alone:

* every odd physical row belongs to the binary forest, \(U_9\), or one
  of the explicitly displayed rows \(3^2,5\);
* the low stopped boundary supports no return unless the actual row at
  base \(5\) is repeated; and
* in that sole return case the boundary output is exactly
  \(3^2\to5^{e_5}\), while the binary origin and rows of \(G\)
  collectively supply the two exterior copies of \(3\) entering
  \(3^2\).

This does not yet bound \(a\). The repeated row \(5^{e_5}\) in case 3
may belong to a large internal SCC of \(U_9\), and the stopped system can
still contain the entire abundance core. The unresolved global problem
has nevertheless been reduced to one binary-reachable stopped system with
one of the three exact abundance targets in (4), and with only the single
explicit low-boundary bridge (3) available.

The finite [`erdos1052-stopped-closure-replay.py`](erdos1052-stopped-closure-replay.py)
checks the classification and exact boundary valuations on the five known
unitary perfect numbers. They exercise the empty and two-row cases, not the
repeated-5 singleton case; the replay is not a proof of exhaustiveness.
