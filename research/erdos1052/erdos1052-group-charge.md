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


## Concentration in individual successors

Let \(e_q=v_q(n)\) and write \(V_B=\{q\text{ odd prime}:e_q>q^B\}\), where \(B\ge1\) is an integer. There are absolute constants \(c,\delta>0\) such that, for all sufficiently large least repeated odd primes \(r\) and all \(1\le B\le r^c\), the simple rows \(x>r-2\) satisfying
\[
 \#\{q\in V_B:q\mid x+1\}>c\log r
 \tag{5}
\]
have combined charge at least \(\delta\). In particular the required contribution from many transfer primes cannot be realised solely by distributing those primes over rows with few high-capacity receivers each.

To prove this, fix a nonnegative integer \(s\) and restrict to the rows having at most \(s\) distinct factors from \(V_B\) in \(x+1\). In a dyadic block \(Z\le x<2Z\) use the sieve support from (4). Write \(y_0=Z^\kappa\) for its Euler-product cutoff with the same small absolute \(\kappa=\gamma/8\), and set \(y_1=Z^{\kappa/(B+1)}\). Neither cutoff is rounded. Delete rows with a factor \(q<r\), \(q\le y_0\), in \(x+1\), or with a factor \(q\notin V_B\), \(q\le y_1\). The exact incoming balance bounds the number of deleted rows by
\[
 y_0+\sum_{q\le y_1}q^B\le y_0+y_1^{B+1}=2y_0.
\]
The sum is over odd primes and can be empty. For the first term, the capacity of an odd prime below \(r\) is at most one. For the second, the bound is used only for primes outside \(V_B\), each of which can receive from at most \(q^B\) distinct rows.

Forbid zero at all odd primes through \(y_0\) and minus one at odd primes \(q<r\) through \(y_0\). Independently forbid minus one at every odd prime in \([r,y_1]\) with probability \(\lambda=1/(s+2)\). Each row left after deletion passes with probability at least \((1-\lambda)^s\ge e^{-1}\). Formula (4) and its expectation argument now give block charge bounded, apart from \(O(Z^{-1/2})\), by a constant times
\[
 \begin{cases}
 (\log Z)^{-2}, & y_0<r,\\
 (\log Z\log r)^{-1}, & y_0\ge r>y_1,\\
 (\log Z\log r)^{-1}(\log r/\log y_1)^\lambda, & y_1\ge r.
 \end{cases}
\]
All bounds are uniform in \(B,s\), since the deterministic sieve includes the zero residue through \(y_0\) in all three ranges. In particular there is no need for \(y_1\) to exceed any fixed threshold in the second range. Sum over dyadic blocks starting at \(Z\ge(r-2)/2\). The first range contributes \(O(1/\log r)\). In the middle range the block index \(m=\log_2 Z\) runs from \(m_0=\log r/(\kappa\log 2)\) to \((B+1)m_0\), so its contribution is \(O((1+\log(B+1))/\log r)\). In the last range, integrating from \((B+1)m_0\) gives \(O(1/(\lambda\log r))\), since \(\log r/\log y_1=(B+1)m_0/m\). The summed errors contribute \(O(r^{-1/2})\). Thus the restricted rows have total charge
\[
 O\left(\frac{s+1+\log(B+1)}{\log r}+r^{-1/2}\right).
 \tag{6}
\]
The pure-forest gap gives a fixed positive lower bound on the total charge above \(r-2\), as in the proof of (3). Taking \(s=\lfloor c\log r\rfloor\) and \(B\le r^c\) with \(c\) sufficiently small proves (5).

Each row in (5) has \(x+1\ge 2 r^{\lfloor c\log r\rfloor+1}\). Thus this part of the abundance requires at least \(2\delta r^{\lfloor c\log r\rfloor+1}\) distinct simple rows. The dyadic balance gives at most \(a+1\) simple rows, yielding \(\log(a+1)\gg(\log r)^2\). This last inequality concerns the total budget. The row statement also locates where a positive amount of that budget is spent, and applies simultaneously to every \(B\) in the stated range.

### Reciprocal mass of the receivers

