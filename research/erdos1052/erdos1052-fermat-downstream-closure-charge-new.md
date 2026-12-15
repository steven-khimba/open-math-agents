# Fermat abundance charge across a condensation closure

The multi-vertex Fermat charge is stated for a terminal strongly connected
component.  A nonterminal Fermat component can be handled by adjoining every
repeated component reachable from it.  The same inequality then charges the
reduced denominator of the **whole downstream closure**.  It does not, in
general, charge the determinant of the initial Fermat component.

This gives an unrestricted-condensation extension and an exact abstract
countermodel to the stronger local reading.

## Downstream-closure theorem

Let `C_0` be a repeated-origin SCC containing a Fermat prime
`s\in\{257,65537\}`.  Let `T` contain `C_0`, every repeated SCC reachable
from it, and every complete simple-descendant group rooted at those repeated
origins.  Then `T` is downstream closed in the compressed repeated graph.

Assume all physical rows of `T` are disjoint from the ten-row reciprocal
block.  Order its SCCs topologically and put

\[
 M_T=\operatorname{diag}(e_p)-V,
 \qquad
 \Delta_T=\det M_T=\prod_{C\subseteq T}\det M_C>0.  \tag{1}
\]

Let

\[
 H_T=\operatorname{adj}(M_T),
 \quad b_s=(H_Tc)_s,
 \quad g_s=\gcd(\Delta_T,b_s),
 \quad h_s=\Delta_T/g_s,                             \tag{2}
\]

and let `u_s>0` be the total input valuation to the `s`-column from outside
`T`, including its binary input.

Although `M_T` is generally reducible, it is an invertible `M`-matrix.  Its
inverse is the Green matrix of the backwards absorbing supply chain and is
entrywise nonnegative.  For every `q\in T`, the first-hit decomposition gives

\[
 0\le (H_T)_{sq}\le(H_T)_{ss}.                      \tag{3}
\]

The column-sum identity also remains exact:

\[
 u^{\mathsf T}H_T=\Delta_T\mathbf1^{\mathsf T},
 \qquad
 u_s(H_T)_{ss}\le\Delta_T.                         \tag{4}
\]

The complete closure has no exterior odd output.  Its abundance is a
subproduct of the reciprocal block's complement and therefore satisfies

\[
 A_T< B:=\frac{225503}{2^{17}}.                     \tag{5}
\]

Applying (3)--(5) to the exact adjugate identity at `s` gives exactly the
terminal-component inequality

\[
 \boxed{
 h_s>
 \frac{\log2}
 {\log(s/(s-1))+u_s^{-1}\log B}.}                   \tag{6}
\]

In particular `h_s\ge2`, and hence

\[
 \boxed{
 \prod_{C\subseteq T}\det M_C=\Delta_T\ge2.}       \tag{7}
\]

All stronger numerical consequences from the terminal theorem pass to the
closure: for example `u_{257}\ge38` forces `h_{257}\ge39`, while
`u_{65537}\ge9867` forces `h_{65537}\ge9868`.

The new content is the scope: the Fermat origin itself need not be terminal.
The price is that (7) charges a product over its entire downstream
condensation closure.

## Why the charge cannot be assigned to the first SCC

The following exact compressed two-component ledger fits under the same
reciprocal abundance ceiling.  Use repeated bases `(257,107)` with

\[
 M=\begin{pmatrix}1&-1\\0&4\end{pmatrix},
 \qquad
 c=\begin{pmatrix}2\\27\end{pmatrix}.              \tag{8}
\]

The first singleton SCC has determinant one and one outgoing valuation to
the second; the terminal singleton has determinant four.  The column sums,
and hence exterior valuations, are

\[
 u=(1,3).                                           \tag{9}
\]

Assign the exact group abundances

\[
 A_{257}=\frac{4\cdot107}{257}=\frac{428}{257},
 \qquad
 A_{107}=\frac{2^{27}}{107^4}.                     \tag{10}
\]

Both exceed one, and their product is

\[
 A_T=\frac{2^{29}}{257\cdot107^3}
     <\frac{225503}{2^{17}}=B.                     \tag{11}
\]

For the full closure,

\[
 \Delta_T=4,
 \qquad
 H_T=\begin{pmatrix}4&1\\0&1\end{pmatrix},
 \qquad
 b_{257}=35,
 \qquad
 h_{257}=4.                                        \tag{12}
\]

Thus the full reduced denominator obeys the abundance charge, while the
initial Fermat SCC determinant is exactly one. At the purely compressed
level one may set `e_{257}=8` and `V_{257,257}=7`, leaving residual diagonal
one. The origin row itself would have dyadic cost one; the displayed
`c_{257}=2` is the **whole group cost**, reserving one further unit for
hypothetical simple descendants. No concrete descendants realising the
assigned return, output, abundance, and cost are claimed.

This is an abstract compressed ledger. It does not realise the displayed
groups by concrete successor rows and is not a unitary perfect number. It
proves that adjugate positivity, exterior valuations, the exact group cut,
the reciprocal abundance budget, and formal exponent divisibility cannot by
themselves localise the determinant charge to the first SCC. It does not
obstruct an argument that uses the actual factorisation of `257^8+1` or a
physical theorem restricting its simple-mediated returns.

## Scope and remaining target

The closure theorem is rigorous for actual complete groups in a hypothetical
unitary perfect number.  The countermodel is only an obstruction to a proof
from the compressed data.  A genuine bound on the initial SCC determinant
would need actual successor arithmetic preventing the charge from escaping
to downstream components, or an independent bound on condensation depth and
the downstream determinant product.

[`erdos1052-fermat-downstream-closure-charge-replay.py`](erdos1052-fermat-downstream-closure-charge-replay.py)
checks every matrix, cut, abundance, and threshold identity displayed here.
