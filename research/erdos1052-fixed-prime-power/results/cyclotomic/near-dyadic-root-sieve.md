# Sieve bound for near-dyadic primitive roots

Fix a core \(q^e\) in R1. Let \(\ell\mid m=a/2\) be an escaping prime factor. For an ordinary primitive seed root \(p>5\) of \(4^\ell+1\), let \(B,J\) be the total dyadic valuation and charge of its ordinary rooted subtree, and define the absolute deficit

\[
 \Delta_p=2^Bq^J-p>0.
\]

Fix \(\delta>0\). There is a constant \(c>0\) such that along prime labels with \(\operatorname{ord}_\ell(2)\ge\ell^\delta\), the roots satisfying

\[
 \Delta_p\le D_\ell:=\ell\exp\!\left(c\frac{\log\ell}{\log\log\ell}\right)
\]

have total logarithmic mass \(o(\ell)\). This holds for each separate Aurifeuillean factor and for their union. Here and below \(\log\) is the natural logarithm unless a base is displayed. The order hypothesis holds for a density-one set of prime labels, for example with any fixed \(0<\delta<1/2\). It is a restriction on the sequence of labels, not a distribution assumption about putative witnesses.

## Elementary reduction and the unary subtree

Write \(E=2\ell\) and \(\Lambda=\max(\log_2\Delta_p,J\log_2 q)\). Since \(2^E\equiv-1\) and \(q^J2^B\equiv\Delta_p\pmod p\), put \(E=hB+r\), \(0\le r<B\). Both positive integers

\[
 \Delta_p^h2^r+q^{Jh},\qquad \Delta_p^{h+1}+q^{J(h+1)}2^{B-r}
\]

are divisible by \(p\). Hence \(\log_2p\le(E/B+1)\Lambda+B/2+1\). The gain of the root subtree is \(2^Bq^J/p<2\), giving \(\log_2p>B-1\). Solving the resulting quadratic bound gives

\[
 B\le \sqrt{2E\Lambda}+2\Lambda+4,\qquad \log_2p\le B+J\log_2q.
\]

For \(\Delta_p\le D_\ell\), both \(B\) and \(\log_2p\) are therefore at most \(L=O_{q,e}(\sqrt{\ell\log\ell})\).

At most \(e\) root subtrees have positive charge, so these cost \(o(\ell)\) log mass in this range. Roots \(p\le\ell^4\) also cost \(o(\ell)\). Indeed, each neutral component supplies a distinct Mersenne leaf and the total exponent cost is \(O(\ell)\); the sum of \(r\) distinct prime exponents is \(\gg r^2\log(r+2)\). Thus there are \(O_e(\sqrt{\ell/\log\ell})\) roots in all. This uses only the elementary order of magnitude of the prime-counting function, and does not assume any estimate on the number of Mersenne primes. [Root and leaf cost](primitive-root-deficit-mass.md)

For the remaining roots, their neutral gain is \(1+\Delta_p/p\). Every vertex in the subtree therefore satisfies \(v\ge p/\Delta_p\), since its individual gain is at most that of the subtree. For \(p>\ell^4\) and \(\Delta_p\le D_\ell=\ell^{1+o(1)}\), two such ordinary children would have product greater than \((p+1)/2\). No ordinary vertex in this subtree can have two children, so the entire subtree is a unary path from one Mersenne leaf.

Write its descending order as \(p=p_0,p_1,\ldots,p_u\), with \(p_u=2^k-1\) and \(p_i+1=2^{b_i}p_{i+1}\). Put \(S_0=0\), \(S_i=b_0+\cdots+b_{i-1}\), and \(C_i=\sum_{j<i}2^{S_j}\). Then

\[
 2^{S_i}p_i=p+C_i,\qquad
 \Delta_p=\sum_{j=0}^u2^{S_j},\qquad B=k+S_u.
\]

In particular \(S_u=\lfloor\log_2\Delta_p\rfloor\), so the leaf exponent is exactly \(k=B-\lfloor\log_2\Delta_p\rfloor\). The binary marks of the deficit recover the descending shift widths.

## Counting exponent candidates with specified lower marks

