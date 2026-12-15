# A linear fixed-base exponent exports almost all mass to high physical rows

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect. Fix an odd prime \(q\), a constant \(\kappa>0\), and
suppose along a sequence with \(a\to\infty\) that \(q\) is a repeated
base and

\[
 e:=e_q\ge \kappa a.                                  \tag{1}
\]

For every odd prime \(r\mid q^e+1\), let

\[
 x_r:=r^{e_r}
\]

be its actual physical recipient row in \(N\). Exact receiving-column
balance gives

\[
 v_r(q^e+1)\le e_r.                                   \tag{2}
\]

Fix \(0<\theta<1\) and put

\[
 X=a^{2-\theta}.
\]

Then, uniformly subject to (1),

\[
 \boxed{
 \sum_{\substack{r\mid q^e+1\\x_r>X}}
   v_r(q^e+1)\log_2r
   =(1-o_{q,\kappa,\theta}(1))e\log_2q.
 }                                                     \tag{3}
\]

Thus nearly the entire odd successor of \(q^e\), with valuation
multiplicity, enters recipient **physical rows** above every fixed
almost-quadratic cutoff. This has no repeated-recipient-share hypothesis.
It strengthens the separation in
[`erdos1052-abundance-core-separation-new.md`](erdos1052-abundance-core-separation-new.md):
the high recipient population has vanishing total abundance even when
repeated recipients absorb most of the successor.

## Repeated low rows have small recipient bases

If \(x_r\le X\) and \(r\) is repeated, then \(e_r\ge2\), so

\[
 r\le \sqrt X=a^{1-\theta/2}.                         \tag{4}
\]

