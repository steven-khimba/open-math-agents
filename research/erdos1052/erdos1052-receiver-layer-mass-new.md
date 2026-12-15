# Linear funding of one receiver concentrates in near-top seed layers

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect, let \(F\) be its canonical simple binary forest,
and let \(D_1\) be the odd transfer from rows of \(F\) to repeated odd
bases. Fix a repeated odd prime \(q\), and put

\[
 T=v_q(D_1).
\]

This note proves that linear indirect funding \(T\gg a\) cannot be
spread only over seed layers of small half-order. One seed layer has
half-order \(a^{1-o(1)}\), has subpolynomial odd coindex, and itself
carries \(a^{1-o(1)}\) copies of \(q\). If the number of distinct prime
divisors of \(a\) is bounded, the coindex can be fixed after passing to
a subsequence, and the corresponding fixed-coindex layer carries a
positive fraction of all \(q\)-funding.

No bound on the number, width, depth, terminal count, or individual
\(q\)-adic heights of the supplier rows is assumed. The conclusion does
not exclude the resulting near-top charged layer, so it does not prove a
uniform bound for the binary exponent.

## The selected-component cut

Let \(Z_q\) be the simple seed roots whose complete simple descendant
components supply at least one copy of \(q\). For \(z\in Z_q\), put

\[
 d_z=\frac{\operatorname{ord}_z(2)}2.
\]

Then \(d_z\mid a\) and \(a/d_z\) is odd. Group the roots by their value
of \(d_z\). Let \(\mathcal H\) be any nonempty collection of these
half-orders. Retain the complete simple components rooted at all roots
whose half-order belongs to \(\mathcal H\), stopping each branch at its
first repeated base. Write

* \(R_{\mathcal H}\) for the product of the retained seed roots;
* \(C_{\mathcal H}\) for the total dyadic cost of their simple rows;
* \(T_{\mathcal H}\) for their total output valuation at \(q\); and
* \(E_{\mathcal H}\) for their output to all other repeated bases.

Exact cancellation of every internal simple edge gives

\[
 A_{\mathcal H}
 =\prod_{x\text{ retained}}\left(1+\frac1x\right)
 =\frac{2^{C_{\mathcal H}}q^{T_{\mathcal H}}
             E_{\mathcal H}}{R_{\mathcal H}}.       \tag{1}
\]

The retained rows are a subset of the odd physical rows of \(N\). Their
abundance is therefore strictly below the full odd abundance, which is
\(2/(1+2^{-a})<2\). Hence

\[
 \boxed{
 R_{\mathcal H}>
 2^{C_{\mathcal H}-1}q^{T_{\mathcal H}}.
 }                                                     \tag{2}
\]

Every retained root is simple. Its incoming seed valuation is consequently
exactly one. For a fixed \(d\in\mathcal H\), the product \(R_d\) of all
retained roots of half-order \(d\) therefore divides \(2^d+1\). Thus

\[
 R_{\mathcal H}\le\prod_{d\in\mathcal H}(2^d+1).     \tag{3}
\]

Let \(r_{\mathcal H}\) be the number of retained roots. Every component
contains its root and every simple row has positive cost, so

\[
 C_{\mathcal H}\ge r_{\mathcal H}\ge|\mathcal H|.  \tag{4}
\]

Put \(\gamma=\log_2(3/2)<1\). Combining (2)--(4) gives the arbitrary
selected-layer inequality

\[
 \boxed{
 T_{\mathcal H}\log_2q+(1-\gamma)|\mathcal H|-1
 <\sum_{d\in\mathcal H}d.
 }                                                     \tag{5}
\]

In particular,

\[
 \boxed{
 T_{\mathcal H}\log_2q
 <\sum_{d\in\mathcal H}d+1.
 }                                                     \tag{6}
\]

This is a physical cut: repeated outputs are counted with valuation
multiplicity, while distinct simple seed components cannot merge.
The log-free finite-product step, conditional on the abundance and root
product bounds, is kernel-checked in
[`erdos1052-receiver-layer-cut.lean`](erdos1052-receiver-layer-cut.lean).
The companion
[`erdos1052-forest-telescoping.lean`](erdos1052-forest-telescoping.lean)
checks the finite telescoping identity and derives the receiver-power cut
from an assumed global odd-row identity and local forest factorisations.
[`erdos1052-unitary-forest-bridge.lean`](erdos1052-unitary-forest-bridge.lean)
connects that identity to a kernel-checked verbatim local restatement of
the unitary-perfect definition. The original upstream imports and the
actual forest construction remain to be integrated.

