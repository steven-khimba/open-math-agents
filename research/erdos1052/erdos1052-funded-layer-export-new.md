# A linearly funded seed layer must spend, co-transfer, or export

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect. Fix one repeated odd prime \(q\), and consider one
binary cyclotomic layer whose simple descendant components supply \(T\)
copies of \(q\). This note couples that incoming binary funding to the
outgoing factorisation of \(q^{e_q}+1\).

The result is a trichotomy. A layer carrying \(T\gg a\) either has linear
simple dyadic cost, has linear transfer away from the selected \(q\)-copies,
or is asymptotically saturated by \(q^T\). In the saturated case the repeated
row \(q^{e_q}\) exports comparable logarithmic mass to large primitive
recipients. This narrows the fixed-receiver escape found in
[`erdos1052-receiver-layer-mass-new.md`](erdos1052-receiver-layer-mass-new.md),
but it does not exclude any of the final export alternatives.

## The exact layer identity

Let \(d\mid a\) be the common half-order of the simple seed roots in the
selected layer, so its raw seed factor is

\[
 F_d=\Phi_{2d}(2).
\]

Let \(C_d\) be the total dyadic cost of all simple rows descending from
the simple roots of this layer. Let \(D_d\) be the layer's complete odd
transfer, including direct repeated seed factors and every repeated output
from those simple descendant components. Write

\[
 D_d=q^T W_d.                                      \tag{1}
\]

The integer \(W_d\) contains every transfer factor not among the selected
\(T\) indirect copies. It may still be divisible by \(q\), for example if
the layer also supplies \(q\) directly from the seed. No coprimality is
assumed.

If \(A_d\) is the product of the abundances of the layer's simple rows,
exact cancellation of all internal simple columns gives

\[
 A_d=\frac{2^{C_d}D_d}{F_d},
 \qquad 1\le A_d<2.                                \tag{2}
\]

The empty simple forest has \(A_d=1\); otherwise the strict upper bound
follows because these rows are a proper subset of the odd physical rows of
the unitary perfect number. Taking logarithms to base two in (1)--(2),

\[
 \boxed{
 C_d+\log_2W_d
 =\log_2F_d-T\log_2q+\log_2A_d.
 }                                                   \tag{3}
\]

The uniform cyclotomic estimate

\[
 \left|\log_2\Phi_h(2)-\varphi(h)\right|<K_2,
 \qquad
 K_2=\sum_{j\ge1}-\log_2(1-2^{-j})<3              \tag{4}
\]

follows directly from the Möbius product. Since
\(0\le\log_2A_d<1\), equations (3)--(4) give

\[
 \boxed{
 \left|
 C_d+\log_2W_d-
 \bigl(\varphi(2d)-T\log_2q\bigr)
 \right|<4.
 }                                                   \tag{5}
\]

This is the promised spend/co-transfer/saturation identity. For every fixed
\(\eta>0\), a layer with \(T\ge\kappa a\) satisfies at least one of

\[
 C_d\ge\eta a,
 \qquad
 \log_2W_d\ge\eta a,
 \qquad
 T\log_2q\ge\varphi(2d)-2\eta a-4.                \tag{6}
\]

In particular, along any sequence on which

\[
 T\ge\kappa a,
 \qquad C_d=o(a),
 \qquad \log W_d=o(a),                             \tag{7}
\]

one has

\[
 \boxed{
 T\log_2q=\varphi(2d)+o(a),
 \qquad \varphi(2d)\ge\kappa a\log_2q-o(a).
 }                                                   \tag{8}
\]

Thus the selected fixed receiver fills asymptotically all of the layer's
cyclotomic logarithmic capacity. Equation (5) is an exact consequence of
the standard layer identity; its use with the near-top concentration result
is the new coupling here.

## Almost all successor mass leaves for large primitive recipients

Put

\[
 e=e_q.
\]

The incoming valuation balance at \(q\) gives

\[
 e\ge T\ge\kappa a.                                \tag{9}
\]

We recall the raw-layer estimate proved in
[`erdos1052-large-order-rank-escape.md`](erdos1052-large-order-rank-escape.md).
For every \(Y\ge2\), the logarithmic mass of odd prime factors at most
\(Y\) in \(q^e+1\) satisfies

\[
 \sum_{\substack{r\le Y\\r\text{ odd prime}}}
     v_r(q^e+1)\log r
 \ll_q \log e+Y\tau(e).                            \tag{10}
\]

The same raw-layer calculation shows that the total logarithmic mass of
imprimitive occurrences is at most \(\log e\). The dyadic factor of
\(q^e+1\) is bounded in terms of the fixed base \(q\), so its total odd
logarithmic mass is

\[
 e\log q+O_q(1).                                   \tag{11}
\]

Fix \(0<\epsilon<1\), and take

\[
 Y=a^{1-\epsilon}.
\]

For \(\delta=\epsilon/2\), the elementary divisor bound gives
\(\tau(e)\ll_\delta e^\delta\). Since \(e\ge\kappa a\),

