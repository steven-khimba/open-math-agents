# A cost-flat internal path has a light immediate parent or a long phase

This note sharpens the internal periodic-marker argument by using the exact
seed identity. It forces the prefix numerator to be coprime to the marker
modulus. If the marker period fits inside the internal path, the row
immediately above the path has total multiplier less than twice the path's
largest dyadic multiplier.

For a maximal ordinary path, that immediate parent is exceptional. The
result therefore localises the short-period alternative to an exceptional
row with small total sibling and repeated output. It does not control higher
prefix rows, and the marker order may still exceed the whole path.

## Setup and coprimality of the marker modulus

Use the notation of
[`erdos1052-internal-periodic-markers-new.md`](erdos1052-internal-periodic-markers-new.md).
Thus

\[
 x_0=y,x_1,\ldots,x_n=r,
 \qquad
 x_i=2^{c_i}x_{i-1}-1,
 \qquad
 C=\sum_{i=1}^n c_i,
 \qquad
 T=\max_i c_i,                                      \tag{1}
\]

is a nonempty internal ordinary prime path. Its seed root \(z\) and its
ancestry prefix satisfy

\[
 z=2^sLr-V,
 \qquad L\text{ odd},
 \qquad 0\le V<2^sL,
 \qquad
 K=\frac{2^a+1}{z}.                                 \tag{2}
\]

The exact marker calculation gives

\[
 Q A\equiv-W\pmod {2^C},
 \qquad
 Q=KL,
 \qquad
 W=\frac{1+KV}{2^s},                                \tag{3}
\]

where \(A\) is the reverse-cost marker integer and \(W\) is an odd
integer satisfying \(1\le W\le Q\).

The full seed equation is

\[
 K(2^sLr-V)=2^a+1.
\]

Substituting the definitions of \(Q\) and \(W\), then dividing by
\(2^s\), gives the exact identity

\[
 Qr-W=2^{a-s}.                                      \tag{4}
\]

Both \(Q\) and \(W\) are odd. Consequently every common divisor of
\(Q\) and \(W\) divides the power of two in (4), so

\[
 \gcd(W,Q)=1,
 \qquad
 \gcd(W,L)=1.                                      \tag{5}
\]

Thus there is no nontrivial cancellation of the marker modulus. Put

\[
 h=
 \begin{cases}
 1,&Q=1,\\
 \operatorname{ord}_{Q}(2),&Q>1.
 \end{cases}                                       \tag{6}
\]

Since \(1\le W\le Q\), and \(W\) and \(Q\) are coprime odd integers,

\[
 -\frac{W}{Q}
 =\frac{W(2^h-1)/Q}{1-2^h}                         \tag{7}
\]

has a purely periodic 2-adic expansion with period \(h\). The full
periodic-marker proof therefore applies directly to \((Q,W,h)\). In
particular,

\[
 \boxed{C<h2^hy}                                    \tag{8}
\]

and, if \(h\le C\),

\[
 \boxed{
  \frac QW<2^T,
  \qquad
  \frac WQ>2^{-T}.
 }                                                   \tag{9}
\]

## Expanding the prefix from the path upwards

Assume the ancestry prefix is nonempty. Enumerate its rows from the path
top \(r\) upwards to the seed root:

\[
 u_0=r,
 \qquad
 u_i=m_i u_{i-1}-1\quad(1\le i\le t),
 \qquad
 u_t=z,                                             \tag{10}
\]

where every complete path multiplier \(m_i\) is an even integer at
least two. It contains the dyadic row multiplier and all odd output at
that row other than the selected child. Then

\[
 P_0=2^sL=\prod_{i=1}^t m_i.                        \tag{11}
\]

Direct composition of (10) gives

\[
 \frac{V}{P_0}
 =\sum_{j=1}^t\frac1{m_1m_2\cdots m_j}.             \tag{12}
\]

Combining this with the exact phase identity

\[
 \frac WQ=\frac{V}{P_0}+\frac1{KP_0}               \tag{13}
\]

and \(m_i\ge2\) gives the finite geometric bound