Set \(w=\lfloor c\log\ell/\log\log\ell\rfloor\), with the same small constant as in the cutoff. If the unary path has fewer than \(w\) edges, its deficit has at most \(w\) nonzero binary digits. There are only \(\ell^{o(1)}\) such deficits below \(D_\ell\), since the choice of at most \(w\) marks in \(O(\log\ell)\) binary positions gives \(\exp(O(w\log(\log\ell/w)))=\ell^{o(1)}\) possibilities. Because \(p\equiv1\pmod\ell\), each fixed deficit gives at most one class of \(B\) modulo \(\operatorname{ord}_\ell(2)\). Their total log mass is therefore at most

\[
 \ell^{o(1)}L\bigl(1+L/\operatorname{ord}_\ell(2)\bigr)=o(\ell).
\]

If the path has at least \(w\) edges, group candidates by the first \(w\) widths, by \(h=\lfloor\log_2\Delta_p\rfloor\), and by the lift \(a=\lfloor\Delta_p/\ell\rfloor\). Thus \(\Delta_p=a\ell+\delta_0\) with \(0\le\delta_0<\ell\). A group's allowed \(\delta_0\)'s form a finite arithmetic progression \(I\) inside \([0,\ell-1]\): the dyadic interval of \(\Delta_p\) cuts out an interval, and its exact low-bit marks give a residue modulo \(2^{S_w+1}\). Across all groups the sets of allowed *deficits* \(a\ell+I\) are disjoint, with total size at most \(D_\ell\). This avoids a factor for the number of width patterns in the main term. There are \(\ell^{o(1)}\) groups, since the width tuple again chooses \(w\) marked positions in \(O(\log\ell)\) positions, there are \(O(\log\ell)\) dyadic intervals, and \(D_\ell/\ell=\ell^{o(1)}\).

Let \(\delta_0(B)\) be the least residue of \(2^B-1\) modulo \(\ell\). The candidate root is \(P(B)=2^B-a\ell-\delta_0(B)\). To use the sieve we count candidates with \(\delta_0(B)\in I\), and for each candidate require the primality of the leaf exponent \(B-h\) and of the \(w+1\) ordinary primes from \(p_0\) to \(p_w\).

Here is the analytic input. Bourgain's incomplete exponential-sum estimate bounds the nontrivial additive sums over a consecutive block of powers of a base of multiplicative order at least the block length, by its length times \(\ell^{-\eta}\), when the length is a fixed positive power of \(\ell\). Its bound remains uniform after multiplying the powers by a nonzero constant. The Fourier \(L^1\) norm of the indicator of an arithmetic progression in \(\mathbb F_\ell\), with normalization \(1/\ell\), is \(O(\log\ell)\), by the geometric-sum bound. Therefore the intersection with any such progression has its expected count up to \(O(H\ell^{-\eta}\log\ell)\) on a block of length \(H\). [Bourgain, *Sum-Product Theorems and Applications*, §6, Theorem 1](https://beckassets.blob.core.windows.net/product/readingsample/147474/9780387370293_excerpt_001.pdf#page=18)

In particular, suppose squarefree \(d_1,d_2\) are at most a small fixed power of \(\ell\), neither divisible by \(2\ell\). Count \(B\le L\) satisfying \(d_1\mid B-h\), a prescribed residue for \(P(B)\bmod d_2\), and \(\delta_0(B)\in I\). Split \(B\) into classes modulo \(m=\operatorname{lcm}(d_1,\operatorname{ord}_{d_2}(2))\le d_1d_2\), taking order 1 when \(d_2=1\). In each class, \(2^B\bmod d_2\) is fixed. The prescribed condition on \(P(B)\) intersects \(I\) with a single residue modulo \(d_2\), leaving an arithmetic progression of cardinality \(|I|/d_2+O(1)\). The progression step is prime to \(\ell\), since it only involves powers of 2 and divisors of \(d_2\). The exponent class runs through powers of \(2^m\), whose order is at least \(\ell^\delta/m\). Take blocks of length \(H=\lfloor\ell^\gamma\rfloor\) with \(0<\gamma<\min(\delta/4,1/8)\). For \(m\) a sufficiently small fixed power of \(\ell\), this block length is smaller than the order. The sum of full-block errors and remainder blocks gives

\[
 \frac{L|I|}{\ell d_1d_2}
 + O\left(L\ell^{-\eta}\log\ell + mH+L/\ell+1\right).
\]

