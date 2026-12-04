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
