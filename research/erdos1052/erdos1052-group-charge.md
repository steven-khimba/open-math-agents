# Reciprocal tails for groups with few transfer primes

In the [compressed supplier decomposition](erdos1052-compressed-suppliers.md), every simple odd prime belongs to an origin group. Write \(D_w\) for the transfer from its group into repeated bases and \(r\) for the least repeated odd base, when there is one. If an odd prime divides a simple row's successor but is outside that group's transfer support, the divisor is itself simple and has exactly one supplier in the whole solution. This applies even when the row and its supplier are both far up their groups.

The conclusions here are uniform over solutions and over any selected collection of origin groups. They use the actual odd valuation balance, including at the simple columns outside the selected groups. The charge of a row \(x\) is \(1/(x+1)\).

## The sieve in a block

Use a dyadic block \(Z\le x<2Z\) and a cutoff \(z\) below \(Z\). Delete the simple rows \(x\) for which some odd prime \(p\le z\) divides \(x+1\) but is not in the transfer support of \(x\)'s own group. Each such \(p\) can be used by at most one row. The total deleted charge is at most \(z/Z\), even when the group supports differ. The remaining small odd divisors of \(x+1\) are repeated bases, and in particular are at least \(r\).

Suppose all groups under consideration in the block have at most \(s\) transfer primes, with \(s\) a nonnegative integer. Take
\[
 z=Z^{1/[8(s+1)]}.
\]
For each surviving row let \(d\) be the product of the distinct odd primes at most \(z\) dividing \(x+1\). This is a squarefree product of at most \(s\) primes in \([r,z]\), so \(d\le z^s\le Z^{1/8}\). After writing \(x=-1+dt\), there are two forbidden classes modulo each odd prime \(p\le z\) outside \(d\), from \(p\mid x\) and \(p\mid x+1\). These classes are distinct since \(p\nmid d\). All surviving rows are counted by the resulting sieve for \(t\) in an interval of length \(Z/d\). Primes dividing \(d\) are omitted from this sieve.

Take the [quadratic upper-bound weights](erdos1052-incoming-height.md#uniform-upper-bound-sieve-and-the-coefficient-average) on squarefree moduli at most \(z\). The error is \(O(z^4)\) for each \(d\), uniformly in \(d,s,Z\). Indeed if \(\nu(l)=2^{\omega(l)}\) on the admitted squarefree moduli and \(g(l)=\nu(l)/l\), then the residue-count error at \([l,m]\), multiplied by the weights, is at most
\[
 \frac{\nu([l,m])}{g(l)g(m)}=\frac{lm}{\nu((l,m))}\le lm.
\]
Thus summing over \(l,m\le z\) gives the asserted error. For the main term the sieve denominator is
\(\gg(\log z)^2/F(d)\), where \(F(d)=\prod_{p\mid d}(1-2/p)^{-1}\), once \(z\) exceeds an absolute constant. To verify uniformity, consider the Euler-product weights supported on admitted primes at most \(z^\gamma\) for a sufficiently small absolute \(\gamma>0\). Their expected log product is at most \(2\sum_{p\le z^\gamma}\log p/p=O(\gamma\log z)\), independently of the omitted primes dividing \(d\). At least half the weight therefore lies on moduli at most \(z\). The product without omissions is \(\gg(\log z)^2\) by Mertens' estimate, and omitting primes of \(d\) reduces it by at most \(F(d)\).

The block charge after deleting the exceptional rows is at most
\[
 O\left(\frac{1}{(\log z)^2}\sum_{d}\frac{F(d)}d
                +Z^{-1/2}\right).
\]
Here the summed error is \(O(z^{s+4}/Z)=O(Z^{-1/2})\), since \((s+4)/(8(s+1))\le1/2\) for every \(s\ge0\). The deletion error \(z/Z\) is smaller. Set
\[
 \mu=\sum_{\substack{r\le p\le z\\p\ {\rm odd\ prime}}}\frac1{p-2}.
\]
If there is no restriction on the least repeated base, omit the condition \(r\le p\). Since \(F(d)/d=\prod_{p\mid d}(p-2)^{-1}\), the sum over \(d\) is at most \(\sum_{j=0}^s\mu^j/j!\). This gives the uniform bound
\[
 O\left(\frac{(s+1)^2}{(\log Z)^2}
                  \sum_{j=0}^s\frac{\mu^j}{j!}+Z^{-1/2}\right).
 \tag{1}
\]
The bound only requires \(Z^{1/[8(s+1)]}\) to exceed the absolute cutoff for the denominator comparison.

## Supports fixed in size or growing with the row

For fixed \(s\), (1) gives tail charge
\[
 O_s\left(\frac{(1+\log\log H)^s}{\log H}\right)
\]
above \(H\), even if the transfer prime sets differ between every group and between solutions. Indeed [Mertens' theorem](https://doi.org/10.1016/0022-314X(74)90032-8) gives \(\mu\le\log\log Z+O(1)\), since \(\sum_p|(p-2)^{-1}-p^{-1}|\) converges. Summing (1) over dyadic \(Z\ge H/2\) proves the bound.

More generally, for each fixed \(0<c<1\), the rows with
\[
 \omega(D_w)\le c\log\log(x+1)
\]
in their own groups have uniformly vanishing tail charge. Choose \(c'\) strictly between \(c\) and \(1\), and use \(s=\lfloor c'\log\log Z\rfloor\) in each sufficiently large block. This covers the row-dependent cutoff and still gives \(z\to\infty\). With \(U=\log\log Z+O(1)\) an upper bound on \(\mu\), one has \(U\ge s\) for large \(Z\) and
\[
 \sum_{j=0}^s\frac{\mu^j}{j!}
 \le (s+1)(\mathrm e U/s)^s
 =(\log Z)^{c'(1-\log c')+o(1)}.
\]
The exponent \(c'(1-\log c')<1\), so (1) is summable on the dyadic scales even after its \((s+1)^2\) factor. Thus arbitrarily thin individual supports cannot sustain a nonvanishing tail even if their union is unrestricted.