## Reciprocal mass of the charged coindices

Write \(a=2^u m\), with \(m\) odd. Every half-order above has the form

\[
 d=2^u n,\qquad n\mid m,
\]

and its odd coindex is \(k=a/d=m/n\). Let \(\mathcal K_q\) be the set
of coindices belonging to all the \(q\)-supplying layers. Taking all of
them in (5) gives

\[
 \boxed{
 \sum_{k\in\mathcal K_q}\frac1k
 >\frac{T\log_2q-1}{a}.
 }                                                     \tag{7}
\]

Thus linear funding \(T\ge\kappa a\) forces a fixed positive reciprocal
mass among the actual \(q\)-supplying seed layers:

\[
 \sum_{k\in\mathcal K_q}\frac1k
 \ge\kappa\log_2q-o(1).                              \tag{8}
\]

This conclusion has no exterior-width or supplier-height hypothesis.

## One near-top layer carries almost linear funding

For one fixed half-order \(d\), the exact-order roots satisfy the sharper
divisibility

\[
 R_d\mid\Phi_{2d}(2).                                \tag{9}
\]

Indeed \(\operatorname{ord}_z(2)=2d\), so \(z\nmid2d\) and \(z\) is a
prime divisor of the exact cyclotomic value. The roots are distinct and
occur to valuation one, so their product also divides it.

There is an absolute constant

\[
 K_2=\sum_{j\ge1}-\log_2(1-2^{-j})<3                \tag{10}
\]

such that

\[
 \log_2\Phi_s(2)\le\varphi(s)+K_2                  \tag{11}
\]

for every \(s>1\). To see this, use

\[
 \log\Phi_s(2)
 =\varphi(s)\log2+
   \sum_{j\mid s}\mu(s/j)\log(1-2^{-j})
\]

and bound every positive correction by the full convergent series in
(10). The elementary inequality
\(-\log(1-x)\le x/(1-x)\) gives
\[
 (\log 2)K_2
 \le\sum_{j\ge1}\frac1{2^j-1}
 \le1+\sum_{j\ge2}2^{1-j}=2,
\]
and hence \(K_2<3\).

Let \(T_d\) be the \(q\)-valuation emitted by all components rooted in
layer \(d\). Applying (1) to that layer gives \(q^{T_d}<R_d\), because
its total cost is at least one. Equations (9)--(11) therefore give

\[
 \boxed{
 T_d\log_2q<\varphi(2d)+K_2.
 }                                                     \tag{12}
\]

There are at most \(\tau(m)\) possible half-orders. Some layer therefore
satisfies

\[
 T_d\ge\frac{T}{\tau(m)}.                            \tag{13}
\]

Combining (12)--(13), if \(T\ge\kappa a\), gives

\[
 \varphi(2d)>
 \frac{\kappa a\log_2q}{\tau(m)}-K_2.                \tag{14}
\]

Since the standard divisor bound gives \(\tau(m)=a^{o(1)}\), this one
layer has

\[
 T_d=a^{1-o(1)},\qquad
 d=a^{1-o(1)},\qquad
 \frac ad=a^{o(1)}.                                  \tag{15}
\]

More precisely, if \(d=2^u n\) and \(k=m/n=a/d\), then

\[
 \frac a{\varphi(2d)}
 =k\frac n{\varphi(n)}.
\]

Thus (14) gives the joint coindex and smoothness restriction

\[
 \boxed{
 k\frac n{\varphi(n)}
 \le(1+o(1))\frac{\tau(m)}{\kappa\log_2q}.
 }                                                     \tag{16}
\]

The weaker elementary estimate \(\tau(m)\le2\sqrt m\) already gives a
square-root-scale half-order without invoking the maximal-order divisor
bound.

## Bounded prime support fixes a coindex carrying linear funding

Suppose in addition that