The raw-layer estimate in
[`erdos1052-large-order-rank-escape.md`](erdos1052-large-order-rank-escape.md#most-of-one-large-exponents-successor-is-at-large-orders)
states, for every \(Y\ge2\), that

\[
 \sum_{\substack{r\le Y\\r\text{ odd prime}}}
 v_r(q^e+1)\log r
 \ll_q \log e+Y\tau(e).                              \tag{5}
\]

Take \(Y=\sqrt X\). The elementary divisor bound, used with the fixed
exponent \(\theta/4\), gives

\[
 \tau(e)\ll_\theta e^{\theta/4}.
\]

Since \(e\ge\kappa a\),

\[
 \frac{\sqrt X\,\tau(e)}e
 \ll_{\kappa,\theta}
 a^{1-\theta/2}e^{-1+\theta/4}
 \ll_{\kappa,\theta}a^{-\theta/4}=o(1).              \tag{6}
\]

Also \(\log e/e=o(1)\), uniformly for \(e\ge\kappa a\). Equations
(4)--(6) show that every repeated low physical recipient, together with
all simple recipients whose bases are at most \(\sqrt X\), carries only
\(o(e)\) logarithmic mass.

## Simple recipients between the two cutoffs

It remains to bound simple recipient primes

\[
 \sqrt X<r\le X.                                      \tag{7}
\]

Write \(e=2^s m\), with \(m\) odd. The eligible raw-layer orders are

\[
 \mathcal H(e)=\{2^{s+1}d:d\mid m\}.                 \tag{8}
\]

The total weight of imprimitive raw-layer occurrences is at most
\(\log e\), hence is \(o(e)\). A primitive simple recipient has
valuation one by its total receiving capacity, and it has a unique exact
order in (8).

We use two exponent ranges.

### Moderate exponent

Suppose

\[
 e\le a(\log a)^2.                                    \tag{9}
\]

The standard divisor estimate is then uniform in the form

\[
 \tau(e)=a^{o(1)}.                                    \tag{10}
\]

Put

\[
 H=a^{1-\theta/3}.
\]

For fixed \(q\), the cyclotomic estimate

\[
 \log_2\Phi_h(q)\le\varphi(h)\log_2q+K_q
\]

shows that all eligible layers of order at most \(H\) have total mass

\[
 \le \tau(e)(H\log_2q+K_q)
 =a^{1-\theta/3+o(1)}=o(a).                           \tag{11}
\]

For an exact order \(h>H\), every primitive recipient satisfies
\(h\mid r-1\). There are at most \(X/h\le X/H\) integer slots
\(r=1+jh\) up to \(X\), before imposing primality. Exact order assigns
each primitive recipient to only one layer, so their number is at most

\[
 \tau(e)\frac XH
 =a^{1-2\theta/3+o(1)}
 =o\!\left(\frac a{\log a}\right).                   \tag{12}
\]

Each simple recipient in (12) has weight at most \(\log_2X=O(\log a)\).
Equations (11)--(12) therefore bound all simple primitive mass at or below
\(X\) by \(o(a)=o(e)\).

### Large exponent

Suppose instead that

\[
 e>a(\log a)^2.                                      \tag{13}
\]

The global dyadic balance permits at most \(a+1\) odd physical rows, so
there are at most \(a+1\) simple recipients in the entire number. Hence
the simple mass at bases at most \(X\) is bounded directly by

\[
 (a+1)\log_2X=O_\theta(a\log a)=o(e).                \tag{14}
\]

This estimate includes primitive and imprimitive occurrences; a simple
column has total incoming valuation one.

## Completion of the mass estimate

The dyadic valuation of \(q^e+1\) is bounded in terms of the fixed base
\(q\): it is one when \(e\) is even and is \(v_2(q+1)\) when \(e\) is
odd. Therefore the total odd logarithmic mass is

\[
 \sum_{r\mid q^e+1}v_r(q^e+1)\log_2r
 =e\log_2q+O_q(1).                                   \tag{15}
\]

Equations (6), (11)--(14), and the \(O(\log e)\) imprimitive allowance
show that recipient rows at or below \(X\) carry only \(o(e)\) of (15).
This proves (3).

## Vanishing abundance and exact column consequences

Let \(J\) be the set of high recipient rows counted in (3). Since every
odd row costs at least one dyadic unit, \(|J|\le a+1\). Consequently

\[
 \log A_J
 =\sum_{x\in J}\log\left(1+\frac1x\right)
 \le\frac{a+1}{a^{2-\theta}}
 =O(a^{\theta-1})=o(1).                              \tag{16}
\]

The base \(q\) is not one of its own recipients. Let \(I_J,O_J,C_J\)
be the exterior odd input, exterior odd output, and dyadic cost of this
set of actual rows. The direct payment product from \(q^e+1\) divides
\(I_J\), even if rows of \(J\) also supply one another. Hence (3) and
the exact cut identity

\[
 I_J A_J=2^{C_J}O_J
\]

give

\[
 \boxed{
 C_J+\log_2O_J\ge(1-o(1))e\log_2q.
 }                                                     \tag{17}
\]

Thus these abundance-negligible high recipient rows must spend essentially
all of their linear incoming mass either on dyadic cost or on odd
re-export. In particular at least one of the two terms in (17) is
\((1-o(1))e\log_2q/2\).

There is also a sharp global-budget form. Since \(C_J\le a+1\) and
\(\log_2A_J=o(1)\),

\[
 \boxed{
 \log_2O_J
 \ge(1-o(1))e\log_2q-(a+1).
 }                                                     \tag{18}
\]

Thus if \(e\log_2q\ge(1+\delta)a\) for a fixed \(\delta>0\), the
exterior odd output from \(J\) has \(\Omega_\delta(a)\) log mass. If
\(e/a\to\infty\), the guaranteed lower bound becomes

\[
 \log_2O_J\ge(1-o(1))e\log_2q.
\]

Other exterior suppliers of the rows in \(J\) can make their total output
larger, so no matching upper bound is asserted. This output may go to
simple or repeated rows and need not enter the low abundance core.

If \(e\) is even, every odd prime divisor \(r\mid q^e+1\) satisfies
\(r\equiv1\pmod4\), because \(-1\) is a square modulo \(r\). Therefore

\[
 v_2(r^{e_r}+1)=1
\]

for every recipient physical row, simple or repeated. In this case
\(C_J=|J|\), so (17) says that either there are \(\Omega(a)\) distinct
high recipient rows or their odd re-export has \(\Omega(a)\) logarithmic
mass.

In fact the even-exponent conclusion is stronger. Put

\[
 Y=a^{1-\theta/2}=\sqrt X
\]

and retain only those recipient rows with both \(x_r>X\) and \(r>Y\);
call this smaller set \(J^+\). Equations (5)--(6) show that deleting all
recipients with \(r\le Y\) removes only \(o(e)\) mass. Combining this
with (3), the direct payment into \(J^+\) still has weight

\[
 (1-o(1))e\log_2q.                                   \tag{19}
\]

Distinct bases in \(J^+\) satisfy

\[
 |J^+|\log_2Y
 \le\sum_{r\in J^+}\log_2r
 \le\log_2(q^e+1),
\]

and hence

\[
 |J^+|=O_{q,\theta}\!\left(\frac e{\log a}\right)=o(e). \tag{20}
\]

When \(e\) is even every row in \(J^+\) costs one, so
\(C_{J^+}=|J^+|=o(e)\). Applying the exact cut to \(J^+\) gives the
one-step re-export bound

\[
 \boxed{
 \log_2O_{J^+}\ge(1-o(1))e\log_2q.
 }                                                     \tag{21}
\]

Thus almost all source mass must be re-exported after one high-recipient
step; the high-dyadic-cost branch is not available. Multiplicity at
repeated recipients causes no problem: it is retained in (19), while
(20) counts only distinct actual bases.

There is a useful funded refinement. Suppose the binary origin and its
simple forest supply \(T\) of the \(e\) copies in the receiving column at
\(q\), and assume \(T\ge\rho e\) for a fixed \(\rho>0\). A direct
binary contribution comes from outside \(J^+\). A simple binary-forest
supplier is also outside \(J^+\): its unique incoming unit is already
supplied by the binary forest, whereas membership in \(J^+\) would give
it another input from \(q^e+1\). All other suppliers together, including
the rows in \(J^+\), can return at most
\(e-T\) copies of \(q\). Subtracting this possible return from (21)
shows that the output to bases other than \(q\) satisfies

\[
 \boxed{
 \log_2O_{J^+\to\ne q}
 \ge(T-o(e))\log_2q
 =(1-o(1))T\log_2q.
 }                                                     \tag{22}
\]

The fixed-ratio hypothesis is essential for the final relative form. It
holds, for example, when \(T\ge\kappa_0a\) and \(e=O(a)\).

For a finite check, Wall's known unitary perfect number has \(a=18\),
\(q=5\), \(e=4\), and binary transfer \(T=3\) at 5. Its successor is
\(5^4+1=2\cdot313\). Taking \(\theta=1/2\), the simple recipient 313
lies above \(X=18^{3/2}\), and its odd successor output is 157. Thus
\(157>5^3\), consistent with the non-\(q\) re-export bound. This is
one finite example, not evidence for the asymptotic conclusion.

## A threshold-closure consequence for a funded receiver

Suppose additionally that the binary origin and its simple binary forest
supply \(T\ge\kappa_0a\) copies of \(q\), as in a saturated binary
funded layer. Let \(H_q\) consist of \(q^e\) and every row above \(X\)
reachable from it by a directed path which stays above \(X\). A direct
contribution from \(2^a+1\) is exterior because the binary origin is not
an odd physical row. Every simple binary supplier is also outside
\(H_q\): its unique receiving edge lies in the binary forest, so it
cannot also be reached from \(q^e\). Thus \(q^T\) divides the exterior
input of \(H_q\).

By construction, every odd output from \(H_q\) to its complement enters a
physical row at most \(X\). If \(C_H\) is the high closure's dyadic cost
and \(O_{H\to\mathrm{low}}\) its odd output, exact cancellation gives

\[
 C_H+\log_2O_{H\to\mathrm{low}}
 \ge T\log_2q.                                       \tag{23}
\]

Consequently either

\[
 C_H\ge\frac{T\log_2q}{2},                           \tag{24}
\]

so this high closure consumes a linear share of the global dyadic budget,
or

\[
 \log_2O_{H\to\mathrm{low}}
 \ge\frac{T\log_2q}{2}.                              \tag{25}
\]

Every low physical row has receiving capacity at most
\(\log_2X=(2-\theta)\log_2a\). Hence (25) forces at least

\[
 \frac{T\log_2q}{2(2-\theta)\log_2a}
 =\Omega_{q,\kappa_0,\theta}\!\left(\frac a{\log a}\right) \tag{26}
\]

distinct low physical rows to receive directly from the high closure.
This is a genuine cross-cut restriction: a linearly funded fixed receiver
forces either linear high-row dyadic cost or almost-linearly many low-row
recipient columns. It does not say that the rows in (26) are exactly the
minimal set carrying most of the low abundance.

## What this does not prove

The conclusion is not a contradiction. A high row can re-export almost
all of what it receives while contributing almost nothing to abundance.
The exact finite fragment
[`erdos1052-large-recipient-descendant-gap-new.md`](erdos1052-large-recipient-descendant-gap-new.md)
exhibits this behaviour: for

\[
 q=3,\qquad e=16,\qquad r=21\,523\,361,
\]

one has \(3^{16}+1=2r\), while \(r+1\) has substantial odd output and
its selected simple descendant closure has abundance about
\(1.23446\), despite the root abundance being \(1+1/r\). This is a
finite partial ledger, not a unitary-perfect number.

Repeated high recipients can likewise absorb several valuation copies and
participate in reciprocal or longer circulation. Equations (17)--(26)
force where the mass or cost must go, but they do not bound an iterated
high re-export, exclude one giant recipient, or close all successor rows.
The new point is specifically that linear repeated absorption can no
longer remain below the almost-quadratic **physical-row** cutoff.
