# Binary forest abundance under bounded reciprocal receiving support

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(F\) be the simple odd rows reachable from \(2^a+1\) without crossing a repeated odd base. Write \(D=D_0D_1\) for the total transfer into repeated bases, with \(D_0\) paid directly by the binary row and \(D_1\) paid by rows of \(F\). Set \(S=\{q:q\text{ prime},\ q\mid D_1\}\). The primes in \(S\) may vary and their transfer valuations are unrestricted. Direct-only recipients in \(D_0\) are unrestricted as well. Assume only
\[
 \sum_{q\in S}\frac1q\le M.
\]
There is an absolute effective constant \(K\) such that for every \(T\ge3\),
\[
 \sum_{p\in F,\ p>T}\log(1+1/p)\le\frac{K e^{2M}}{\log(3+T)}. \tag{1}
\]
This localises the bounded-reciprocal-mass hypothesis in the [rough-terminal sieve](erdos1052-rough-terminal-sieve.md) to the support of the indirect binary transfer. The earlier uniform bound there assumes a reciprocal bound for the set of all repeated bases and controls the entire odd abundance. The present bound concerns the binary simple forest, allowing unbounded reciprocal mass among repeated bases outside \(S\). It also extends the squarefree-transfer tail without a cap on any valuation of \(D\).

## A uniform prime-pair sieve

Let \(B\ge2\) be even. For any set of odd primes \(V\) put \(J(V)=\prod_{q\in V}(1-2/q)^{-1}\), and let \(V_B\) be the odd prime divisors of \(B\). Uniformly in \(B\),
\[
 \#\{u:Z<u\le2Z,\ u\text{ and }Bu-1\text{ prime}\}
 \ll J(V_B)Z/(\log(3+Z))^2\qquad(Z\ge2).
 \tag{2}
\]
Here is a direct proof based on the Selberg quadratic form in the rough-terminal sieve. Set \(z=\lfloor Z^{1/8}\rfloor\), and let \(\mathcal D\) be the odd squarefree integers through \(z\) with no prime factor dividing \(B\). For a squarefree \(l\) supported on the same permitted primes, including least common multiples of two members of \(\mathcal D\), the number of integers in \((Z,2Z]\) satisfying \(l\mid u(Bu-1)\) equals \(Zg(l)+O(2^{\omega(l)})\), where \(g(l)=2^{\omega(l)}/l\). This follows because at each permitted prime the two forbidden residues are distinct.

Put \(h(l)=\prod_{p\mid l}(p-2)/2\) and \(G=\sum_{l\in\mathcal D}1/h(l)\). Define \(y_j=\mu(j)/(Gh(j))\) for \(j\in\mathcal D\). For \(d\in\mathcal D\) choose the real sieve weights by
\[
 g(d)\lambda_d=\sum_{j\in\mathcal D,\ d\mid j}\mu(j/d)y_j.
\]
The set \(\mathcal D\) is divisor-closed, so Möbius inversion gives \(\lambda_1=1\) and \(\sum_{d\in\mathcal D,\ j\mid d}g(d)\lambda_d=y_j\). Using \(1/g((d,e))=\sum_{j\mid(d,e)}h(j)\), the main quadratic form is
\[
 \sum_{d,e\in\mathcal D}\lambda_d\lambda_e g([d,e])
 =\sum_{j\in\mathcal D}h(j)y_j^2=1/G.
\]
As \(|g(d)\lambda_d|\le1\), the total residue-count error is \(O(\sum_{d,e\le z}de)=O(z^4)\). For each prime pair counted on the left of (2), the inner divisor sum \(\sum_{d\mid u(Bu-1)}\lambda_d\) equals one because both primes exceed \(z\). Summing its square over the interval proves an upper bound \(Z/G+O(z^4)\).

To bound \(G\) below, let \(G_0\) be the same sum with all odd primes permitted. For \(t=\lfloor\sqrt z\rfloor\), put \(J=\sum_{u\le t,\ u\text{ odd}}1/u\). Among pairs of odd integers \(u,v\le t\) weighted by \(1/(uv)\), the conditions \(p^2\mid u\), \(p^2\mid v\) and \(p\mid (u,v)\) remove a total weight at most \(3J^2\sum_{p\ge3}p^{-2}\le5J^2/6\). The last inequality follows by bounding the sum over all odd integers at least three by \(1/9+1/6\). The remaining pairs have coprime squarefree coordinates. Their product \(m=uv\) contributes at most \(2^{\omega(m)}/m\le1/h(m)\) to that pair sum. Thus \(G_0\ge J^2/6\gg(\log(3+z))^2\) for sufficiently large \(z\). Splitting each squarefree integer into the part supported on odd divisors of \(B\) and its complementary part gives
\[
 G_0\le G\prod_{p\mid B,\ p>2}\left(1+\frac{2}{p-2}\right)=G J(V_B).
\]
This proves (2), adjusting the constant for bounded \(Z\). Dyadic summation gives the uniform reciprocal consequence
\[
 \sum_{u>Y,\ u,\,Bu-1\text{ prime}}\frac1u
 \ll\frac{J(V_B)}{\log(3+Y)}\qquad(Y\ge1). \tag{3}
\]
The indices of the dyadic intervals contribute a convergent tail of inverse squares. Bounded intervals, including \(u=2\) when present, are absorbed in the constant.