This is uniform in the group and residue prescriptions. The main term uses the total \(L/d_1+O(1)\) exponents satisfying the leaf congruence, rather than separately rounding a main term in every class.

## An upper-bound sieve with growing dimension

Set \(v=w+2\). For a group, let \(W\) include \(\ell\), all primes at most \(4v^2\), and all prime divisors of \(\prod_{0\le i<j\le w}(C_j-C_i)\). Since each \(C_i\le D_\ell\), we have \(\log W=O((\log\ell)^3)\). For a trial prime \(r\nmid W\), the \(w+1\) ordinary vertices impose \(w+1\) distinct forbidden residues for \(P(B)\bmod r\): \(-C_i\). The leaf exponent imposes one residue for \(B\bmod r\). Thus the local density of a forbidden divisibility is

\[
 g(r)=\frac vr-\frac{v-1}{r^2}.
\]

The joint-count estimate above gives the main term \(Xg(d)\) for a squarefree product of trial primes \(d\), with \(X=L|I|/\ell\). To obtain it, expand the union of forbidden events at each prime. The ordinary-vertex events at that prime are disjoint. The leaf event can be combined with any one of them. A conjunction thus has a prescribed exponent class modulo \(d_1\) and a prescribed ordinary root residue modulo \(d_2\), with \(d_1,d_2\mid d\), and uses the joint-count estimate. There are at most \((2v-1)^{\omega(d)}\le\sqrt d\) terms, since all trial primes exceed \(4v^2\). For \(d\le Z^2\) and \(Z=\ell^\kappa\), the error is at most

\[
 O\bigl(Z(L\ell^{-\eta}\log\ell+Z^4H+1)\bigr).
\]

Here \(\kappa>0\) is taken small enough, once \(\delta,\gamma,\eta\) are fixed.

For completeness the required Selberg upper-bound sieve follows by taking weights \(\lambda_d\) supported on squarefree products of trial primes with \(d\le Z\), \(\lambda_1=1\), and squaring the sum over forbidden divisors of each candidate. Put \(h(r)=g(r)/(1-g(r))\), extend multiplicatively on squarefree integers, and put

\[
 G(Z)=\sum_{d\le Z,\,(d,W)=1}\mu^2(d)h(d).
\]

The quadratic main term is \(\sum_{d,e}\lambda_d\lambda_e g([d,e])\). It diagonalizes as \(\sum_s y_s^2/h(s)\), where \(y_s=\sum_{s\mid d}\lambda_dg(d)\), because \(g([d,e])=g(d)g(e)\sum_{s\mid(d,e)}1/h(s)\). Choose \(y_s=\mu(s)h(s)/G(Z)\) on the support. Möbius inversion gives \(\lambda_1=1\), main term \(1/G(Z)\), and \(|\lambda_d|\le\prod_{r\mid d}(1-g(r))^{-1}\le d\). Thus the sieve gives, per group,

\[
 \frac{X}{G(Z)}+O\bigl(Z^5(L\ell^{-\eta}\log\ell+Z^4H+1)\bigr).
\]

For small fixed \(\kappa\) the error is \(O(\ell^{1/2-\eta_1})\) with \(\eta_1>0\). Candidates with actual leaf exponent at most \(Z\) can be removed separately: distinct components have distinct Mersenne leaves, so these carry at most \(ZL=o(\ell)\) log mass. All actual ordinary primes under consideration exceed \(Z\).

## Uniform lower bound on the sieve denominator

For trial primes, \(h(r)\ge v/r\). Put \(Y=Z^{1/v}\) and

\[
 \mathcal H_W(Y)=\sum_{m\le Y,\,(m,W)=1}\frac1m.
\]

The denominator \(G(Z)\) dominates the sum of \(1/(m_1\cdots m_v)\) over ordered, pairwise coprime squarefree \(m_i\le Y\) prime to \(W\). Indeed each product is at most \(Z\), and has at most \(v^{\omega(d)}\) ordered assignments. Without squarefreeness and coprimality the sum is \(\mathcal H_W(Y)^v\). A weighted union bound for each square divisor in one entry or each prime shared by two entries removes a proportion at most

\[
 \left(v+\binom v2\right)\sum_{r>4v^2}r^{-2}<\tfrac12.
\]

