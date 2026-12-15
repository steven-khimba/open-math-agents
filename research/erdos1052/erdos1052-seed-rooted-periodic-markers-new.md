# Periodic inverse markers bound a seed-rooted ordinary path

This note gives an explicit version of the fixed-cofactor obstruction for one
seed-rooted ordinary prime path.  The binary expansion of the negative inverse
of the other seed cofactor makes the path's cost word periodic.  Repeating one
period too many produces a larger multiple of an earlier prime.

The result also uses a bound on the largest individual row cost.  If one full
inverse period is visible, the other seed cofactor is smaller than the power of
two given by that largest cost.  This is useful for the cost-flat paths isolated
in [`erdos1052-bounded-mean-subrun-new.md`](erdos1052-bounded-mean-subrun-new.md),
when the whole displayed path begins at a binary seed root.  An ancestry
prefix changes the modulus in the exact marker congruence.  The subsequent
internal-path argument records how periodicity can nevertheless survive;
neither result settles the unrestricted case.

## Statement and edge convention

Let

\[
 x_0=y,x_1,\ldots,x_n=z
\]

be odd primes, with \(n\ge1\), and suppose

\[
 x_i=2^{c_i}x_{i-1}-1,
 \qquad c_i\ge1 \quad(1\le i\le n).                 \tag{1}
\]

Thus the path is read **upwards** from the lower endpoint \(y\) to the
binary seed root \(z\).  The bottom edge has cost \(c_1\), the top edge has
cost \(c_n\), and

\[
 C=\sum_{i=1}^n c_i,
 \qquad T=\max_{1\le i\le n}c_i.                   \tag{2}
\]

Assume that

\[
 z\mid2^a+1,
 \qquad a\ge C,
\]

and put

\[
 K=\frac{2^a+1}{z}.
\]

This is the complete odd cofactor of this particular seed prime in the
binary seed.

In the actual binary forest, the inequality \(a\ge C\) is normally
automatic.  If the complete odd transfer is \(D>1\), then its bit length
\(b=\lceil\log_2D\rceil\) is at least two, so exact binary balance gives
\(C\le C_{\rm bin}=a+1-b\le a-1\).  When \(D=1\), this argument does not
apply and the placement of the path must be checked separately.  In
particular, if \(y\) is itself a simple forest row, its positive row cost
lies outside the edge-cost sum \(C\), again giving
\(C\le C_{\rm bin}-1=a\).

Define

\[
 h=
 \begin{cases}
  1,&K=1,\\
  \operatorname{ord}_K(2),&K>1.
 \end{cases}                                       \tag{3}
\]

Then

\[
 \boxed{C<h\,2^h y.}                                \tag{4}
\]

There is a sharper dichotomy involving the maximum cost:

\[
 \boxed{
 h>C
 \quad\text{or}\quad
 K<2^T\ \text{ and }\ a-C<T+\log_2y.
 }                                                   \tag{5}
\]

In particular (4) gives

\[
 \log_2C<h+\log_2h+\log_2y.                        \tag{6}
\]

Since \(\log_2h\le h\), one elementary consequence is

\[
 \boxed{
 h>\frac13\log_2C
 \quad\text{or}\quad
 y>C^{1/3}.
 }                                                   \tag{7}
\]

## The marker identity

Composing (1) gives

\[
 z=2^Cy-A,                                          \tag{8}
\]

where

\[
 A=1+2^{c_n}+2^{c_n+c_{n-1}}+\cdots
      +2^{c_n+c_{n-1}+\cdots+c_2}.                  \tag{9}
\]

The final sum is empty when \(n=1\).  The one-bits of \(A\) are distinct,
and their positions are

\[
 0, c_n, c_n+c_{n-1},\ldots,C-c_1.               \tag{10}
\]

In particular \(0<A<2^C\).  Reading the gaps between consecutive marker
positions from bit zero upwards, and then the final gap from the last marker
to the cutoff \(C\), gives the top-to-bottom cost word

\[
 c_n,c_{n-1},\ldots,c_1.                            \tag{11}
\]

Since \(a\ge C\), reducing \(Kz=2^a+1\) modulo \(2^C\) and using (8)
gives

\[
 \boxed{KA\equiv-1\pmod {2^C}.}                    \tag{12}
\]

Thus the lower \(C\) bits of \(A\) are exactly the lower \(C\) bits of
the 2-adic integer \(-K^{-1}\).

## Pure periodicity of the negative inverse

Suppose first that \(K>1\), and put

\[
 B=\frac{2^h-1}{K}.
\]

This is an odd integer with \(0<B<2^h\).  In the 2-adic integers,

\[
 -K^{-1}
 =\frac{B}{1-2^h}
 =B\sum_{j\ge0}2^{jh}.                              \tag{13}
\]

Hence its binary expansion is purely periodic, with the same \(h\)-bit
block \(B\) repeated from bit zero.  When \(K=1\), the same description
holds with \(h=B=1\): the negative inverse is \(-1\), whose bits are all
one.

List the one-bit positions of \(B\) as

\[
 0=p_0<p_1<\cdots<p_{w-1}<h.
\]

The circular gap block is

\[
 W=(p_1-p_0,\ldots,p_{w-1}-p_{w-2},h-p_{w-1}),      \tag{14}
\]

with \(W=(h)\) when \(w=1\).  Its entries are positive and sum to \(h\).

Write

\[
 C=qh+r,
 \qquad q\ge0,\quad 0\le r<h.                       \tag{15}
\]