The same proof allows any odd primes \(V\) to be omitted from the sieve, with the factor \(J(V\cup V_B)\), and applies to an interval \([1,Y]\). In this form the count of integers \(u\le Y\) with no prime divisor of \(u(Bu-1)\) among the permitted primes through \(z\) is
\[
 \ll J(V\cup V_B)Y/(\log(3+z))^2+z^4. \tag{4}
\]
All estimates below use
\[
 J(S)\ll e^{2M},
\]
since \(-\log(1-2/q)=2/q+O(q^{-2})\) uniformly for \(q\ge3\). The sum of the quadratic errors is absolutely bounded.

## Charged simple rows

A row is charged if it pays a repeated prime. For a charged row \(p\), write
\[
 p+1=2^c d\prod_{j=1}^k r_j,
\]
where \(c\ge1\), \(d>1\) is supported on \(S\), and the \(r_j\) are its simple children. Each simple child has one supplying row in the full unitary divisor sum. Write \(\mathcal U_S\) for the positive integers supported on \(S\), including 1, and \(J(d)=J(\{q:q\mid d,\ q\text{ prime}\})\). Keeping the individual correction from the prime-pair sieve gives the Euler product
\[
 \sum_{d\in\mathcal U_S}\frac{J(d)}d
 =\prod_{q\in S}\left(1+\frac{1}{(1-2/q)(q-1)}\right)\ll e^M. \tag{5}
\]
The logarithm of each local factor is \(1/q+O(q^{-2})\) uniformly for odd primes. This is where the moving support enters the one-child estimate.

**Zero simple children.** Count candidate terminal primes in \(P<p\le2P\) with \(p+1=2^c d\) and \(d\in\mathcal U_S\). For \(2^c\le\sqrt P\), use (4) with \(B=2^c\), omit \(S\), take \(Y=(2P+1)/2^c\), and set \(z=\lfloor P^{1/16}\rfloor\). The integer \(d\) has no permitted prime factor and \(p>z\) is prime, so each actual candidate passes. Summing over these \(c\) gives \(O(J(S)P/(\log P)^2+P^{1/4}\log P)\). For \(2^c>\sqrt P\), the trivial count of positive \(d\le(2P+1)/2^c\), summed geometrically over these \(c\), is \(O(\sqrt P)\). For large \(P\) the total is \(O(e^{2M}P/(\log P)^2)\), with the constant adjusted to cover small \(P\). Divide by \(P\) and sum over dyadic intervals above \(T\) to obtain \(O(e^{2M}/\log(3+T))\).

**One simple child.** Write \(p=2^c d r-1\) with \(r\) simple. There are at most \(\sqrt T\) rows with \(r\le\sqrt T\), since distinct rows have distinct simple children. Among \(p>T\) they contribute at most \(T^{-1/2}\). For \(r>\sqrt T\), apply (3) to \(r,2^c d r-1\). With the multiplicative factor \(2/(2^c d)\), its contribution for fixed \(c,d\) is \(O(2^{-c}J(d)/(d\log(3+T)))\). Sum by (5) to get \(O(e^M/\log(3+T))\), with no separate treatment needed for large \(c\).

**At least two simple children.** Select two distinct simple children \(r,s\) from each such row. Every selected child occurs at most once in the entire collection. The rows with either selected child at most \(\sqrt T\) contribute \(O(T^{-1/2})\) above \(T\). For the others, \(p+1\ge2rs\) gives \(1/p\le1/(rs)\). Cauchy–Schwarz and the sums of \(j^{-2}\) over integers \(j>\sqrt T\) give altogether \(O(T^{-1/2})\).

Thus the sum of \(1/p\) over charged rows \(p>T\) is \(O(e^{2M}/\log(3+T))\).

## From charged rows to the whole binary forest

On a simple upward path from child \(p\) to parent \(y\), \(y+1\ge2p\), so \(y-1\ge2(p-1)\). The row \(p\) and its ancestors have total logarithmic abundance at most \(2/(p-1)\). For a charged row above \(T\) sum this bound by the charged-tail result. For a charged row at most \(T\), the portion of its ancestor path above \(T\) starts at a row larger than \(T\) and contributes \(O(1/T)\). There are at most \(\pi(T)\ll T/\log(3+T)\) such starting rows to account for. Multiple counting of ancestor rows increases the bound.

