# Residual row counts and the support of a valuation cut

Let \(T>1\) be odd binary transfer and let
\(b=1+\lfloor\log_2T\rfloor\) be its residual dyadic cost.
Among the \(2^{b-2}\) odd integers of bit length \(b\), at most
\[
 20\,2^K 2^{\,b-b/(K2^{K-1})}
 \tag{1}
\]
can be transfers of solutions with at most \(K\) residual rows,
for \(1\le K\le b\). In particular the proportion for
\(K=\lfloor\log_2 b-2\log_2\log_2 b\rfloor\) tends to zero.
There is no restriction on the prime support in this count.

A separate local consequence of the
[prefix logarithmic-form bound](erdos1052-residual-prefix-cardinality.md)
applies across valuation cuts. A source component that receives
an arbitrarily large product on fixed support, while spending
bounded dyadic cost, must send to many distinct prime bases or
to a large prime base. At a prime-power transfer, this applies
to the unique source and its entire binary input.

## The logarithmic abundance cover

For \(m\ge0\), let \(E_m\) be the set of sums of at most \(m\)
numbers of the form \(\log(1+1/w)\) with integer \(w\ge3\),
including the empty sum. The integers need not be prime powers
or distinct. Here and below an unadorned logarithm is natural.
For \(0<\delta\le1\), the set \(E_m\) can be covered by at most
\[
 N_m(\delta)=5\,2^m\,\delta^{-1+2^{-m}}
 \tag{2}
\]
intervals of length \(\delta\).

For the cover, use one interval for \(E_0\). For \(m\ge1\)
put \(Y=\lceil\delta^{-2^{-m}}\rceil\). A sum with a value
\(w<Y\) belongs to one of at most \(Y\) translates of
\(E_{m-1}\). If every \(w\ge Y\), the sum lies in
\([0,m/Y]\), which is covered by at most \(m/(Y\delta)+2\)
intervals. If the preceding cover has bound
\(C_{m-1}\delta^{-1+2^{-(m-1)}}\), the new coefficient can be
taken as \(C_m=2C_{m-1}+m+2\), using
\(\delta^{-2^{-m}}\le Y\le2\delta^{-2^{-m}}\).
Then \(C_0=1\) and
\(C_m/2^m\le1+\sum_{j\ge1}(j+2)/2^j=5\), proving (2).

## From dyadic cost to a count of transfers

In the [residual balance](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite),
the total dyadic cost really is \(b\), the bit length of \(T\),
since the cost \(c\) must satisfy \(T<2^c<2T\). The total
logarithmic abundance is therefore \(z(T)=\log(2^b/T)\).
With at most \(K\) rows, at least one of them has cost
\(c\ge b/K\). Its value is at least \(2^c-1\ge2^{c-1}\),
so its logarithmic abundance is at most
\(\delta=2^{1-b/K}\le1\). This includes \(\delta=1\) when
\(K=b\). Removing that one row shows that
\(z(T)\) lies within \(\delta\) of \(E_{K-1}\), even if the
other rows have arbitrarily large values.

In the bit-length-\(b\) block, the odd endpoints are
\(2^{b-1}+1\) and \(2^b-1\). The spacing in \(z\) between
consecutive integer arguments is at least \(2^{-b}\) by the
mean value theorem. Enlarge each interval in (2) by \(\delta\)
at each end, giving intervals of length \(3\delta\). Each
contains at most \(1+3\delta2^b\le4\delta2^b\) values of
\(z(T)\), since \(\delta2^b\ge1\). Multiplying by the cover
size, and using
\(\delta^{2^{-(K-1)}}\le2\,2^{-b/(K2^{K-1})}\), gives (1).