There is also a separate sufficient condition on the union of supports. If that union \(S\) has \(\sum_{p\in S}1/p\le M\) uniformly, delete unique-simple exceptions with \(z=Z^{1/8}\). At odd \(p\le z\) outside \(S\), sift both zero and minus one. At primes in \(S\), sift only zero. The same denominator proof gives
\(\gg(\log z)^2\exp(-M)\). Indeed the Euler-factor ratio
\((p-2)/(p-1)\) for dropping the second residue has logarithm
\(-1/p+O(1/p^2)\). The resulting tail charge is
\(O(\exp(M)/\log H)\). This condition permits unbounded support
cardinality.

In particular, suppose the binary transfer \(D=D_{2^a}>1\)
has least prime factor \(r_D\) and its support has reciprocal sum
at most \(M\). The binary forest through \(r_D-2\) is pure.
The binary group identity and the
[pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests)
then give
\[
 \frac{D}{2^{\lfloor\log_2 D\rfloor}}
 \le (2-\eta)(1+2^{-a})
       \exp\!\left(O\!\left(\frac{\exp(M)}{\log r_D}\right)\right).
\]
Here the tail estimate uses only the binary group's transfer
support. When \(M\) is bounded and \(r_D\) tends to infinity,
this keeps the mantissa uniformly below two, independently of
the supports and exponents at the other origins.

## A linear support bound at the least repeated base

Let \(r\) be the least repeated odd prime. If each selected group has at most \(s\) distinct primes in its transfer, the combined charge of its simple rows \(x>r-2\), summed over the selected groups, is
\[
 O\!\left(\frac{s+1}{\log r}+r^{-1/2}\right),
 \tag{2}
\]
with an absolute constant. In particular, if \(s=\max_w\omega(D_w)\) over all origin groups of a unitary perfect number, then
\[
 s+1\gg\log r,\qquad r\le\exp(O(s+1)).
 \tag{3}
\]

### Sifting a random set of receiving primes

In a dyadic block starting at \(Z\), use sieve support \(z=Z^{1/8}\) and fix \(y=z^\gamma\) for a sufficiently small absolute \(0<\gamma<1\). Delete the simple rows with an odd factor \(p\le y\) of \(x+1\) outside their own group's transfer support, as in the proof of (1). The deletion costs at most \(y/Z\). The remaining rows have no odd factor of \(x+1\) below \(r\) through the sieve cutoff \(y\), and have at most \(s\) distinct such factors in \([r,y]\).

