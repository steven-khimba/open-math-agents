# A giant seed row cannot concentrate output on a few small-height bases

Suppose
\[
  p^v S=2^a+1,\qquad
  p^e+1=H\prod_{i=1}^{s}r_i^{k_i},
\]
where \(p\) is odd prime, \(v,e,k_i\) are positive integers, \(S,H\) are positive integers, and the \(r_i\) are distinct odd primes. The receiving primes may vary with \(a\). The cofactor \(H\) includes all factors omitted from the selected output.

Write \(N=\max(3,a,v,e)\), take \(\log\) natural, and put
\[
 L=\min(a\log 2-\log e,\ e\log p-\log v).
\]
There are absolute effective constants in
\[
 L\ll
 \exp(O((s+1)\log(s+2)))\,
 \log(N+2)(1+\log S)(1+\log H)
 \prod_{i=1}^{s}(1+\log r_i).
\]
In particular the bound is meaningful when \(L\) is large and positive.

Indeed the homogeneous linear form
\[
 \Lambda=v\log H+v\sum_i k_i\log r_i+e\log S-ea\log2
        =e\log(1+2^{-a})+v\log(1+p^{-e})
\]
is strictly positive and at most \(2\exp(-L)\). Each coefficient is \(O(N^3)\): the only products to check are \(vk_i\), and \(k_i\log r_i\le\log(p^e+1)\le e(a+1)\log2+\log2\). The rational instance of [Matveev's theorem](https://www.mathnet.ru/eng/im314) gives the displayed inequality, dropping integer logarithms of 1 and combining identical bases if necessary.

## Sparse outgoing payments with moving bases

Fix \(C>0\) and \(0<\delta<1\). Suppose, along a sequence with \(a\to\infty\), that \(\log S\le(\log a)^C\), \(s=o(\log a/\log\log a)\), and \(\log r_i\le(\log a)^C\) for each selected receiver. Then
\[
 \log H>a^{1-\delta}
 \quad\text{or}\quad
 \log e>a^{\delta/4}
\]
for all sufficiently large \(a\).

To see this, the [nearly prime seed restriction](erdos1052-giant-binary-seed.md) gives \(v=(\log a)^{O(1)}\) and \(\log p=a^{1-o(1)}\). If both upper bounds hold, then \(L\ge a^{1-o(1)}\) and \(\log(N+2)=O(a^{\delta/4})\). The dimension factor and product of receiver heights cost only \(a^{o(1)}\). The upper bound for \(L\) is then \(a^{1-3\delta/4+o(1)}\), impossible. In a block with independently bounded full exponent \(e\le a^{O(1)}\), the omitted log mass alone must exceed \(a^{1-\delta}\).

For a simple giant seed row, \(e=v=1\). The same statement gives an omitted-mass lower bound for independently varying recipient primes of small logarithmic height. With a fixed set of recipient primes and an arbitrary seed divisor, the [fixed-support Subspace Theorem bound](erdos1052-seed-fixed-support.md) applies without the nearly prime hypothesis.

## Small numeric receivers from any large seed divisor

There is a complementary effective estimate that uses no cap on other outgoing factors. Let \(q>1\) divide \(2^a+1\), put \(I=(2^a+1)/q\), and take any odd prime \(r\mid q+1\), with \(k=v_r(q+1)\). Then
\[
 k\log r\ll
 \frac{r}{\log r}\max\{\log(I+1),\log r\}\log(a+2).
\]
In fact \(r^k\mid I(q+1)=2^a+(I+1)\), and \(r\nmid I+1\). Apply [Yu's \(p\)-adic logarithmic-form bound](https://doi.org/10.1515/crll.1998.090), in the form stated as [Theorem 4 of Evertse's notes](https://pub.math.leidenuniv.nl/~evertsejh/linearforms.pdf), to the nonzero form with rational bases \(2,-(I+1)\) and coefficients \(a,-1\). The two height parameters can be taken as \(\log r\) and \(\max(\log r,\log(I+1))\), and the factor involving the valuation prime is \(O(r/(\log r)^3)\) in this degree-one, two-term case. Multiplying the valuation bound by \(\log r\) gives the estimate.

For a bounded number of selected primes \(r\le a^\kappa\) and a cofactor with \(\log(I+1)\le a^\theta\), \(\theta>0\), their total log payment is \(o(a)\) if \(\kappa+\theta<1\). Without a cardinality restriction, the same statement for all \(r\le a^\kappa\) follows under \(2\kappa+\theta<1\), by summing the displayed pointwise bounds.