The rows in (5) themselves must collectively use a large set of primes from \(V_B\). More generally take any selected set of simple rows \(x>r-2\). Let \(S\) be the union of the primes from \(V_B\) dividing their successors, and \(M=\sum_{q\in S}1/q\). Use the same deletions. Deterministically forbid minus one at all primes \(q<r\) through \(y_0\), and at all primes \(r\le q\le y_1\) outside \(S\). The first two ranges have the same bounds as above. In the last range the charge from (4) is at most
\[
 \frac{C(B+1)}{(\log Z)^2}
 \exp\!\left(\min\left\{M,\log\frac{\log y_1}{\log r}+C'\right\}\right)
 +O(Z^{-1/2}),
\]
by Mertens' estimate for the reciprocal sum of all primes in \([r,y_1]\). Put \(m_1=(B+1)m_0\). Up to absolute constants the dyadic sum is bounded by the integral of
\(\min(e^M,m/m_1)/m^2\) from \(m_1\) to infinity, times \(B+1\). The integral equals \((M+1)/m_1\), by splitting at \(m_1e^M\). The decreasing majorant controls the sum as well, including its first term. Hence the selected charge is
\[
 O\left(\frac{M+1+\log(B+1)}{\log r}+r^{-1/2}\right).
 \tag{7}
\]
For \(B\le r^c\) with \(c\) further decreased if necessary, (7) for the rows in (5) gives \(M\gg\log r\). This applies to the actual high-capacity receivers of the rows carrying the charge.

The conclusion still holds for the union truncated at \(a^{2\kappa/(B+1)}\). Indeed rows \(x>a^2\) contribute at most \((a+1)/a^2\), so restricting (5) to \(x\le a^2\) preserves a fixed positive charge for large \(r\). All \(y_1\) in those blocks are at most \(a^{2\kappa/(B+1)}\). By Mertens' estimate the largest of the truncated receivers is at least \(\exp((\log r)r^{c'})\) for some absolute \(c'>0\). Since its exponent exceeds \(q^B\), this supplies both a lower bound on the available dyadic budget and an actual incidence between a simple row and a repeated component with a large exponent.


## Concentration at receivers with highly divisible exponents

Fix an integer \(h\ge0\), and put \(H=\{q\in V_B:2^{h+1}\mid e_q\}\). There are constants \(c_h,\delta_h>0\) such that, if \(r\) is sufficiently large and \(1\le B\le r^{c_h}\), then
\[
 \sum_{\substack{r-2<p\le a^2,\ p\mid n,\ p\text{ odd prime}\\
         j=v_2(e_p)\le h\\
         \#\{q\in H:q\mid p^{2^j}+1\}>c_h\log r}}
 \frac1p\ \ge\ \delta_h.
 \tag{8}
\]
The sum uses the bases of the source components. Some of these source components may themselves have exponent greater than one. Every receiver counted in (8) receives an actual valuation from the source since \(p^{2^j}+1\mid p^{e_p}+1\).

Write \(L=V_B\setminus H\), a subset of the source classes \(0\le j\le h\). Consider blocks through the one containing the least prime \(t\le a^2\) at which the cumulative reciprocal mass of \(L\) exceeds one, or all blocks through \(a^2\) if there is no such prime. On these blocks apply the mixed polynomial sieve to sources with at most \(k\) distinct factors from \(H\) in \(p^{2^j}+1\). Take the same two cutoffs as for (6), decreasing \(\kappa\) as a function of \(h\) if necessary. Delete using the actual incoming capacities for \(q<r\) through \(y_0\) and for \(q\notin V_B\) through \(y_1\), so the total exception count is still at most \(2y_0\). Forbid the root zero through \(y_0\). Forbid all roots of \(u^{2^j}+1\) at primes \(q<r\) through \(y_0\), and at all primes \(q\in[r,y_1]\setminus L\) independently with probability \(\lambda=1/(k+2)\). A selected source has probability at least \(e^{-1}\) of surviving, since after deletion only primes of \(H\) can be selected among its polynomial factors.

For \(d=2^j\), the added number of roots at \(q\) is \(d\) if \(q\equiv1\bmod 2d\), and zero otherwise. The expected sieve main term is bounded using the weighted reciprocal sum of the primes at which the additional roots are forbidden, with weight \(d/q\) on this progression. For the deterministic part of the sum, Mertens' estimate for that progression gives the same main term as before, since \(d/\varphi(2d)=1\). For the random part,
\[
 1-\lambda+\lambda e^{-d/q}\le\exp(-\lambda d/q+O_h(\lambda/q^2)).
\]
Omitting primes of \(L\) with cumulative mass at most one costs at most a factor \(\exp(2^h)\). The quadratic-sieve denominator and error calculation apply to these root counts, using \(O_h(\log y_0)\) for the expected log product of admitted moduli. Accordingly the three block bounds used for (6) hold with constants depending on \(h\), with reciprocal weight \(1/p\) in place of \(1/(p+1)\). Over all blocks up to the crossing their sum, including errors and all classes \(j\le h\), is
\[
 O_h\left(\frac{k+1+\log(B+1)}{\log r}+r^{-1/2}\right).
 \tag{9}
\]

Choose \(k=\lfloor c_h\log r\rfloor\) and \(B\le r^{c_h}\), so (9) is smaller than both \(1/2\) and one quarter of the fixed positive simple tail supplied by the pure-forest gap. If the reciprocal mass of \(L\) first exceeds one at a prime \(t\le a^2\), then every block through the one containing \(t\) has \(y_1<Z\le t\). Those blocks all obey the sieve condition. All members of \(L\) up to \(t\) are source bases above \(r-2\). Their reciprocal mass exceeds one and the sources with at most \(k\) factors from \(H\) contribute less than \(1/2\). Otherwise the sieve applies through \(a^2\). It then bounds the light part of the simple rows, which are all in class \(j=0\) and whose total reciprocal weight between \(r-2\) and \(a^2\) has a positive absolute lower bound. This proves (8) in both cases.


### Prescribed residue classes of receivers

The proof of (8) works even if each counted receiver must lie in one specified progression. Fix a modulus \(m\ge1\) and a reduced residue \(b\bmod m\) such that \(b\equiv1\bmod\gcd(m,2^{h+1})\). In (8) one may replace \(H\) inside the factor count by its subset \(q\equiv b\bmod m\), allowing the constants to depend on \(m,h\). One may also count only the receivers \(q\le y_1\) of each source block. This puts every counted receiver below \(a^{2\kappa/(B+1)}\).

Indeed, keep the same deterministic restrictions below \(r\). In the random restriction on \([r,y_1]\setminus L\), consider only primes \(q\equiv b\bmod m\). In a source class \(j\), the additional roots occur on the intersection with \(q\equiv1\bmod 2^{j+1}\). The compatibility assumption makes this a reduced residue class modulo \(\operatorname{lcm}(m,2^{j+1})\). With the multiplicity \(d=2^j\), its weighted reciprocal sum on \([r,y_1]\) equals
\[
 \rho_j \log\frac{\log y_1}{\log r}+O_{m,h}(1),
 \qquad
 \rho_j=\frac{2^j}{\varphi(\operatorname{lcm}(m,2^{j+1}))}>0.
\]
Use the same random acceptance estimate for sources with at most \(k\) relevant factors through \(y_1\). The first two ranges of the block estimate are unchanged. In the last range replace \(\lambda\) by \(\lambda\rho_j\), which only changes the constants after summation. Consequently (9) holds with constants depending on \(m,h\) and with the refined factor count. The first crossing argument is unchanged because it bounds the reciprocal weight of the light source bases, regardless of which receivers define that condition.

The actual receivers of the resulting heavy sources in this progression have reciprocal mass \(\gg_{m,h}\log r\). To see this, restrict to the heavy sources in the included blocks (and to \(p\le t\) in the crossing case), whose reciprocal weight is bounded below. Let \(S\) be the union of their counted receivers and \(M=\sum_{q\in S}1/q\). Sieve this set of sources again, now deterministically forbidding the extra roots at primes in \([r,y_1]\) in the progression outside \(L\cup S\). The same deletion bound applies. The omitted progression weight is at most \(2^h(M+1)\) and at most \(\rho_j\log(\log y_1/\log r)+O_{m,h}(1)\). In the last range, with \(u=\log(\log Z/\log Z_1)\) and \(Z_1=r^{(B+1)/\kappa}\), the block sum is bounded by the constant \(O_{m,h}(1/\log r)\) times
\[
 \int_0^\infty \exp\bigl(-\rho_j u+\min(2^h(M+1),\rho_j u)\bigr)\,du
 =\frac{2^h(M+1)+1}{\rho_j}.
\]
The block majorant is decreasing in \(\log Z\), so the initial block term obeys the same bound. The first two ranges cost \(O_{m,h}((1+\log(B+1))/\log r)\), as before. Comparing with the positive weight of the heavy sources proves \(M\gg_{m,h}\log r\) once the constant in \(B\le r^{c_{m,h}}\) is chosen sufficiently small.

For \(h=0\) this applies to every reduced residue class, including \(q\equiv3\bmod4\) with \(e_q\) even. For arbitrary fixed \(h\) it applies to every reduced residue class of every fixed odd modulus. The same positive-weight set of sources can be required to meet the
factor count in every progression of a fixed finite compatible list.
The first crossing of \(L\) is common to the list. Sum (9) over
the progressions to bound the weight of sources that are light
in at least one of them, then take \(c\) small enough for this
sum. The deterministic re-sieve applies to each progression on
that common set of heavy sources.

Every counted edge also has \(q\le y_1\le p^{\kappa/(B+1)}\).
In particular, choosing \(B\) to be a small positive power of \(r\)
forces receivers with logarithmic size much smaller than the source's.
If \(k=\lfloor c_{m,h}\log r\rfloor+1\), the counted prime factors
have product at least \(r^k\) and divide \(p^{2^j}+1\), so each heavy
source has \(p\ge (r^k/2)^{1/2^h}\). Their positive reciprocal
weight implies there are at least
\(\delta_{m,h}(r^k/2)^{1/2^h}\) such sources. Thus a uniform bound
on the number of sources with these incidences, or a fixed positive
lower bound on \(\log q/\log p\) on such edges, would bound \(r\).