\[
\begin{aligned}
 \frac WQ
 &\le \frac1{m_1}\sum_{j=0}^{t-1}2^{-j}
       +\frac1{m_1 2^{t-1}}\\
 &=\frac2{m_1}.                                     \tag{14}
\end{aligned}
\]

The final term includes the worst case \(K=1\). Thus no unrecorded
lower bound on the seed cofactor is being used.

If the marker period satisfies \(h\le C\), equations
(9) and (14) imply

\[
 2^{-T}<\frac WQ\le\frac2{m_1},
\]

and hence the strict bound

\[
 \boxed{m_1<2^{T+1}.}                               \tag{15}
\]

The multiplier \(m_1\) belongs to the row immediately above \(r\), not
in general to the seed root. This orientation is essential: the first
term \(1/m_1\) in (12) can already account for all of the phase mass, so
(14) gives no corresponding bound on \(m_2,m_3,\ldots\).

## Consequences for an exceptional parent

Write the immediate-parent row equation as

\[
 u_1+1=m_1r,
 \qquad
 m_1=2^cB,                                         \tag{16}
\]

where \(c=v_2(u_1+1)\ge1\) and \(B\) is the complete odd output other
than the selected simple child \(r\), with valuation multiplicity. From
(15),

\[
 \boxed{
  c\le T,
  \qquad
  c+\log_2B<T+1,
  \qquad
  B<2^{T+1-c}.
 }                                                   \tag{17}
\]

If a repeated prime \(q\) receives \(e\) copies at this row, then
\(q^e\mid B\), so the short-period branch forces

\[
 \boxed{e\log_2q<T.}                               \tag{18}
\]

Equivalently, a payment satisfying \(e\log_2q\ge T\) immediately above
the path forces the other branch

\[
 \boxed{h>C.}                                      \tag{19}
\]

If the displayed ordinary path is maximal upwards and is not itself
seed-rooted, \(u_1\) is nonordinary. It may branch, pay repeated bases,
or have higher dyadic cost, but (17) bounds all of those contributions
together whenever \(h\le C\).

There is also a size formulation. The recurrence in (1) gives

\[
 r>2^n.
\]

If \(n\to\infty\) and \(T=o(n)\), equation (15) yields

\[
 \log m_1=o(n)=o(\log r).
\]

Since \(u_1+1=m_1r\), the selected child then carries asymptotically all
of its immediate parent's logarithmic size:

\[
 \boxed{\frac{\log r}{\log u_1}\longrightarrow1.}  \tag{20}
\]

This conclusion concerns the exceptional parent directly above the
path. It is not a statement that \(r\) carries almost all of the seed
root \(z\) when the prefix has more than one row.

## Check on Wall's unitary perfect number

For the internal path \(11\longrightarrow3\) in Wall's known unitary
perfect number, the immediate parent is 109 and

\[
 109+1=10\cdot11.
\]

Thus \(m_1=10\), while the internal maximum cost is \(T=2\). The short-
period conclusion would require \(m_1<2^{T+1}=8\), which fails. Here

\[
 Qr-W=12025\cdot11-1203=131072=2^{17},
\]

so \(\gcd(1203,12025)=1\), and the marker period is
\(h=\operatorname{ord}_{12025}(2)=180>C=2\), exactly as (19) predicts.

## Scope

The result replaces a vague "visible prefix defect" with a concrete
local alternative:

\[
 \boxed{
 h>C
 \quad\text{or}\quad
 m_1<2^{T+1}.
 }                                                   \tag{21}
\]

For the cost-flat paths obtained from the bounded-mean subrun theorem,
\(T=o(n)\). Thus either the prefix modulus has order exceeding
the full path cost, or the immediate exceptional parent has only
\(2^{o(n)}\) total multiplier and off-path output.

Neither alternative is presently impossible. The modulus still
contains the full seed cofactor \(K\), and its order can grow with the
binary exponent. In the short-period branch, one light exceptional row
may sit above an otherwise arbitrarily long prime path. Higher ancestry
rows are not controlled by (14). A global proof still needs to bound the
marker order, propagate the light-parent constraint through additional
exceptional rows, or couple the parent output to the residual abundance
and transfer columns.
