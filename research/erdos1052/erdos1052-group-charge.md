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
(gg(log z)^2exp(-M)). Indeed the Euler-factor ratio
((p-2)/(p-1)) for dropping the second residue has logarithm
(-1/p+O(1/p^2)). The resulting tail charge is
(O(exp(M)/log H)). This condition permits unbounded support
cardinality.

In particular, suppose the binary transfer (D=D_{2^a}>1)
has least prime factor (r_D) and its support has reciprocal sum
at most (M). The binary forest through (r_D-2) is pure.
The binary group identity and the
[pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests)
then give
[
 rac{D}{2^{lfloorlog_2 D
floor}}
 le (2-eta)(1+2^{-a})
       expleft(Oleft(rac{exp(M)}{log r_D}
ight)
ight).
]
Here the tail estimate uses only the binary group's transfer
support. When (M) is bounded and (r_D) tends to infinity,
this keeps the mantissa uniformly below two, independently of
the supports and exponents at the other origins.

## An explicit tail bound at the least repeated base

Let \(r\) be the least repeated odd prime. If all selected groups have at most \(s\) transfer primes, their simple rows \(x>r-2\) have combined charge
\[
 O\left(\frac{(s+1)^2}{\log r}+r^{-1/2}\right).
 \tag{2}
\]
It suffices to prove (2) for \(r\) large and \(s+1\le\sqrt{\log r}\), as the charge of all rows in a unitary perfect number is at most \(\log2\). This condition on \(s\) ensures \(z\) is uniformly large in every dyadic block \(Z\ge(r-2)/2\).

Write \(Z=2^m\) and \(M_0=8(s+1)\log r/\log2\). For \(m<M_0\) there are no eligible odd primes in \([r,z]\), so \(\mu=0\) in (1), with the sum equal to one. The main terms of these blocks sum to \(O((s+1)^2/\log r)\). For \(m\ge M_0\), Mertens' estimate gives
\[
 \mu\le \log(m/M_0)+C
\]
for a fixed absolute \(C>0\). For each \(j\ge0\),
\[
 \sum_{m\ge M_0}\frac{(\log(m/M_0)+C)^j}{m^2j!}
 \ll \frac1{M_0}\int_0^\infty
          e^{-u}\frac{(u+C)^j}{j!}\,du
 \le \frac{\exp(C)}{M_0}
\]
with absolute implied constants. For the sum-to-integral comparison, on \([m,m+1]\) the numerator is nondecreasing and \(t^{-2}\ge m^{-2}/4\); the substitution \(u=\log(t/M_0)\) then gives the integral. The final bound follows by shifting \(u\) by \(C\) and extending the gamma integral to start at zero. Summing over \(j\le s\) and multiplying by \((s+1)^2\) gives \(O((s+1)^3/M_0)=O((s+1)^2/\log r)\). The geometric sum of the \(Z^{-1/2}\) errors gives \(O(r^{-1/2})\).

Take all origin groups and set \(s=\max_w\omega(D_w)\). The simple prefix through \(r-2\) is a pure forest, since its odd successor factors are smaller than \(r\) and all their columns, if present, are simple. Its abundance is at most \(2-\eta\) for the fixed positive [pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). The repeated components have total log abundance \(O(1/r)\). The binary factor also tends to one as \(r\) grows, because the binary transfer \(D_{2^a}\) exceeds one when repeated groups exist and is supported at primes at least \(r\), while \(D_{2^a}\le2^a+1\). The log abundance of the remaining simple rows is at most twice their charge. Since the full abundance equals two, (2) must contribute a fixed positive amount for all sufficiently large \(r\). Accordingly
\[
 s+1\gg\sqrt{\log r},
 \qquad\text{or equivalently}\qquad
 r\le\exp(O((s+1)^2)).
\]
In particular a fixed bound on the number of receiving primes in each origin's transfer bounds the least repeated prime, regardless of the total receiving support across different groups. The argument does not bound the full set of repeated primes or the dyadic exponent.