\[
 \frac{Y\tau(e)}e
 \ll_{\epsilon,\kappa}
 a^{1-\epsilon}e^{-1+\epsilon/2}
 \ll_{\epsilon,\kappa}a^{-\epsilon/2}=o(1).       \tag{12}
\]

Equations (10)--(12), after removing the \(O(\log e)\) imprimitive
mass, prove

\[
 \boxed{
 \sum_{\substack{r>a^{1-\epsilon}\\
                  \operatorname{ord}_r(q)\text{ is the raw layer order}}}
       v_r(q^e+1)\log_2r
 =(1-o(1))e\log_2q.
 }                                                   \tag{13}
\]

Here "raw layer order" means that \(r\) is a primitive prime divisor in
one of the cyclotomic factors of \(q^e+1\); the order varies with the raw
layer. The equality sums valuation multiplicity. Primitive valuations can
exceed one, so (13) must not be read as a lower bound for the number of
distinct recipient primes.

The relative error in (13) is uniform for \(e\ge\kappa a\): write it as
\(\delta_a=o(1)\). Under the saturation hypotheses (7)--(8),
\(T\log_2q=\varphi(2d)+o(a)=O(a)\). Hence, even when \(e\gg T\),

\[
 (1-\delta_a)e\log_2q
 \ge(1-\delta_a)T\log_2q
 =\varphi(2d)-o(a),
\]

because \(\delta_aT\log_2q=o(a)\). This gives the layer-normalised
consequence

\[
 \boxed{
 \text{primitive outgoing mass above }a^{1-\epsilon}
 \ge\varphi(2d)-o(a).
 }                                                   \tag{14}
\]

Thus essentially the whole logarithmic capacity that entered \(q\) from
the binary layer must reappear in the successor of the repeated row at
large primitive recipient bases.

## Simple recipients, repeated recipients, and multiplicity

Split the primitive recipients counted in (14) according to whether their
bases are simple or repeated rows of \(N\).

If \(r\) is simple, its total incoming valuation capacity is one. Since
\(q^e+1\) already supplies it, necessarily

\[
 v_r(q^e+1)=1.                                     \tag{15}
\]

No analogous statement holds for a repeated recipient: one repeated base
may absorb many valuation copies. This distinction repairs the tempting but
invalid inference that (14) alone forces many distinct bases.

Because (8) makes \(\varphi(2d)\gg a\), equation (14) gives the following
valid alternative for every fixed \(M>0\). At least one of these occurs:

1. repeated recipient bases absorb \(\Omega(a)\) logarithmic mass from
   \(q^e+1\);
2. some simple primitive recipient base satisfies \(r>a^M\);
3. there are \(\Omega_M(a/\log a)\) distinct simple primitive recipient
   bases.

Indeed, if the repeated share is less than one third of the mass in (14),
then the simple share is at least a fixed positive multiple of \(a\). If
all of those simple bases are at most \(a^M\), equation (15) bounds the
contribution of each by \(M\log_2a\), proving the third alternative.

Every repeated recipient here is external to \(q\), because
\(q\nmid q^e+1\). The first alternative is therefore genuine export to
other repeated columns, though it may be concentrated at a single base.

There is an additional parity refinement. If \(e\) is even, write
\(e=2^s m\) with \(s\ge1\) and \(m\) odd. Every primitive recipient has
order

\[
 \operatorname{ord}_r(q)=2^{s+1}c
\]

for some odd \(c\mid m\). Hence \(r\equiv1\pmod4\), and for its actual
row exponent \(e_r\ge1\),

\[
 \boxed{v_2(r^{e_r}+1)=1.}                         \tag{16}
\]

Thus in the even-\(e\) case all primitive recipients in (14), simple or
repeated, are cost-one physical rows. The mass can still be concentrated
in one repeated row, so this is not a count of \(\Omega(a)\) rows.

## What remains open

Equations (5) and (14) turn the near-top fixed-receiver escape into explicit
global alternatives:

* linear dyadic cost in the funded binary layer;
* linear co-transfer from that layer to other repeated bases;
* a superpolynomial simple recipient;
* \(\Omega(a/\log a)\) distinct simple recipients; or
* linear logarithmic capacity absorbed by external repeated bases.

All five are compatible with the currently proved global budgets. The full
odd-row dyadic ledger permits \(a/\log a\) cost-one rows. A single repeated
base may have a very large exponent, and no known theorem excludes one
superpolynomial exterior simple row. The abstract layer-capacity model in
`erdos1052-receiver-layer-mass-new.md` likewise shows that the incoming
inequalities alone allow growing coindices.

Accordingly this note is a structural circulation theorem, not a proof of
the uniform binary-exponent bound. A closure would need a uniform cap on
primitive valuation at repeated recipients, an obstruction to the many
large simple recipients, or a global descent showing that repeated export
cannot continue indefinitely.
