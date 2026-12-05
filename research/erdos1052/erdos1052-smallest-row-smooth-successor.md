# The smallest two rows in a downstream closure

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md)
of a unitary perfect number with \(a=v_2(n)\). Let \(D\) be
the binary transfer, \(b\) the residual dyadic cost and
\(G=2^b-D>0\). Fix a nonempty downstream-closed collection
\(S\) of repeated groups and all their simple descendants.
Write \(C\) for its cost, \(I\) for its exterior odd input, and
\[
  J=2^C-I,\qquad A_S=2^C/I=1+J/I .
\]
Then \(J\) is a positive integer and \(I\le D\).
More precisely,
\[
                     J\le G/2^{b-C}.                       \tag{1}
\]
To see this, process the complement first in the
[topological frontier](erdos1052-compressed-suppliers.md#the-gap-below-the-next-power-of-two).
It is predecessor closed because \(S\) is downstream closed.
The frontier product after processing it is \(I\).
The numerator abundance of the processed set is \(2^{b-C}I\);
it is at least \(D\). Subtracting from \(2^b\) proves (1).

Suppose \(S\) contains at least two physical rows. Let \(x\)
and \(y\) be the smallest and second-smallest, and \(N\) their
total physical row count in \(S\). Neither \(x+1\) nor the
successor of any row strictly below \(2x-1\) can supply a
simple child, since the child would be smaller than \(x\).
Thus the odd primes in \(x+1\) are actual repeated recipients
inside \(S\). Write \(T=\{p\text{ odd prime}:p\mid x+1\}\)
and \(s=|T|\). There is an absolute effective constant in
\[
 \log\frac{y}{x+1}
 \ll (1+\log J)\,30^{s+5}(s+2)^5
        \prod_{p\in T}(1+\log p)\,\log(a+3).                 \tag{2}
\]
Only the receiving primes of the smallest physical row enter
this comparison. Larger bases elsewhere in \(S\) are unrestricted.

## The exact gap after the smallest row

Let \(A_{\rm rest}\) be the product of abundance factors
of every row in \(S\) other than \(x\). Multiplying
\(2^C/I=(1+1/x)A_{\rm rest}\) by \(Ix\) gives
\[
 G_{\rm row}:=J(x+1)-2^C=Jx-I=I(x+1)(A_{\rm rest}-1)>0 .
\]
This sign is strict because at least one row remains.
Since \(\log A_{\rm rest}\le N/y\) and \(A_{\rm rest}<2\),
\[
 0<J(x+1)2^{-C}-1
   \le 2N(x+1)/y .
\]
The exponents in \(x+1\) are \(O(a+1)\): the full excess
\(J/I=A_S-1\) is at most twice its log, and
\(\log A_S\le N/x\), so \(x\le 2NI/J\le2ND\).
Use [Matveev's rational bound](https://www.mathnet.ru/eng/im314)
on the nonzero multiplicative form \(J(x+1)2^{-C}-1\),
with 2, the primes of \(T\), and \(J\) as one integer
argument of coefficient one if \(J>1\). There are at most
\(s+2\) arguments. Their heights are at most \(1+\log J\)
for \(J\), \(1+\log p\) for \(p\in T\), and an absolute
bound for 2. The coefficient parameter for the prime
arguments is \(O(a+1)\), since \(N,C\le a+1\).
Combining the lower bound with the displayed upper bound
and absorbing \(\log(2N)\) proves (2).

For example, if \(J\) and the number of repeated destinations
of \(x\) are bounded and those destinations are polynomial
in \(a\), then \(\log y-\log x\) is at most a fixed power of
\(\log(a+3)\). Thus a second row whose log height exceeds
that of \(x\) by a positive power of \(a\) forces more
destinations or larger primes in \(x+1\), even if other rows
have much larger prime bases. Formula (1) allows \(G/2^{b-C}\)
to replace \(J\) for the corresponding bound in a final
downstream region.