Write \(L=\log_2 b\) and take \(K=\lfloor L-2\log_2 L\rfloor\)
for sufficiently large \(b\). Then \(2^K\le b/L^2\) and
\(b/(K2^{K-1})\ge2L\). Dividing (1) by the block size shows
that the proportion is at most \(80/(b L^2)\).
The reciprocal sum of all these exceptional transfers also
converges: each transfer in this block is at least
\(2^{b-1}\), so the block contributes at most
\(40/(bL^2)\), summable in \(b\).
This estimate concerns all odd transfers in a dyadic block.
The [fixed-support Matveev bound](erdos1052-residual-prefix-cardinality.md#the-prefix-argument-with-logarithmic-heights)
instead holds for each member of a fixed- or smooth-support
family, including one concentrated on the exceptional set in
this count.

## Local size and moving receiver support across a cut

Take a nonempty set of residual rows, such as a strongly
connected component of the physical successor graph. Let
\(I\) be the product of odd factors entering its bases from
outside, including binary supply, and let \(O\) be the product
of odd factors it sends outside. These products have disjoint
prime supports because they are indexed by their destinations.
At a base \(q\) in the set with row \(q^e\), the external
and internal supply exponents sum to \(e\) by the full
valuation identity. In particular \(v_q(I)\le e\), so \(I\)
divides the product of the rows.
If the set has dyadic cost \(c\) and \(k_C\) physical rows, its
abundance is \(2^cO/I\) by the
[valuation cut identity](erdos1052-residual-prefix-cardinality.md#a-supply-cut-for-optional-high-cost-bases).
It lies strictly between one and two. Thus \(I>O\),
\(k_C\le c=\lceil\log_2(I/O)\rceil\) and \(c\le B_I\), where
\(B_I=1+\lfloor\log_2 I\rfloor\).

Let \(s_C=\omega(IO)\) and put
\[
 M_C=2^{6s_C+33}(1+\log B_I)\prod_{p\mid IO}\log p.
\]
The ordered-prefix proof applies with the rational target
\(2^cO/I\). Its nonzero tail logarithms have fixed-prime
terms for 2 and the primes of \(IO\), plus the variable
logarithm of the rational prefix. The prime exponents in
\(I,O\) and the coefficient \(c\) are all bounded by \(B_I\).
The same Matveev recurrence bounds one plus the sum of all row
logarithms \(\log(w+1)\) by \(M_C^{k_C}\). The divisibility of
the row product by \(I\) therefore gives
\[
 1+\log I\le M_C^{k_C},\qquad
 \frac IO>2^{k_C-1}\ge
 \frac12\exp\!\left(\frac{\log2\ \log(1+\log I)}{\log M_C}\right).
 \tag{3}
\]
In contrast to an upper bound on the sizes of rows, (3)
requires growth of the number of rows or of the logarithmic
support of the cut as its input grows.

For a source component the incoming primes all come from the
binary transfer. At prime-power transfer the source is unique,
since every source needs \(I>1\) and the transfer enters at just
one base. That source receives all of \(T\). More generally,
suppose the incoming
support stays in a fixed finite set \(S\), the source consumes
at most \(K\) dyadic units, and \(I\) grows. Then:

- If all receiver primes in \(O\) satisfy
  \(p\le\exp((\log\log I)^A)\) for a fixed \(A>0\),
  their number is \(\gg_{K,S,A}\log\log I/\log\log\log I\).
- If there are between one and \(m\) receiver primes for fixed
  \(m\ge1\), the largest satisfies
  \[
   \log P^+(O)\gg_{K,S,m}
   \frac{(\log I)^{1/(Km)}}{(\log\log I)^{1/m}}.
  \]

For the first conclusion, the input primes contribute a
bounded amount to \(\log M_C\), and each receiver prime
contributes at most \(6\log2+A\log\log\log I\). The remaining
term \(\log(1+\log B_I)\) is \(\log\log\log I+O(1)\).
Use \(\log(1+\log I)\le K\log M_C\). For the second conclusion,
bound the receiver sum by \(m\log\log P^+(O)\) and exponentiate
the resulting lower bound. If \(O=1\), the input and cost
conditions already bound \(I\) by (3). Thus an increasingly
large binary input on fixed support cannot pass through a
bounded-cost source while keeping both its outgoing support
size and its outgoing prime sizes small.
