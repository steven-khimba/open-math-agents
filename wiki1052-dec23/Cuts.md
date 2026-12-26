# Erdős 1052 · determinant-free source cuts

## Result

There is a useful support-free form of the effective-abc cut argument.  Let

\[
 n=2^a\prod_{p\in P}p^{e_p},\qquad X_p=p^{e_p},
\]

be unitary perfect.  For odd primes \(p,q\in P\), put

\[
 m_{pq}=v_q(X_p+1),\qquad c_q=v_q(2^a+1),
 \qquad s_p=v_2(X_p+1).
\]

Take a set \(S\subseteq P\) with **no odd input from its complement**:

\[
 m_{pq}=0\quad(p\notin S, q\in S).                         \tag{1}
\]

This includes every union of source strongly connected components of the
odd supplier graph.  It can have arbitrarily many vertices and arbitrarily
large physical determinant.

Factor only the primes in \(S\):

\[
 2^a+1=C\prod_{q\in S}q^{c_q},
 \qquad
 X_p+1=2^{s_p}D_p\prod_{q\in S}q^{m_{pq}}\quad(p\in S),       \tag{2}
\]

where every \(D_p\) is odd.  The unitary product identity and (1) give the
column identities

\[
 c_q+\sum_{p\in S}m_{pq}=e_q.                                \tag{3}
\]

Multiplying (2) once, with no determinant clearing, and using (3) gives

\[
 \frac{B}{A}
  =\left(1+2^{-a}\right)\prod_{p\in S}\left(1+X_p^{-1}\right),
 \quad
 A=2^a,
 \quad
 B=C\,2^{\sum_{p\in S}s_p}\prod_{p\in S}D_p.                 \tag{4}
\]

In particular \(A<B\).  Put

\[
 y=\min\bigl(a\log2,\ \min_{p\in S}\log X_p\bigr),
 \qquad N=|S|+1,
 \qquad R=\operatorname{rad}\left(2C\prod_{p\in S}D_p\right).
\]

Then

\[
 0<\log(B/A)\le Ne^{-y},\qquad
 \log\frac{B}{B-A}\ge y-\log N.                              \tag{5}
\]

Let \(Z(\eta)\) be the height threshold in OpenAI's effective radical
inequality, for \(0<\eta<1/2\).  With
\(g=\gcd(A,B)\), either

\[
 y-\log N<Z(\eta),                                            \tag{6}
\]

or

\[
 y-\log N
   <\log R+\eta\bigl(a\log2+Ne^{-y}\bigr).                   \tag{7}
\]

This has no determinant, exponent-product or support factor in the
coefficient of \(a\).  Also \(N\le a+2\), because each odd row costs at least
one factor of 2 and the total odd-row cost is \(a+1\).

Equation (7) is the advance over the cut in
[`uniform1052/README.md`](../uniform1052/README.md).  The earlier cut works
for arbitrary incoming edges but clears a determinant \(L\), producing the
term \(\eta L a\log2\).  A source cut has \(L=1\), however large the component
is.

## Proof of the radical inequality

The first inequality in (5) follows from

\[
 \log(1+t)\le t
\]

applied to (4).  It implies

\[
 B-A\le BNe^{-y}.
\]

If \(\log(B/g)<Z(\eta)\), then \((B-A)/g\) is a positive integer and

\[
 \frac{B}{B-A}\le\frac Bg<e^{Z(\eta)},
\]

which gives (6).  Otherwise apply the effective radical inequality to

\[
 \frac Ag+\frac{B-A}{g}=\frac Bg.
\]

Every prime in \(AB\) belongs to \(R\), while the remaining radical is at
most \((B-A)/g\).  Therefore

\[
 (1-\eta)\log(B/g)
 <\log R+\log((B-A)/g).
\]

After subtracting the second logarithm,

\[
 \log\frac{B}{B-A}<\log R+\eta\log(B/g).
\]

Finally (4) gives

\[
 \log(B/g)\le\log B\le a\log2+Ne^{-y}.
\]

Together with (5), this proves (7).

## Why full-support cancellation cannot solve the problem

This also identifies a precise failure mode in the previous approach.  Let

\[
 T=\operatorname{diag}(e_q)-(m_{pq})_{p,q\in P}
\]

be the complete odd physical matrix.  Column balance says

\[
 \mathbf1^{\mathsf T}T=c^{\mathsf T}.                         \tag{8}
\]

If \(L=\det T\), the coefficients used in the determinant-cleared
cancellation are

\[
 h^{\mathsf T}=L c^{\mathsf T}T^{-1}=L\mathbf1^{\mathsf T}.   \tag{9}
\]

