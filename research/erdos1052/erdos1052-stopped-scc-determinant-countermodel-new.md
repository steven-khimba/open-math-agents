# Compressed stopped-cut data do not bound the SCC determinant

The actual stopped-closure theorem now proves, without a forest or
acyclicity assumption, that complete high binary funding fits into the
exterior input and that exterior output fits into the low repeated
capacity. It is natural to combine that cut with the determinant of a
terminal repeated strongly connected component.

The numerical output of that cut, combined with the determinant identities,
does not by itself bound the determinant. Already at the fixed binary
exponent \(a=6\), there are abstract two-vertex ledgers with:

* the exact binary row and simple binary forest;
* the exact complete binary transfer \(D=39\);
* no low repeated output;
* exact stopped-closure cost saturation;
* a single strongly connected terminal repeated component;
* positive group abundances whose product is the exact residual target; and
* determinant tending to infinity.

These are abstract compressed ledgers, not physical successor systems or
unitary perfect numbers.  They deliberately omit both the individual
residual successor equations and the realisation of the assigned group
abundances by concrete rows.  Their purpose is to isolate the missing
ingredient: the numerical stopped-cut conclusions and the
terminal-component determinant algebra do not control the determinant
without actual successor divisibility and abundance.

## The exact binary side

Take \(a=6\). Then

\[
 2^a+1=65=5\cdot13.
\]

Use the actual simple binary row \(5\), with

\[
 5+1=2\cdot3.
\]

The root 5 has dyadic cost one and transfers one copy to repeated base 3.
The remaining seed factor 13 is repeated and is paid directly. Thus

\[
 C_{\rm bin}=1,\qquad
 D=3\cdot13=39,\qquad
 A_{\rm bin}=\frac65,
\]

and the exact binary cut is

\[
 (2^6+1)A_{\rm bin}=2D.                              \tag{1}
\]

This is the \(t=0\) instance of the exact binary family in
[the away-from-dyadic ledger obstruction](erdos1052-away-dyadic-ledger-obstruction.md).

## An unbounded terminal two-cycle at fixed input and cost

Let \(u,v\) be positive odd integers. Give the repeated bases 3 and 13
the even exponents

\[
 e_{13}=1+u,\qquad e_3=1+v.                           \tag{2}
\]

The exterior binary input supplies one copy to each base. Assign the
internal payments

\[
 3\longrightarrow13^u,\qquad
 13\longrightarrow3^v.                               \tag{3}
\]

There are no self-returns and no exterior odd outputs. The two repeated
columns are filled exactly:

\[
 e_{13}=1+u,\qquad e_3=1+v.
\]

Put

\[
 r_{13}=(1+u)\log_2 13-v\log_2 3.                    \tag{4}
\]

Because \(\log 13/\log3\) is irrational, the odd pairs \(u,v\) can be
chosen arbitrarily large so that

\[
 0<1-r_{13}<\frac{6-\log_2 39}{2}.                   \tag{5}
\]

Indeed, after writing \(u=u_0+2m\), \(v=v_0+2n\), (5) is a nonempty
open interval condition on the dense rotation with step
\(\log13/\log3\).

Assign group costs

\[
 K_{13}=1,\qquad K_3=5,
\]

and define

\[
 A_{13}=2^{K_{13}-r_{13}},\qquad
 A_3=2^{K_3-r_3},
\]

where

\[
 r_3=(1+v)\log_2 3-u\log_2 13
     =\log_2 39-r_{13}.                              \tag{6}
\]

Equation (5) gives

\[
 1<A_{13}<2,\qquad 1<A_3<2,
\]

and

\[
 A_3A_{13}
 =2^{K_3+K_{13}-(r_3+r_{13})}
 =\frac{2^6}{39}.                                    \tag{7}
\]

Consequently the entire residual block has exact input \(I=39\), output
\(O=1\), cost \(C_U=6\), and abundance \(A_U=64/39\):

\[
 39A_U=2^6.                                          \tag{8}
\]

Together with (1), this recovers the full odd abundance identity
\[
 A_{\rm bin}A_U=\frac{2^7}{65}.
\]

For any prescribed threshold \(X\), take \(u,v\) sufficiently large that
\[
 3^{1+v}>X,\qquad13^{1+u}>X.
\]
Then both repeated origin rows are high.  At the compressed level, the
selected high binary funding is exactly \(39\), the exterior input is
\(39\), and the exterior output and low repeated capacity are both one.
Thus all of the numerical conclusions supplied by the stopped cut are
saturated:

\[
 C_{\rm bin}+C_U=a+1,\qquad
 39<2^{C_U}.                                         \tag{9}
\]

## The determinant is unbounded

In the order \((3,13)\), the internal valuation matrix and demand matrix
are

\[
 V=\begin{pmatrix}0&u\\v&0\end{pmatrix},
\qquad
 M=\operatorname{diag}(1+v,1+u)-V
  =\begin{pmatrix}1+v&-u\\-v&1+u\end{pmatrix}.
\]

Hence

\[
 \boxed{\det M=1+u+v.}                               \tag{10}
\]

The choices satisfying (5) have \(u,v\) arbitrarily large, so the
determinant is unbounded while \(a=6\), \(D=39\), \(C_{\rm bin}=1\),
\(C_U=6\), and the low-boundary capacity remain fixed.

The same phenomenon holds in the full bidirectional-star construction.
If the hub has exterior valuation \(\tau_0\), leaf \(i\) has exterior
valuation \(\tau_i\), and the payments are \(u_i\) from the hub to the
leaf and \(v_i\) back, then

\[
 \det M
 =\tau_0\prod_i(\tau_i+u_i)
  +\sum_i v_i\tau_i\prod_{k\ne i}(\tau_k+u_k).        \tag{11}
\]

Every coefficient is positive, so taking the paired approximation
parameters arbitrarily large along the dense-rotation choices gives
unbounded determinants without changing the binary exterior input or total
component cost.

## Exact point of failure

The two-cycle is not an actual residual successor graph. Since \(e_{13}\)
is even,

\[
 13^{e_{13}}+1\equiv2\pmod3,
\]

so the assigned payment \(13\to3^v\) in (3) is impossible. The concrete
small ledger \(u=3,v=9\) makes the failure visible:

\[
 13^4+1=28562
\]

is not divisible by 3.

This is precisely the information absent from aggregate cuts and from the
determinant identity. The determinant method treats the integer valuation
matrix after payments have been assigned; the compressed stopped budget
checks total input, output, capacity and cost. Neither condition proves that
a proposed matrix entry can arise from \(p^{e_p}+1\), directly or through an
actual simple descendant forest, or that its assigned abundance is the
product of the abundances of those rows.

Therefore a successful unrestricted argument must charge actual
successor arithmetic before or while bounding the determinant—for example,
through multiplicative orders, residue phases, or a theorem restricting the
simple-mediated entries of \(V\). A bound on \(\det M\) derived only from
\(a\), the exact binary funding, low-boundary capacity, the aggregate cost
budget, and compressed cut identities is false even at fixed \(a\).  This
does not rule out a determinant bound that also uses the actual row
abundances or the hypotheses of the physical stopped-closure theorem before
compression.
