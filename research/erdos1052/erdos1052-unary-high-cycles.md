# A closed high cycle with one recipient per row must be large

Let \(M=2^t\), \(t\ge1\). Consider a strongly connected
set of \(z\) odd prime-power rows \(x_i=p_i^{e_i}\) in a
unitary perfect number. Suppose all bases are 1 modulo
\(2M\), the set has no outgoing odd payment, and every
row pays exactly one distinct odd prime. Payments may
have arbitrary multiplicities and the set may receive
arbitrary external input. Then
\[
z>\frac{t+1}{2}\,2^{M(t+1)/\mathrm e}.
\]
In particular a closed high component of this kind must
branch whenever its size is below the bound. Here
branching means one row pays at least two distinct
odd bases.

## External input must support the valuation gain

A strongly connected directed graph of outdegree one
is a single cycle. Number its vertices cyclically so the
output of row \(i-1\) pays \(p_i\) to valuation \(h_i\ge1\).
Every row costs one dyadic unit. Put \(d_i=e_i-h_i\ge0\)
and \(J_i=p_i^{d_i}\), and let \(J=\prod_iJ_i\) be the
external input including any binary seed payments.
Multiplying the equations \(x_{i-1}+1=2x_i/J_i\)
gives \(J=2^z/A(K)<2^z\), with \(A(K)=\prod_i(1+1/x_i)\).

Iterating the affine equalities
\(x_i=(J_i/2)(x_{i-1}+1)\) around the cycle gives
\[
(2^z-J)x_i=
\sum_{b=1}^{z}2^{z-b}\prod_{k=0}^{b-1}J_{i-k}
<2^zJ<2^{2z}.
\]
Thus \(x_i<2^{2z}\) and \(e_i<2z/(t+1)\), since
\(p_i\ge2M+1\).

Subtracting two from each successor identity gives
\(p_{i-1}^{e_{i-1}}-1=2(p_i^{h_i}-1)\).
Every high base is 1 modulo 4, so LTE at 2 gives
\[
\sum_i(v_2(e_i)-v_2(h_i))=z.
\]
Only the \(r\) distinct externally funded bases
with \(d_i>0\) can contribute. In particular \(r>0\).
With \(L=\log_2(2z/(t+1))\), each contributes
at most \(L\), hence \(z\le rL\).

## Spacing forces the exponential bound

The \(r\) receiving primes are distinct and spaced
by \(2M\), so
\[
2^z>J>(2M)^r r!.
\]
Using \(\log r!\ge r\log r-r\) yields
\[
L\ge z/r>t+1+\log_2 r-\log_2\mathrm e
 \ge t+1+\log_2 z-\log_2 L-\log_2\mathrm e .
\]
Substitute \(\log_2 z=L-1+\log_2(t+1)\).
The \(L\) terms cancel and give
\(L>M(t+1)/\mathrm e\), proving the claim.

The bound applies to each terminal high component
that has no low output, with no restriction on
incoming valuations. Since the total number of odd
rows is at most \(a+1\), where \(a=v_2(N)\), it forces
a distinct-recipient branch in every such component
whenever \(a+1\le((t+1)/2)\,2^{M(t+1)/\mathrm e}\).

The [official board's reciprocal-child note](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1312732)
uses external funding for one repeated parent with
simple reciprocal children. The argument here counts
the dyadic LTE gain around an arbitrary unary cycle
and uses the distinct receiving bases in its cut.