Forbid the residue zero at every odd sieve prime. Also forbid the residue minus one at every odd prime \(p\le y\) with \(p<r\), and independently select each odd prime in \([r,y]\) to forbid minus one with probability \(\lambda=1/(s+2)\). Each remaining simple row passes this random sieve with probability at least \((1-\lambda)^s\ge\exp(-1)\). Consequently its total charge, summed over the remaining rows, is at most \(\mathrm e\) times the expected charge of all sifted integers in the block.

For any outcome of the random choices, let \(T\) be the odd primes at which minus one is forbidden. The quadratic sieve in the proof of (1) gives a charge bound
\[
 \ll \frac{1}{\log Z}\exp\!\left(-\sum_{p\in T}\frac1p\right)+Z^{-1/2}.
 \tag{4}
\]
Indeed, put \(\nu(p)=1+\mathbf1_{p\in T}\) for odd primes. For the sieve denominator, use the product over odd primes up to \(y\) with local inclusion probability \(\nu(p)/p\). Its expected logarithmic size is \(\sum_{p\le y}\nu(p)\log p/p=O(\gamma\log z)\), so at least half the product weight lies on moduli at most \(z\) if \(\gamma\) is small enough. The resulting denominator is
\[
 \gg \prod_{3\le p\le y}(1-\nu(p)/p)^{-1}
 \gg \log Z\exp\!\left(\sum_{p\in T}\frac1p\right).
\]
For the second inequality, apply Mertens' estimate for the factors with one forbidden residue. The extra multiplier at a prime in \(T\) is \((p-1)/(p-2)\ge\exp(1/p)\). The residue errors with the quadratic weights sum to \(O(z^4)\), by the same calculation with \(\nu\) as in (1). Dividing by \(Z\) gives (4).

If \(y<r\), all odd primes up to \(y\) are in \(T\), so the expected main term is \(O((\log Z)^{-2})\). For \(y\ge r\), independence gives
\[
 \begin{aligned}
 \mathbb E\exp\!\left(-\sum_{p\in T}\frac1p\right)
 &=\exp\!\left(-\sum_{3\le p<r}\frac1p\right)
      \prod_{r\le p\le y}(1-\lambda+\lambda e^{-1/p})\\
 &\ll\frac1{\log r}\left(\frac{\log r}{\log y}\right)^\lambda.
 \end{aligned}
\]
In the product, \(1-\lambda+\lambda e^{-1/p}\le\exp(-\lambda/p+O(\lambda/p^2))\). The convergent errors and Mertens' estimate are uniform in \(r,y,\lambda\).

For dyadic \(Z=2^m\) with \(y\ge r\), the main terms of (4) are therefore bounded by
\[
 \ll \frac{1}{\log r}\sum_{m\ge M_0}\frac1m
                   \left(\frac{M_0}{m}\right)^\lambda
 \ll\frac{1}{\lambda\log r},
 \qquad M_0=\frac{8\log r}{\gamma\log 2}.
\]
The sum uses integer \(m\) and is bounded by an integral from \(M_0\) plus the initial term. The blocks with \(y<r\) and \(Z\ge(r-2)/2\) contribute \(O(1/\log r)\) by summing \((\log Z)^{-2}\). The dyadic sums of the sieve error and deletion charge are \(O(r^{-1/2})\). This proves (2) for sufficiently large \(r\), and the trivial bound \(\log 2\) for the total charge absorbs the finitely many smaller \(r\).

### Consequences for all origin groups

The simple prefix through \(r-2\) is a pure forest, since its odd successor factors are all below \(r\) and have simple columns. Its abundance is at most \(2-\eta\), by the [pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). The repeated components have total log abundance \(O(1/r)\). The binary factor tends to one as \(r\) grows, since \(D_{2^a}>1\) when repeated groups exist and \(r\le D_{2^a}\le 2^a+1\). The omitted simple rows must therefore contribute a fixed positive log abundance for large \(r\). Their log abundance is at most twice their charge. Applying (2) to all groups proves (3).

Taking an origin with \(\omega(D_w)=s\) gives \(D_w\ge r^s\). In particular \(D_w\ge\exp(c(\log r)^2)\) for some absolute \(c>0\) and all sufficiently large \(r\). If this is the binary origin, then \(a\gg(\log r)^2\). If it is a repeated odd origin \(p^e\), the group inequality \(D_w<p^e\) gives \(e\log p\gg(\log r)^2\). These bounds leave open the case of growing transfer support.
