# Low binary cost concentrates the seed in charged factors and layers

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect, let \(F\) be its canonical simple binary forest,
stopped at repeated odd bases, and let \(D=D_0D_1\) be the complete odd
transfer to repeated bases.  Here \(D_0\) is supplied directly by
\(2^a+1\), while \(D_1\) is supplied by rows of \(F\).  Put

\[
 C=\sum_{x\in F}v_2(x+1),\qquad J=\Omega(D).
\]

This note proves that, along any sequence with

\[
 a\longrightarrow\infty,\qquad C=o(a),               \tag{1}
\]

all but \(o(a)\) bits of the binary seed lie in direct repeated factors
or in roots of components which spend repeated transfer.  Equivalently,
all but \(o(1)\) of the cyclotomic totient mass lies in at most \(J\)
charged divisor layers.

The conclusion is a necessary condition in the low-cost, giant-transfer
branch.  It does not bound \(J\), the charged roots, or the sizes of their
descendant trees, and therefore does not prove a uniform bound for \(a\).

## The uncharged seed cofactor

Partition the simple seed roots according to whether their complete
simple descendant component has nontrivial repeated output.  For a
charged component rooted at \(z\), write \(M_z>1\) for that output.  Let

\[
 U=\prod_{z\text{ uncharged}}z,qquad
 C_U=\sum_{x\text{ in uncharged components}}v_2(x+1),
\]

with an empty product equal to one.  Exact seed and transfer
factorisation gives

\[
 2^a+1
 =D_0\left(\prod_{z\text{ charged}}z\right)U,
 \qquad
 D_1=\prod_{z\text{ charged}}M_z.                    \tag{2}
\]

For one uncharged component of root \(z\), total cost \(C_z\), and
abundance \(A_z\), cancellation of every internal simple column gives

\[
 zA_z=2^{C_z}.
\]

The component is nonempty, so \(A_z>1\), and hence \(z<2^{C_z}\).
Multiplication over the uncharged components proves

\[
 \boxed{U\le2^{C_U}\le2^C,}                          \tag{3}
\]

where equality in the first inequality is possible only for the empty
collection, when both sides equal one.

Put

\[
 T=D_0\prod_{z\text{ charged}}z.
\]

Every charged component spends at least one prime-factor copy of
\(D_1\).  Therefore

\[
 \Omega(T)
 =\Omega(D_0)+\#\{z:z\text{ charged}\}
 \le \Omega(D_0)+\Omega(D_1)=J.                     \tag{4}
\]

Equations (2)--(3) also give

\[
 \log_2T
 =\log_2(2^a+1)-\log_2U
 >a-C_U.                                             \tag{5}
\]

In particular, under (1),

\[
 \boxed{T=2^{a-o(a)},\qquad \Omega(T)\le J.}         \tag{6}
\]

When \(D>1\), either \(D_0>1\) or a charged component exists, so \(T>1\).
Some prime factor \(q\) of \(T\) consequently satisfies

\[
 \boxed{\log_2q>\frac{a-C_U}{J}.}                    \tag{7}
\]

Such a \(q\) is either a repeated base supplied directly by the seed or
a simple seed root whose component supplies the repeated core.  Thus the
large factor furnished by (7) is arithmetically charged; it cannot be an
unrelated large root in a pure component.

Along a sequence satisfying (1), the exact dyadic balance makes \(D>1\)
eventually.  Indeed \(a+1=C+\lceil\log_2D\rceil\), whereas \(D=1\)
would give \(C=a+1\).

## Concentration in charged cyclotomic layers

Write

\[
 a=2^u m,\qquad m\text{ odd},
\]

and use the standard positive cyclotomic layers

\[
 F_d=\Phi_{2^{u+1}d}(2),\qquad d\mid m,
 \qquad 2^a+1=\prod_{d\mid m}F_d.                    \tag{8}
\]

Let \(D_d\) be the complete transfer charged to layer \(d\): it contains
the direct repeated factors occurring in \(F_d\), with multiplicity, and
the repeated output from the simple descendant components rooted in that
layer.  Thus

\[
 D=\prod_{d\mid m}D_d.
\]

Call \(d\) charged when \(D_d>1\), and put

\[
 \mathcal H=\{d\mid m:D_d>1\}.
\]

Since every nontrivial odd \(D_d\) consumes at least one prime-factor
copy,

\[
 \boxed{|\mathcal H|\le J.}                          \tag{9}
\]

