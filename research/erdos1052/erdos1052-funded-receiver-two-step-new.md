# A binary-funded receiver must spend cost or export within two steps

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be a unitary perfect number with \(a\ge1\).  Let \(D\) be the odd
transfer from the binary group to repeated odd bases.  Fix a repeated
base \(q\), write

\[
 e=e_q,
 \qquad d=v_q(D)>0,
\]

and group the row \(q^e\) with all of its simple descendants, stopping
each branch on first reaching another repeated row.  The integer \(d\)
is the valuation supplied to \(q\) by the binary group, directly or
through its simple forest.  No hypothesis on the other suppliers of
\(q\), the receiving support, or the width and depth of the residual
group is imposed.

## The funded non-self demand

Let \(H\) be the total valuation returned to \(q\) by simple rows in
its own group and put

\[
 b=e-H.
\]

Exact balance in the receiving column at \(q\) says that \(b\) is the
total valuation supplied from outside the group.  The binary funding is
part of this input, so

\[
 \boxed{b\ge d.}                                      \tag{1}
\]

The strict-loss identity for a repeated group also gives \(b>0\).

## Exact factorisation through the first simple generation

Factor the odd successor of the repeated row as

\[
 q^e+1=2^{c_0}M_0\prod_{r\in P}r.                    \tag{2}
\]

Here

- \(c_0=v_2(q^e+1)\);
- \(M_0\) contains, with valuation multiplicity, all immediate
  payments to repeated bases; and
- \(P\) is the set of immediate simple receiving bases.

Every factor in \(P\) occurs to valuation one in (2), because a simple
column has total incoming capacity one.  For each \(r\in P\), write its
complete odd output as

\[
 r+1=2^{c_r}q^{h_r}E_r,
 \qquad (q,E_r)=1.                                    \tag{3}
\]

The integer \(E_r\) may contain both simple and repeated recipients.
Define

\[
 C_1=c_0+\sum_{r\in P}c_r,
 \qquad
 T=\log M_0+\sum_{r\in P}\log E_r.                  \tag{4}
\]

Thus \(C_1\) is the dyadic cost of the repeated row and its immediate
simple roots, while \(T\) is all odd output within two steps which is
not returned immediately to \(q\).

Since \(r+1>r\), equations (2)--(3) give

\[
\begin{aligned}
 T
 &\ge\log M_0+\sum_{r\in P}\log r
       -\sum_{r\in P}c_r\log2
       -\sum_{r\in P}h_r\log q\\
 &=\log(q^e+1)-C_1\log2
       -\sum_{r\in P}h_r\log q.
\end{aligned}
\]

The displayed immediate returns are part of the full return, so
\(\sum h_r\le H\).  Using \(\log(q^e+1)>e\log q\) and (1) proves

\[
 \boxed{
 T>b\log q-C_1\log2
  \ge d\log q-C_1\log2.
 }                                                     \tag{5}
\]

In particular there is an unconditional cost-or-export dichotomy:

\[
 \boxed{
 T>\frac{d\log q}{2}
 \quad\text{or}\quad
 C_1>\frac{d\log q}{2\log2}.
 }                                                     \tag{6}
\]

This uses the actual binary funding, not merely the full exponent
\(e_q\).

## Exterior consequences

Every \(r\in P\) is an exterior simple base.  Indeed, it already
receives its unique valuation from \(q^e+1\); if it also divided the
binary seed, it would receive another valuation and would be repeated.
Let \(t_{\rm ext}\) count all odd bases of \(N\) which do not divide
\(2^a+1\).  Then

\[
 |P|\le t_{\rm ext}.                                  \tag{7}
\]

For fixed \(q\), the repeated-row cost \(c_0\) is bounded independently
of \(e\): it is one for even \(e\), and \(v_2(q+1)\) for odd \(e\).
Suppose that

\[
 d\ge\kappa a                                         \tag{8}
\]

for a fixed \(\kappa>0\).  If the export alternative in (6) fails,
then (6)--(7) force, when \(t_{\rm ext}>0\), an exterior simple root
\(r\in P\) with

\[
 c_r\ge
 \frac{\kappa a\log q}{2t_{\rm ext}\log2}-O_q(1),
 \qquad
 \log r\ge
 \frac{\kappa a\log q}{2t_{\rm ext}}-O_q(1).        \tag{9}
\]

If \(t_{\rm ext}=0\), the cost alternative is impossible for large
\(a\).  Thus when \(t_{\rm ext}=o(a)\), failure of linear two-step
export forces an exterior simple row of size
\(\exp(\Omega_q(a/t_{\rm ext}))\).

