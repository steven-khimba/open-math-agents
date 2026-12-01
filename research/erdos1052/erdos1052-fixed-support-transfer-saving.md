# A fixed-support saving in the external transfer budget

Fix a finite set \(R\) containing all repeated odd bases of a
unitary perfect number. Let \(C\) be one strongly connected
component of the [graph on repeated origins](erdos1052-compressed-suppliers.md#large-components-require-cycles-upstream).
Include every physical row in its origin groups, and let \(I,O\)
be its external incoming and outgoing odd transfer products.
The [component balance](erdos1052-compressed-suppliers.md#the-integer-budget-between-components)
gives \(1\le O<I\le D_{2^a}\), where \(D_{2^a}\) is the binary
transfer. Both \(I,O\) are supported on \(R\). If \(c\) is the
component's total dyadic cost and \(A\) its abundance, then
\[
 A=\frac{2^cO}{I},\qquad 1<A<2.
\]
Write \(F=\log I\) and \(L\) for the largest log size of any
physical row in these groups. There is \(c_R>0\) such that, for
large \(F\),
\[
 L\ll_R F\frac IO
       \exp\!\left(-c_R\frac{\log F}{\log\log F}\right).
 \tag{1}
\]
The constants and the threshold for \(F\) depend only on \(R\).
This improves the bound from rational residual enumeration by a
factor tending to zero. The proof does not bound the number of
terminals, path lengths or the number of internal suppliers in
advance.

## Early rows controlled by a logarithmic form

List the physical rows in order \(x_1<\cdots<x_N\), and put
\(S_j=1+\sum_{i\le j}\log x_i\). Since every odd row has
positive dyadic cost, \(N\le c<1+\log_2(I/O)\). In particular
\(N=O(F)\) and \(2^N<2I/O\). Before row \(j\), the remaining
abundance is
\[
 T_j=\frac{2^cO}{I}\,U_j,
 \qquad U_j=\prod_{i<j}\frac{x_i}{x_i+1},
 \qquad 1<T_j<2.
\]
The rational number \(U_j\) has logarithmic height at most
\(\sum_{i<j}\log(x_i+1)\le S_{j-1}+\log2\), because the prefix
abundance is below two. Express \(\log T_j\) as a linear form
in the fixed logarithms of \(\{2\}\cup R\) and the one variable
logarithm \(\log U_j\). The fixed-base coefficients are
\(O_R(F)\), since \(O<I\) and \(c=O(F)\). The variable coefficient
is one. If \(U_j=1\), omit its logarithm. The form is nonzero
because \(T_j>1\). [Matveev's bound](https://www.mathnet.ru/eng/im314)
therefore gives
\[
 \log T_j\ge\exp\!\left(-K_R S_{j-1}\log(2+F)\right).
\]
Here the usual bound on \(T_j-1\) gives the displayed log bound
by \(T_j<2\). The argument allows multiplicative dependencies
among the logarithms.

Since \(\log T_j=\sum_{i\ge j}\log(1+1/x_i)\le N/x_j\), the
largest next log size obeys
\[
 S_j\le K'_R\log(2+F) S_{j-1}.
\]
Choose \(K'_R\) large enough for this inequality to hold at
all stages, and set
\[
 J=\left\lfloor\frac{\log F}
                   {2\log(K'_R\log(2+F))}\right\rfloor .
\]
If \(N\le J\), then \(L\le S_N\le\sqrt F\), which proves (1).
Otherwise \(S_J\le\sqrt F\). Thus the first \(J\) rows use up
that many of the available dyadic units while their cumulative
logarithmic size is still small compared with the external log
budget.

## Finish by the integer denominator bound

For every subsequent row, the denominator of \(T_j\) in lowest
terms divides \(I\prod_{i<j}(x_i+1)\). Since \(1<T_j<2\), this
gives
\[
 \log T_j\ge \frac1{2I\prod_{i<j}(x_i+1)}.
\]
Compare again with \(N/x_j\), and use the abundance bound on the
prefix. It follows that
\[
 \log x_j\le F+S_{j-1}+\log(4N).
\]
With \(K=F+\log(4N)\), each remaining row therefore at most
doubles \(K+S_j\). Starting at \(S_J\le\sqrt F\) gives
\[
 L\le S_N\ll F 2^{N-J}
     \ll F\frac IO\,2^{-J}.
\]
The choice of \(J\) gives \(2^{-J}\le
\exp(-c_R\log F/\log\log F)\) for large \(F\), proving (1).

## Consequence for the binary transfer

Let \(D=D_{2^a}\), and let \(L_*\) be the largest log size of a
repeated prime power in a solution with the fixed set \(R\).
Then, along growing \(D\),
\[
 L_*\ll_R D\log D\,
   \exp\!\left(-c'_R\frac{\log\log D}{\log\log\log D}\right).
\]
For components with \(I>\sqrt D\) this follows directly from
(1). For components with \(I\le\sqrt D\), the same denominator
bound without the initial logarithmic-form estimate gives
\(O(\sqrt D\log D)\), which is smaller. Therefore for growing
\(L_*\),
\[
 D\gg_R \frac{L_*}{\log L_*}\,
   \exp\!\left(c''_R\frac{\log\log L_*}{\log\log\log L_*}\right).
\]
For this inversion, the crude bound already gives
\(D\ge\sqrt{L_*}\) for sufficiently large \(L_*\), while
\(D\ge L_*\) would give the claimed bound directly. This
strengthens the necessary incoming transfer for a growing core.
It does not bound the binary exponent when the transfer and
residual core are both fixed.