Remove the charged rows and all their ancestors from the forest. The remaining rows retain all their simple children and send no repeated payments. Each remaining row is on an ancestor path from a terminal prime whose successor is a power of two. The terminals at most \(T\) have at most \(\log_2(T+1)\) distinct exponents and each contributes \(O(1/T)\) in its path above \(T\). The terminal values above \(T\) contribute \(O(1/T)\) in total to their paths, by summing \(2/(2^j-2)\) over the possible distinct exponents \(j\). This proves (1).

## A consequence when the binary-simple abundance approaches two

Let \(C\) be the dyadic cost of \(F\), \(b=a+1-C\) the residual cost, and \(G_*=2^b-D\). Suppose \(D>1\), so the residual contains a repeated row and \(G_*>0\). Exact cancellation gives
\[
 A_F=\prod_{p\in F}(1+1/p)=\frac{2^C D}{2^a+1}<2,
 \qquad
 2-A_F=\frac{2^C G_*+2}{2^a+1}<2G_*/D+\frac{2}{2^a+1}.
\]
Set \(\eta=1/17{,}645{,}000{,}000\). If a nonempty finite squarefree set of odd primes contains every odd prime factor of each of its successors, each such prime is supplied at most once counting multiplicity, and the set has abundance below two, the abundance is at most \(2-\eta\). This is [Hargrave's Theorem A](https://zenodo.org/records/24734755). The empty set obeys the same bound.

Choose an effective \(T_0=T_0(M)\) with \(K e^{2M}/\log(3+T_0)\le\eta/8\). If no row at most \(T_0\) is charged, the prefix of \(F\) through \(T_0\) is such a closed squarefree set, since a simple child is smaller than its parent and each simple receiving prime has capacity one. Its abundance is below two because it is at most \(A_F<2\). Formula (1) would then give \(A_F\le(2-\eta)e^{\eta/8}<2-\eta/2\). Consequently, whenever \(2-A_F<\eta/2\), some simple row at most \(T_0\) in the binary forest pays a repeated base \(q\le(T_0+1)/2\). The full row at that repeated base satisfies \(q^{e_q}\ge D/G_*\), since the entire residual abundance is \(2^b/D=1+G_*/D\).

In particular, on any family with \(a\to\infty\), bounded \(M\), and \(G_*/D\to0\), a bounded receiving base is paid indirectly by the binary forest. If instead the least base in \(S\) tends to infinity while \(M\) stays bounded, then for all sufficiently large \(a\) the same argument gives the positive relative gap \(G_*/D\ge\eta/8\). This case includes moving supports entirely in \(1\bmod 2Q\) with \(Q\gg\log(a+2)\) and \(Q\to\infty\): their reciprocal sum is at most \((1+\log(a+1))/(2Q)\) by ordering the at most \(a+1\) receiving bases. These conclusions concern transfer near the dyadic ceiling and leave dominant transfers farther from that ceiling open.


There is also an unconditional alternative that uses the actual reciprocal mass \(M_S=\sum_{q\in S}1/q\). Suppose \(A_F>2-\eta/2\). The support \(S\) is nonempty by Theorem A. Put \(R=\min S\) and \(T=R\). All charged rows are at least \(2R-1>R\), so the prefix through \(R\) is closed and has abundance at most \(2-\eta\). Apply (1) with \(M=M_S\) to obtain
\[
 \frac{K e^{2M_S}}{\log(3+R)}\ge
 \log\!\left(\frac{2-\eta/2}{2-\eta}\right)>0.
\]
In particular \(M_S\ge\tfrac12\log\log(3+R)-O(1)\) with an absolute effective error term. This lower bound concerns the distinct indirect recipients, even if direct-only or nonbinary repeated bases have large reciprocal mass.

Under the same condition \(A_F>2-\eta/2\), the least indirectly fed base obeys the absolute subpolynomial bound
\[
 \log R\ll (\log(a+3))^{2/3},
 \qquad e_R\gg\frac{\log(D/G_*)}{(\log(a+3))^{2/3}}. \tag{6}
\]
There are at most \(a+1\) odd bases by total dyadic balance. Those above \(a^2\) contribute \(O(1/a)\) to \(M_S\). If \(R>a^2\), the lower bound on \(M_S\) above already forces \(R\) to be absolutely bounded. Otherwise the [Mertens estimate for prime reciprocals](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf#page=7) on \([R,a^2]\) gives
\[
 M_S\le\log\log(a+3)-\log\log R+O(1).
\]
Combining this with \(M_S\ge\tfrac12\log\log(3+R)-O(1)\) proves the size bound in (6). The least indirectly fed base belongs to the residual, so \(R^{e_R}\ge D/G_*\) from the residual abundance. Taking logarithms proves the exponent estimate.
