# Exact size cuts admit exponential growth for composite blocks

Allow an odd row to be any odd integer, with pairwise coprime row values. For this relaxation, the [size-cut estimate](erdos1052-ascending-supply-cut.md#the-number-of-supplier-rows-that-can-increase-the-bound) is asymptotically sharp. A strongly connected component can have exact prime valuations, exact abundance and the exact dyadic budget at every cutoff, with the log of its largest row growing exponentially in its number of ascending suppliers.

## Construction

Fix an integer \(N\ge2\), and let \(D=2^N-1\) be the external odd input. Put \(m=N-1\), \(x_0=D\), and recursively define, for \(0\le j<m\),

\[
 u_j=\frac{x_j+3}{2},\qquad y_j=x_j+2,\qquad x_{j+1}=x_j u_j.
\]

The component has rows \(y_0,\ldots,y_{m-1},x_m\). The recursion gives

\[
 x_{j+1}+1=\frac{(x_j+1)y_j}{2},\qquad
 x_j+1=2^{N-j}\prod_{i<j}y_i,\qquad x_j=D\prod_{i<j}u_i.
\]

By induction every \(x_j\) is odd. For \(j<m\) its successor has dyadic valuation \(N-j\ge2\), so \(u_j\) is odd and \(y_j+1=2u_j\) has valuation one. The final row \(x_m\) also has cost one. The values increase as \(y_0<\cdots<y_{m-1}<x_m\), since \(x_{j+1}-y_j=(x_j^2+x_j-4)/2>0\).

For \(i<j\), the identity for \(x_j+1\) gives \(y_j\equiv1\pmod{y_i}\), and it also gives \(x_m\equiv-1\pmod{y_i}\) for all \(i<m\). Thus every prime base belongs to a unique row. The largest row supplies all the \(y_j\) in full by \(x_m+1=2\prod_{j<m}y_j\). Each \(y_j\) supplies \(u_j\) to \(x_m\). Together with \(D\), these returns fill every prime valuation in \(x_m\) by \(x_m=D\prod_{j<m}u_j\). The component is a directed star with both directions on each branch. The total dyadic cost is \(N\) and the component has no external outflow.

## Every cutoff has gap one

The suffix retaining \(y_k,\ldots,y_{m-1},x_m\), for \(0\le k\le m\), has incoming odd product \(x_k=D\prod_{j<k}u_j\) and outgoing odd product \(\prod_{j<k}y_j\). Cancelling the retained internal transfers gives its exact abundance

\[
 A_k=\frac{2^{N-k}\prod_{j<k}y_j}{D\prod_{j<k}u_j}=\frac{x_k+1}{x_k}.
\]

In particular the whole component has abundance \(2^N/D<2\). Every nonempty size cut has the smallest possible positive numerator gap, namely one. This includes the dyadic residue term in the size-cut estimate, since \(-x_k\equiv1\pmod{2^{N-k}}\).

## Growth and scope

There are exactly \(m\) ascending suppliers. Since \(x_j\ge3\), one has \(x_j^2/2<x_{j+1}\le x_j^2\). Writing \(F=\log D\) therefore gives

\[
 2^m(F-\log 2)+\log 2<\log x_m\le 2^m F.
\]

Since \(F\sim N\log2\) and \(m=N-1\), the ratio of \(\log x_m\) to the size-cut upper bound \(2^m(F+\log(2N))\) tends to one as \(N\) grows. In particular no fixed polynomial in \(D\) bounds \(x_m\) in this relaxation.

For \(N=2\), this reproduces the residual rows 5 and 9 of the unitary perfect number 90. For \(N\ge3\), the largest row has at least two distinct prime factors. Indeed, \(D=2^N-1\) cannot be a proper prime power \(p^h\). An even \(h\) would give \(p^h+1\equiv2\pmod8\), and an odd \(h>1\) would give a nontrivial odd factor in \((p^h+1)/(p+1)\). If \(D\) is composite, its distinct prime factors remain in \(x_m\). If \(D\) is prime, then \(D\ge7\) and \(1<u_0=(D+3)/2<D\), so \(x_m\) contains both \(D\) and an additional prime. The construction imposes the actual successor identity on each composite block. In a unitary perfect number each block must instead be an individual prime power with its own successor. The input \(D\) here is a component boundary condition.

## A two-row split into prime powers is possible only at base 3

Write \(A(x)=1+1/x\). Suppose \(A(p^e)=A(x)A(y)\), where \(p\) is an odd prime, \(e\ge1\), and \(x,y\) are odd prime powers at distinct bases. Both new rows exceed \(p^e\). The reduced denominator \(p^e\) divides \(xy\), so rename the rows to put \(x=p^f\) with \(f>e\). The abundance equation implies \(y\mid x+1\), since \(y\) is coprime to \(p\). Setting \(k=(x+1)/y\) in the equation gives

\[
 k(y+1)=p^{f-e}(p^e+1),\qquad k=p^{f-e}-1.
\]

Let \(d=f-e\). If \(d\ge2\), reduce \(p^f+1\) modulo \(p^d-1\) to \(p^r+1\), where \(0\le r<d\). This is strictly between zero and \(p^d-1\), contradicting \(k\mid x+1\). Thus \(d=1\), and \(p-1\mid p^f+1\) forces \(p=3\). Then \(y=(3^f+1)/2\), which is odd only for even \(f\).

In fact \(f\) is a power of two. Write \(f=2^t b\) with \(t\ge1\) and \(b\) odd. If \(b>1\), put \(a=3^{2^t}\). The odd integer \((a+1)/2>1\) divides \(y\), so it is a power of the same prime \(q\). The odd quotient \((a^b+1)/(a+1)\) then has valuation \(v_q(b)\) by lifting the exponent. The quotient is therefore at most \(b\), whereas \((a^b+1)/(a+1)>a^{b-1}/2>b\) for \(a\ge9\) and \(b\ge3\).

Conversely, for any \(f\ge2\) that is a power of two, the pair \(3^f,(3^f+1)/2\) gives the split at \(3^{f-1}\) whenever its second row is a prime power. Neither new row can be split again into two coprime odd prime powers by the same abundance-preserving rule. One has an even exponent at base 3, and the other has a different base.

## Three-row splits at base 7

With three new rows the base-3 restriction fails. Exact examples are

\[
 A(7)=A(49)A(9)A(125)=A(49)A(13)A(25),\qquad
 A(343)=A(2401)A(601)A(1201).
\]

Each triple uses distinct prime bases and has dyadic cost three, matching the original row. The first triple has supplies \(49+1=2\cdot5^2\), \(9+1=2\cdot5\), and \(125+1=2\cdot3^2\cdot7\). The second has \(49+1=2\cdot5^2\), \(25+1=2\cdot13\), and \(13+1=2\cdot7\). Each is a closed local component taking external input \(7\) at the row on 7. The third takes input \(7^3\) and sends out \(43\), by the factorisations \(2401+1=2\cdot1201\), \(1201+1=2\cdot601\), and \(601+1=2\cdot7\cdot43\).

For any three-row split of \(A(p^e)\), the row on \(p\) must have value \(p^f\) for some \(f>e\). Set \(d=f-e\) and \(g=\gcd(d,f)\). The other two rows \(y<z\) must satisfy

\[
 \frac{y+z+1}{yz}=\frac{p^d-1}{p^f+1},\qquad
 G=\gcd(p^d-1,p^f+1)=
 \begin{cases}
 2& d/g\text{ odd},\\
 p^g+1& d/g\text{ even}.
 \end{cases}
\]

For the gcd formula, if \(d/g\) is odd, raise \(p^f\equiv-1\pmod G\) to \(d/g\) and \(p^d\equiv1\pmod G\) to \(f/g\). This gives \(-1\equiv1\pmod G\). If \(d/g\) is even, take Bézout coefficients \(u,v\) with \(u(f/g)+v(d/g)=1\), so \(u\) is odd and \(p^g\equiv(-1)^u=-1\pmod G\). The reverse divisibility follows since \(f/g\) is odd and \(d/g\) is even. In particular \((p^f+1)/G\) is an odd divisor of \(yz\) and has at most two distinct prime factors.

There is also a uniform bound \(f\le4e\) for a three-row split. If \(f\ge4e+1\), write \(T=p^e\) and \(L=(p^f+1)/(p^d-1)=T+\varepsilon\). Then \(0<\varepsilon=(T+1)/(p^d-1)<1/10\), since \(p^d\ge3T^3\) and \(T\ge3\). The formula for \(y,z\) gives \(y>L\), and since \(z>y\), also \(y<L+\sqrt{L^2+L}<2L+1/2<2T+1\). Thus \(T+2\le y\le2T\), and

\[
 z=L\frac{y+1}{y-L}\le L\frac{T+3}{2-\varepsilon},\qquad
 yz\le\frac{124}{57}T^3.
\]

The last bound uses \(L\le31T/30\), \(T+3\le2T\), and \(2-\varepsilon>19/10\). But \(g=\gcd(d,e)\le e\) implies \(G\le T+1\), so \(yz\ge(p^f+1)/G>pT^4/(T+1)\ge9T^3/4\), a contradiction.