## Even receiver exponents

Suppose \(e\) is even.  Then \(c_0=1\).  Moreover every odd prime
\(r\mid q^e+1\) satisfies \(r\equiv1\pmod4\): the congruence
\(q^e\equiv-1\pmod r\) makes \(-1\) a quadratic residue modulo
\(r\).  Hence every immediate simple root has \(c_r=v_2(r+1)=1\),
and

\[
 C_1=|P|+1\le t_{\rm ext}+1.                          \tag{10}
\]

Equation (5) sharpens to

\[
 \boxed{
 T>d\log q-(t_{\rm ext}+1)\log2.
 }                                                     \tag{11}
\]

Under (8), at least one of the following therefore holds:

\[
 \boxed{
 t_{\rm ext}+1>
   \frac{\kappa a\log q}{2\log2}
 \quad\text{or}\quad
 T>\frac{\kappa a\log q}{2}.
 }                                                     \tag{12}
\]

Thus an even fixed receiver with linearly many binary-funded copies
forces either linear exterior width or linear actual output away from
that receiver within two generations.  No rank or support denominator
is lost.

## Following the whole simple group

Let \(O_q\) be the complete output of the group at \(q\) to repeated
bases other than \(q\), let \(C_q\) be its total dyadic cost, and let
\(A_q\) be its abundance.  Cancelling every simple internal edge and
the self-return gives the exact group identity

\[
 A_q=\frac{2^{C_q}O_q}{q^b}.
\]

Since \(A_q>1\), equations (1) and the group identity give

\[
 \boxed{
 \log O_q=b\log q-C_q\log2+\log A_q
 >d\log q-C_q\log2.
 }                                                     \tag{13}
\]

Therefore the complete group has the analogous alternative

\[
 \log O_q>\frac{d\log q}{2}
 \quad\text{or}\quad
 C_q>\frac{d\log q}{2\log2}.                         \tag{14}
\]

Every simple row in this group is exterior: a simple row already has
its unique supplier inside the group and cannot also receive from the
seed.  Consequently, under (8) and \(t_{\rm ext}=o(a)\), the second
alternative in (14) again forces an exterior simple row of dyadic cost
\(\Omega_q(a/t_{\rm ext})\).  Formula (13) is less local than (5), but
it follows every branch to an actual repeated destination.

## Large immediate recipients

There is an independent size refinement.  Write \(e=2^s m\), with
\(m\) odd.  The small-recipient estimate in
[the large-order rank note](erdos1052-large-order-rank-escape.md#most-of-one-large-exponents-successor-is-at-large-orders)
states, for every \(Y\ge2\),

\[
 W_{\le Y}(q)\ll\log m+Y\tau(m)\log q,               \tag{15}
\]

where \(W_{\le Y}(q)\) is the log weight, with valuation
multiplicity, of odd prime factors at most \(Y\) in \(q^e+1\).
Fix \(0<\varepsilon<1\), take \(Y=e^{1-\varepsilon}\), and use
\(\tau(m)\ll_\varepsilon e^{\varepsilon/2}\).  Since the total odd
output has weight at least \(e\log q-\log(q+1)\), one obtains

\[
 \boxed{
 W_{>e^{1-\varepsilon}}(q)
 \ge e\log q-\log(q+1)-\log e
       -O_\varepsilon(e^{1-\varepsilon/2}\log q)
 =(1-o_\varepsilon(1))e\log q.
 }                                                     \tag{16}
\]

Under (8), these recipients are larger than a fixed positive multiple
of \(a^{1-\varepsilon}\).  Simple recipients among them are exterior;
repeated recipients must provide the corresponding incoming capacity.

## Limitation

Equations (5), (11), (13), and (16) are export and concentration
statements, not contradictions.  The quantity \(T\) may enter further
simple rows before reaching a repeated base.  The complete output
\(O_q\) may be absorbed by one moving repeated receiver or circulate
through a large strongly connected component.  Likewise one giant
exterior simple row can absorb the dyadic-cost alternative in the odd
exponent case.  Existing rank-free cascade results propagate output
through high-exponent repeated receivers with negligible fractional
loss, but terminate at precisely the remaining giant-simple or moving
low-exponent sinks.

The fixed-receiver conclusion in
`erdos1052-seed-sublinear-multiplicity-new.md` supplies the hypothesis
(8) when the binary branching excess is linear.  Closing that regime
still requires a global bound on absorption by the moving repeated
sinks, or an arithmetic obstruction to the giant exterior row in (9).
