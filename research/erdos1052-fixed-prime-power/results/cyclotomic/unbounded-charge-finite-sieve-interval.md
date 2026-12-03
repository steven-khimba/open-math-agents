# A finite divisibility sieve leaves gain intervals at unbounded charge

Fix a finite set \(S\) of prime divisors to screen and a label cutoff
\(M\). Consider model leaves with label
\[
  p=2^b3^j-1>M,\qquad b\ge1,\quad j\ge1,
\]
keeping the labels that are coprime to the primes in \(S\). A selected
leaf contributes \(1+1/p\), and all leaf labels are distinct. There is
an \(\varepsilon>0\) such that every gain in \([1,1+\varepsilon]\)
is attained by a finite or countable collection of these model leaves.
No successor vertices are needed. The charges \(j\) lie in a fixed
finite set depending only on \(S\), though their total is unrestricted.

Choose positive integers \(B\) and \(J\) respectively divisible by
the orders of \(2\) and \(3\) modulo each member of \(S\setminus\{2,3\}\).
Use only shifted labels
\[
  X=p+1=2^{1+Bm}3^{Jn},
  \qquad m\ge0,\quad n\ge1 .
\]
Then \(p\equiv1\pmod\ell\) for each \(\ell\in S\setminus\{2,3\}\),
and \(p\) is odd and congruent to \(-1\) modulo \(3\).
Unique factorization of \(X\) makes the labels distinct.

The phases \(1+nJ\log_2 3\bmod B\) are dense on the circle of length
\(B\), because \(J\log_2 3/B\) is irrational. In particular finitely
many positive \(n\) have cyclic phase gaps at most \(1/4\).
One elementary way to see this is to apply the pigeonhole principle
to multiples of \(J\log_2 3/B\) modulo one, obtaining a nonzero signed
step of absolute value smaller than \(1/(4B)\). A finite initial
run of positive multiples of that step gives the required cyclic
cover. Use only these finitely many \(n\), and increase the lower
threshold on \(X\) until every chosen phase is represented in all
subsequent periods of length \(B\) on the logarithmic scale.
The remaining increasing sequence \(X_1,X_2,\ldots\) then satisfies
\[
  X_1-1>M,\qquad X_1\ge5,\qquad
  X_{i+1}/X_i\le 2^{1/4}<6/5.
\]

Let \(w_i=-\log(1-1/X_i)\), the logarithm of the leaf gain. The sum
of the weights converges because the labels form a finite union of
geometric sequences. Also
\[
  \frac1{X_i}\le w_i\le\frac1{X_i-1}\le\frac{5}{4X_i},\qquad
  w_{i+1}+w_{i+2}
  >\left(\frac56+\frac{25}{36}\right)\frac1{X_i}
  >w_i.
\]
Write \(T_i=\sum_{k\ge i}w_k\). Given any \(t\in[0,T_1]\), decide the
leaves in order while maintaining a residual between zero and \(T_i\).
Take the current leaf if the residual is at least \(w_i\). Otherwise
omit it, using \(w_i\le T_{i+1}\) to preserve the bound on the residual.
Since \(T_i\to0\), the chosen logarithmic weights sum exactly to \(t\).
Exponentiating proves the claim with \(\varepsilon=\exp(T_1)-1\).

This is a property of the divisibility-screened model. The construction
does not ensure primality or passing strong compositeness-witness tests.
Thus a fixed list of divisibility tests, even retaining the exact
shift shapes and distinct labels, cannot create a uniform gain gap
above one when total charge is unrestricted.

Finite collections give gains dense in this interval, by truncating the
selected collection. Appending the model leaves to any fixed finite
forest below the cutoff likewise creates an interval beginning at the
gain of that forest. The normalized powers of \(3\) are dense in
\([1,2]\), again by irrationality of \(\log_2 3\), so the construction
realizes infinitely many of those targets exactly in the screened model.
This last observation places no restriction on which targets occur
in a preassigned bounded range of exponents.

The same argument applies with \(3\) replaced by any odd prime \(q\).
Take the common orders modulo \(S\setminus\{2,q\}\) and use the irrational
phase increment \(J\log_2 q/B\).

There is also a quantitative truncation. Let \(N\) be the number of phase
classes used, and start at a logarithmic period boundary \(BK\) beyond
the cutoff. Every period \([Bk,B(k+1))\), \(k\ge K\), contains exactly
\(N\) of the logarithms \(\log_2 X_i\). Hence keeping the first \(h\)
periods of a greedy construction omits logarithmic gain at most
\[
  \frac{2N}{1-2^{-B}}\,2^{-B(K+h)}.
\]
It uses at most \(Nh\) leaves and total charge at most \(Nhj_{\max}\),
where \(j_{\max}\) is the largest phase charge. For fixed screen and
cutoff, logarithmic error \(\delta\) is therefore attained with total
charge \(O(\log(1/\delta))\) throughout the same gain interval.

For example, with sieve primes \(2,3,5,7\), take \(B=J=12\) and
\(n=1,\ldots,53\). An exact calculation puts one label of each phase
in \([2^{1020},2^{1032})\) and verifies every cyclic ratio bound by
checking \(Y^4<2X^4\) for adjacent labels:

~~~python
anchor = 1 << 1020
labels = []
for n in range(1, 54):
    shift = 2 * 3**(12 * n)
    while shift < anchor:
        shift <<= 12
    assert shift < anchor << 12
    assert (shift - 1) % 35 == 1
    labels.append(shift)
labels.sort()
for earlier, later in zip(labels, labels[1:] + [labels[0] << 12]):
    assert later**4 < 2 * earlier**4
~~~
