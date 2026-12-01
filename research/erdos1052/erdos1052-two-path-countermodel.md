# Two disjoint pure integer paths of combined abundance two

Prime-chain arguments must use more than the affine equations,
disjointness of the rows and coprimality to the active multiplier
prime. There are two disjoint infinite paths of odd integers with
multipliers that are all powers of 2 and with combined abundance
exactly 2.

Put
\[
  \alpha=\sqrt6,\qquad \beta=\frac{16}{\sqrt6}.
\]
The two heads are \(3\) and \(7\), since
\(2<\alpha<3\) and \(6<\beta<7\). The binary tails
\(3-\alpha\) and \(7-\beta\) are irrational. Each has
infinitely many zeros and ones and neither is eventually periodic.

For a head \(h\) and its corresponding normalised limit \(\gamma\),
take the positions of the ones in the binary expansion of
\(h-\gamma\) to be \(0<s_1<s_2<\cdots\).
Put \(s_0=0\) and define
\[
  x_i=2^{s_i}\left(h-\sum_{j=1}^i2^{-s_j}\right).
\]
The initial value is \(h\), and
\[
  x_{i+1}=2^{s_{i+1}-s_i}x_i-1 .
\]
Thus all the rows are odd and all multipliers are powers of 2.
The omitted binary tail is strictly between zero and \(2^{-s_i}\),
so \(x_i=\lceil 2^{s_i}\gamma\rceil\).

The two paths are disjoint even if all dyadic positions are
considered. For \(n,m\ge0\), if \(n\le m+1\) then
\[
  2^m\beta-2^n\alpha\ \ge\ 2^m(\beta-2\alpha)
    =2^m\frac4{\sqrt6}>1 .
\]
If \(n\ge m+2\), the reverse difference is at least
\(2^m(4\alpha-\beta)=2^m8/\sqrt6>1\).
Hence the two ceiling values never agree.

Telescoping the abundance along either path gives
\[
  \prod_{j=0}^i(1+1/x_j)
    =\frac{(h+1)2^{s_i}}{x_i}
    \ \longrightarrow\ \frac{h+1}{\gamma}.
\]
The two limiting abundances \(4/\alpha\) and \(8/\beta\) are
irrational, with product \(32/(\alpha\beta)=2\).

The path starting at \(7\) already contains a composite at its
first step. Indeed
\[
  \frac{13}{2}<\beta<\frac{27}{4},
\]
as can be checked by squaring. Thus \(7-\beta\) lies strictly
between \(1/4\) and \(1/2\), so its first one is at \(s_1=2\).
The resulting row is \(2^2\cdot 7-1=27\).
This example concerns formal integer paths. The rational-product
question for two paths consisting of primes remains open in this
argument.