Cyclotomic values at different indices need not be coprime.  This causes
no gap in the uncharged-layer argument.  If a prime occurring in an
uncharged \(F_d\) also occurred in another layer, or occurred to exponent
greater than one in \(F_d\), its total seed valuation would be at least
two.  It would then be a repeated base, and its occurrence in \(F_d\)
would be a direct repeated factor counted in \(D_d\), contrary to
\(D_d=1\).  Hence every prime factor of an uncharged \(F_d\) occurs
exactly once in the whole seed and is a simple seed root.  If the
descendant component of any such root had repeated output, that output
would likewise occur in \(D_d\).  Thus all of those components are
uncharged, and

\[
 \boxed{\prod_{d\notin\mathcal H}F_d\mid U.}         \tag{10}
\]

There is an absolute constant \(A>0\), independent of \(u,d\), such
that

\[
 \left|\log_2F_d-2^u\varphi(d)\right|\le A.          \tag{11}
\]

Indeed the Möbius product for \(\Phi_n(2)\) gives its main term
\(\varphi(n)=2^u\varphi(d)\); the absolute error is bounded by the
convergent series
\(\sum_{j\ge1}|\log_2(1-2^{-j})|\).  This also makes explicit that the
error in (11) is uniform as the layer index varies.

Combining (3), (10), and the lower side of (11) gives

\[
 2^u\sum_{d\notin\mathcal H}\varphi(d)
 \le C_U+A\tau(m)
 \le C+A\tau(m).                                     \tag{12}
\]

The elementary divisor pairing bound \(\tau(m)\le2\sqrt m\le2\sqrt a\)
shows that \(\tau(m)=o(a)\).  Dividing (12) by
\(a=2^um\), and using (1), proves

\[
 \boxed{
  \frac1m\sum_{d\notin\mathcal H}\varphi(d)=o(1),
  \qquad
  \frac1m\sum_{d\in\mathcal H}\varphi(d)=1-o(1).
 }                                                     \tag{13}
\]

The second assertion uses the exact identity
\(\sum_{d\mid m}\varphi(d)=m\).

For divisors \(d\mid m\), one has \(\varphi(d)\le\varphi(m)\): this
follows prime by prime because \(\varphi(p^j)\) is nondecreasing in
\(j\).  Equations (9) and (13) therefore imply the numerical necessary
condition

\[
 \boxed{
  J\frac{\varphi(m)}m\ge1-o(1).
 }                                                     \tag{14}
\]

This estimate is useful only when \(J\) is small; for growing \(J\) it
may be weak.  Its stronger content is the layer statement (13): at most
\(J\) divisor indices must carry asymptotically all of the totient mass.

## The one-transfer-unit case

Suppose in addition that \(J=1\) along the sequence.  Equation (13)
shows that the unique charged index \(d_*\) satisfies

\[
 \frac{\varphi(d_*)}{m}\longrightarrow1.             \tag{15}
\]

For odd \(m>1\), every proper divisor is at most \(m/3\).  Hence
\(d_*<m\) would give
\(\varphi(d_*)/m\le d_*/m\le1/3\), contradicting (15).  Therefore

\[
 \boxed{d_*=m\quad\text{eventually}.}                \tag{16}
\]

There is a separate, previously established multiplicity budget in
[`erdos1052-charged-layer-determination.md`](erdos1052-charged-layer-determination.md):
under the same nonempty repeated-core hypotheses, its pure-layer analysis
proves

\[
 \Omega(m)\le\Omega(D)=J.                             \tag{17}
\]

Invoking that result, rather than treating it as a consequence of the
present mass argument, the case \(J=1\) has

\[
 m=1\quad\text{or}\quad m=\ell
\]

for one odd prime \(\ell\). Along the subsequence where \(m=\ell>1\),
(15) becomes \(1-1/\ell\to1\), so \(\ell\to\infty\). Thus a one-transfer-unit,
low-cost escape can only have

\[
 a=2^u\quad\text{or}\quad a=2^u\ell
\]

with a moving odd prime \(\ell\), and only its top divisor layer is
charged eventually.

## What remains open

Neither (6) nor (13) is a contradiction.  A bounded number of moving
charged seed factors can carry almost all of \(2^a+1\), while their
uncharged cofactor has logarithm \(o(a)\).  The nearly-prime seed theorem
applies when that cofactor has polylogarithmic logarithmic height, but
the hypothesis \(C=o(a)\) permits a much larger cofactor.

Likewise, (13) allows a single moving top layer to carry almost all
totient mass, as happens when the odd part of \(a\) is a large prime.
Closing the branch therefore requires an obstruction to a moving charged
top layer, or a seed-factor theorem uniform for complementary cofactors
of size \(2^{o(a)}\).  Total abundance and the exact binary ledger alone
do not provide either bound.