Equations (10)--(13) show that the top-to-bottom gap word (11) consists
of exactly \(q\) complete copies of \(W\), followed by a possibly empty
truncation of the next copy having total cost \(r\).  The last entry of
that truncation may end before the next periodic marker; this is precisely
the bottom cost \(c_1\), so no marker at or above the cutoff \(C\) is being
assumed.

Reversing the path direction, there is therefore a bottom partial block
of total cost \(r\), followed by \(q\) consecutive copies of the fixed
block \(\operatorname{rev}(W)\).

## A repeated affine block cannot persist

If \(q=0\), equation (15) immediately gives
\(C=r<h<h\,2^hy\), so (4) already holds.  Assume below that \(q\ge1\).

Let \(u\) be the prime vertex reached from \(y\) after the bottom partial
block.  If \(r=0\), then \(u=y\).  If \(r>0\), composing that partial
block gives

\[
 u=2^r y-E
\]

for a positive integer \(E\).  In either case,

\[
 u<2^h y.                                           \tag{16}
\]

One copy of \(\operatorname{rev}(W)\) acts on an integer by an affine map

\[
 F(X)=2^hX-E_W
\]

for a positive integer \(E_W\).  Modulo the prime \(u\), this is a
permutation.  The orbit of zero under this permutation returns to zero
after some \(t\le u\) iterations.  Starting from the actual prime \(u\),
the vertex after \(t\) copies of the block is consequently divisible by
\(u\).  It is strictly larger than \(u\), so it is composite.

All displayed path vertices are prime.  Therefore the number \(q\) of
complete repeated blocks satisfies

\[
 q<t\le u,
 \qquad q\le u-1.                                  \tag{17}
\]

Using \(r\le h-1\), equations (15)--(17) give

\[
 C=qh+r
 \le h(u-1)+h-1
 =hu-1
 <h\,2^hy.
\]

This proves (4), including \(K=1\); the case \(q=0\) was disposed of
directly above.

## Seeing one period bounds the cofactor

Assume now that \(h\le C\), so \(q\ge1\).  At least one complete copy of
the circular gap block \(W\) occurs in the actual cost word.  Every entry
of \(W\) is therefore at most \(T\).  In particular its wraparound gap
satisfies

\[
 h-p_{w-1}\le T,
\]

and hence

\[
 B\ge2^{p_{w-1}}\ge2^{h-T}.
\]

It follows that

\[
 K=\frac{2^h-1}{B}<2^T.                             \tag{18}
\]

On the other hand, (8) gives \(z<2^Cy\), while \(Kz=2^a+1>2^a\).
Consequently

\[
 2^{a-C}<Ky,
\]

and (18) yields

\[
 a-C<\log_2K+\log_2y<T+\log_2y.                   \tag{19}
\]

Equations (18)--(19) prove the second branch of (5).  If \(h>C\), its
first branch holds instead.

For a binary simple forest with total dyadic cost \(C_{\rm bin}\), odd
transfer bit length \(b\), and this entire path cost \(C\), exact binary
balance gives

\[
 a+1=C_{\rm bin}+b.
\]

Thus the complementary cost and transfer budget

\[
 R=(C_{\rm bin}-C)+b=a+1-C
\]

satisfies, in the second branch of (5),

\[
 \boxed{R<1+T+\log_2y.}                             \tag{20}
\]

If a sequence of such seed-rooted paths has length \(n\to\infty\),
maximum cost \(T=o(n)\), and \(\log y=o(n)\), then either the cofactor
order \(h\) exceeds the full path cost \(C\ge n\), or

\[
 \log_2K=o(n),
 \qquad R=o(n).                                     \tag{21}
\]

This is the promised cost-flat reduction.

## Relation to the existing bounds and the internal-run barrier

The size estimate in
[`erdos1052-ordinary-path-endpoint-rigidity-new.md`](erdos1052-ordinary-path-endpoint-rigidity-new.md)
and the logarithmic complementary-budget result in
[`erdos1052-seed-pure-chain-complement-new.md`](erdos1052-seed-pure-chain-complement-new.md)
do not give (4), (5), or (18).  The fixed-anchor argument in
[`erdos1052-fixed-seed-odd-anchors.md`](erdos1052-fixed-seed-odd-anchors.md)
uses eventual periodicity qualitatively to prove finiteness.  The calculation
above extracts an explicit period bound and the maximum-cost estimate for the
cofactor.

The hypotheses are narrower than the unrestricted frontier.  The long
cost-flat subrun supplied by the bounded-mean lemma may begin below a charged
or branching row.  If an arbitrary ancestry prefix from the seed root is
compressed as

\[
 z=Pr-V,
\]

then substituting the internal path identity \(r=2^Cy-A\) changes (12) to
a congruence involving \(PA+V\).  The particular periodicity of
\(-K^{-1}\) and the bound \(K<2^T\) no longer apply directly.  A later
[internal-path extension](erdos1052-internal-periodic-markers-new.md)
divides out the dyadic part of \(P\), recovering pure periodicity with a
different odd modulus and a prefix-dependent numerator. Its order and the
prefix defect remain uncontrolled in general.

Accordingly, (4)--(21) give a new explicit obstruction for a whole
seed-rooted ordinary path.  They do not prove that the cost-flat subrun in a
general binary forest is seed-rooted, do not control an arbitrary prefix, and
do not establish the uniform binary-exponent bound.