Thus clearing the whole support simply raises every odd row, and the binary
row, to the same power \(L\).  It is exactly the original unitary product
identity raised to \(L\).  After removing the common gcd, the proposed abc
equation is

\[
 1+(2^L-1)=2^L.                                                \tag{10}
\]

It contains no information about \(a\).  Increasing the cancellation set
all the way to the full support therefore destroys the desired radical
saving.  The useful information is necessarily on a proper boundary.

More generally, for a set \(S\) that has an outside-input row vector \(u\),
column balance gives

\[
 \mathbf1^{\mathsf T}T_S=c_S^{\mathsf T}+u^{\mathsf T},
 \qquad
 c_S^{\mathsf T}T_S^{-1}
   =\mathbf1^{\mathsf T}-u^{\mathsf T}T_S^{-1}.                \tag{11}
\]

This explains the determinant coefficients.  Their departure from one is
exactly the propagated outside input.  The determinant is absent precisely
when \(u=0\).

## Consequence and remaining obstruction

For any fixed \(\delta>0\), (7) rules out a sequence of source cuts satisfying

\[
 \log R\le(1-\delta)y,
 \qquad
 a\log2=O(y),
 \qquad
 y\longrightarrow\infty.                                    \tag{12}
\]

Choose a fixed \(\eta>0\) smaller than the implied margin in (12).  Since
\(\log N=O(\log a)=o(y)\), equations (6) and (7) both fail for large \(y\).
The same conclusion holds with explicit bounds by retaining
\(Z(\eta)\).

Hence every escaping source component must exhibit at least one of the
following.

1. It contains a row whose logarithmic height is small compared with \(a\).
2. Its boundary radical has logarithmic size almost as large as its smallest
   row.
3. Its smallest row is \(o(a)\), so the binary-height term in effective abc
   dominates the estimate.

The second alternative is where the shared-supplier estimates in
[`uniform1052/SupplierProduct.md`](../uniform1052/SupplierProduct.md) can enter.
They limit how often many components can realise a radical-rich boundary
using the same suppliers.  I do not have the final summation that converts
those product bounds into an absolute bound on \(a\).  A prime on a boundary
can be reused by several source cuts, and simply adding (7) counts its
logarithm several times.  This boundary-reuse issue is the exact remaining
gap in this approach.

## Verification status

The argument above is a paper derivation from the unitary product identity
and the stated effective radical theorem.  The matrix equalities (8)–(11)
are exact.  A separate exact-integer replay factored the five known examples,
formed their odd supplier graphs, found every source component and checked
(1)–(4).  The nontrivial source-cut ratios included

| \(n\) | source component | \(B/A\) |
|---:|---:|---:|
| 60 | \(\{5\}\) | \(3/2\) |
| 87360 | \(\{5\}\) | \(39/32\) |
| 87360 | \(\{13\}\) | \(35/32\) |
| 146361946186458562560000 | \(\{13\}\) | \(141155/131072\) |
| 146361946186458562560000 | \(\{37\}\) | \(134615/131072\) |
| 146361946186458562560000 | \(\{109\}\) | \(132275/131072\) |

These are checks of the cancellation identity, not of the asymptotic
conclusion.  No search enters the proof.  The OpenAI effective-abc dependency
was inspected in the existing research, but it was not rebuilt in this pass.
This note does not prove Erdős 1052.

## Local version for arbitrary exterior inputs

One can dispense with the single-source assumption by using the actual
incoming integer I as denominator. For a nonempty odd subset S let I be
the product of all copies entering S from outside, including the binary
row. Let O be the product of all odd copies leaving S, and c the sum of
the binary costs inside S. Internal cancellation gives

    2^c O / I = ∏_{p in S}(1+1/X_p) < 2.

Thus with y the minimum ln X_p in S, N = |S| and R = rad(2IO), the same
two-case argument gives either y−ln N < Z(η) or

    y − ln N < ln R + η(ln I + N exp(−y)).

This works for all S, at the price of retaining the incoming radical.
For an especially useful variant suppose every exterior supplier belongs
to a chosen set J disjoint from S. Set C = ∏_{j in J}(X_j+1) / I,
an integer by the supplier identity. Multiplying in these rows replaces
the denominator by ∏ X_j and numerator by C·2^c O. Use the same estimate
with y and N over the enlarged set, ln I replaced by ∑_{j in J} ln X_j,
and R replaced by rad(2CO ∏_{j in J} j). In particular a single exterior
source suffices regardless of its exponent. If 2 belongs to J the enlarged
product may equal two, which still permits the logarithmic estimate.

The arbitrary-input identity is also the starting point for the
[component estimate](Height.md), which handles radical reuse across
successive cuts within a single component by counting first appearances.