\[
 \omega(a)\le r                                      \tag{17}
\]

for one fixed integer \(r\). Put

\[
 B_0=(1-3^{-1/2})^{-1}.
\]

For every real \(K\ge1\), the reciprocal mass of all possible odd
coindices at least \(K\) satisfies

\[
\begin{aligned}
 \sum_{\substack{k\mid m\\k\ge K}}\frac1k
 &\le K^{-1/2}\sum_{k\mid m}\frac1{\sqrt k}\\
 &\le K^{-1/2}
      \prod_{p\mid m}(1-p^{-1/2})^{-1}\\
 &\le K^{-1/2}B_0^r.                                \tag{18}
\end{aligned}
\]

Assume again that \(T\ge\kappa a\). Choose a fixed integer \(K\),
depending only on \(r,\kappa,q\), such that

\[
 K^{-1/2}B_0^r<\frac{\kappa\log_2q}{2}.             \tag{19}
\]

Apply (6) only to the actual charged layers with coindex at least \(K\).
Equations (18)--(19) show that their total transfer is less than
\(\kappa a/2+O_q(1)\). Hence the finitely many layers of odd coindex
less than \(K\) carry at least \(\kappa a/2-O_q(1)\) copies of \(q\).
For all sufficiently large \(a\), one such layer carries at least

\[
 \boxed{
 T_{a/k}\ge\frac{\kappa a}{3K}
 }                                                     \tag{20}
\]

for an odd integer \(k<K\). Passing to a subsequence fixes \(k\).
Equation (12) then also gives

\[
 \varphi(2a/k)\ge
 \frac{\kappa a\log_2q}{3K}-K_2.                    \tag{21}
\]

Thus bounded \(\omega(a)\) reduces the fixed-small-receiver escape to a
single fixed-coindex, near-top seed layer carrying genuinely linear
transfer. It does not merely select a high individual supplier site.

## Why growing prime support remains a real escape

The reciprocal-mass and cyclotomic-capacity inequalities alone cannot
force a bounded coindex when \(\omega(a)\) grows. Here is an explicit
numerical layer-capacity model.

Fix \(A>1\). For large \(Y\), let

\[
 m_Y=\prod_{Y<p\le Y^A}p,
\]

where the product is over odd primes, and take \(a=m_Y\). For every
prime \(p\) in the product, choose the layer with coindex \(p\), namely

\[
 d_p=m_Y/p.
\]

All these coindices tend to infinity. Mertens' estimates give

\[
 \frac{\varphi(m_Y)}{m_Y}\longrightarrow\frac1A,
 \qquad
 \sum_{Y<p\le Y^A}\frac1{p-1}\longrightarrow\log A.
\]

Consequently

\[
 \frac1{m_Y}\sum_{Y<p\le Y^A}\varphi(d_p)
 =\frac{\varphi(m_Y)}{m_Y}
   \sum_{Y<p\le Y^A}\frac1{p-1}
 \longrightarrow\frac{\log A}{A}>0.               \tag{22}
\]

Assign the integer capacity

\[
 T_{d_p}=\left\lfloor
   \frac{\varphi(2d_p)}{2\log_2q}
 \right\rfloor.
\]

The number of selected primes is negligible compared with \(m_Y\), so
(22) gives

\[
 \frac1{m_Y}\sum_pT_{d_p}
 \longrightarrow\frac{\log A}{2A\log_2q}>0.         \tag{23}
\]

Every assigned layer stays a factor two below the cyclotomic upper
capacity (12), yet no coindex is bounded. This is an abstract capacity
ledger, not a construction of the required prime roots or of a unitary
perfect number. It proves that a further global input is required: for
example, a restriction on the growing prime support of \(a\), a
simultaneous prime-root obstruction inside the near-top layers, or a
residual closure theorem for the exported \(q\)-mass.

The result therefore sharpens the fixed-small-receiver branch of
[`erdos1052-seed-linear-scale-frontier-new.md`](erdos1052-seed-linear-scale-frontier-new.md):
arbitrary distribution over the binary forest is replaced by one nearly
top seed layer, and by one fixed-coindex layer under bounded \(\omega(a)\).
The remaining near-top layer is arithmetically permitted by all estimates
proved here.