For example the proportion of one entry divisible by \(r^2\) is at most \(r^{-2}\), by writing it as \(r^2m\) and using \(r\nmid W\). This proves \(G(Z)\ge\tfrac12\mathcal H_W(Y)^v\).

For a fixed small \(\alpha>0\), consider squarefree products of the primes \(r\le Y^\alpha\) with \(r\nmid W\), weighted by their reciprocals. The total weight is \(\prod_{r\le Y^\alpha,, r\nmid W}(1+1/r)\). In the normalized distribution, the prime \(r\) occurs independently with probability \(1/(r+1)\). The expected logarithm of the product is at most \(\sum_{r\le Y^\alpha}(\log r)/(r+1)\ll\alpha\log Y\), by the standard Chebyshev bound. Choose \(\alpha\) small enough to make this at most \(\tfrac12\log Y\). By Markov's inequality at least half the total weight comes from products at most \(Y\).

Mertens' product estimate gives \(\prod_{r\le Y^\alpha}(1+1/r)\gg_\alpha\log Y\). The product of \(1+1/r\) over primes dividing \(W\) is \(O(\log\log(W+3))\), by splitting at \(\log(W+3)\) and bounding the reciprocal sum of the larger divisors by their number divided by that cutoff. Consequently

\[
 \mathcal H_W(Y)\gg_\alpha\frac{\log Y}{\log\log(W+3)}.
\]

Here \(\log Y=(\kappa/v)\log\ell\) and \(\log\log(W+3)\le3\log\log\ell+O(1)\). Choosing the constant \(c>0\) sufficiently small relative to \(\kappa\) gives \(\mathcal H_W(Y)\ge4\) and hence \(G(Z)\ge4^v/2\). In particular \(G(Z)\) grows faster than \(D_\ell/\ell=\exp(c\log\ell/\log\log\ell)\) by a factor that dominates every fixed power of \(\log\ell\).

Summing the sieve upper bound over the \(\ell^{o(1)}\) groups gives a main count at most \(O(LD_\ell/\ell G(Z))\), with total error \(O(\ell^{1/2-\eta_1+o(1)})\). Multiply by \(L\) to bound log mass. Since \(L^2=O(\ell\log\ell)\), the main mass is \(O(D_\ell\log\ell/G(Z))=o(\ell)\), and the error is also \(o(\ell)\). This proves the claimed sieve bound.

## Elementary version and the order restriction

Without exponential sums, for every fixed pair \((\Delta,J)\) the exponent \(B\) is in at most one class modulo \(d=\operatorname{ord}_\ell(2)\). Thus all roots up to deficit \(D\) have total log mass at most \(O_{q,e}(DL(1+L/d))\), where \(L=O_{q,e}(\sqrt{\ell\log(D+2)}+\log(D+2))\). In a dyadic interval \([X,2X]\), all prime labels of order at most \(X^{1/2}/\log X\) divide the product of \(2^j-1\) for \(j\le X^{1/2}/\log X\). Its logarithm is \(O(X/(\log X)^2)\), so such labels number \(O(X/(\log X)^3)\). This both justifies the density-one order hypothesis and gives the elementary mass bound \(o(\ell)\) up to \(D=\sqrt\ell/(\log\ell)^3\) for those labels. The sieve strengthens that cutoff but still allows seed mass carried by roots with larger deficits.

## Consequence for the Mersenne-leaf budget

Let \(L_*\) be the largest binary logarithm of a primitive root in one packet. In the subexponential regime \(L_*=o(\ell)\), the at most \(e\) charged components contribute \(o(\ell)\) log mass. By the theorem, the same is true of all components with \(\Delta_p\le D_\ell\). Every other component is neutral and has least Mersenne leaf exponent at most \(\log_2(p/\Delta_p)+4\), hence at most \(L_*-\log_2D_\ell+4\). Different components give different leaves. Thus

\[
 \ell-o(\ell)\le L_*\,M(L_*-\log_2 D_\ell+4),
\]

where \(M\) counts Mersenne prime exponents. The deficit sieve therefore adds \(\log_2\ell+\Omega(\log\ell/\log\log\ell)\) to the cutoff shift in the leaf budget for essentially the whole subexponential mass. It does not itself rule out an ample supply of leaves at the remaining scale. [Underlying leaf and passive gain bounds](primitive-root-deficit-mass.md)
