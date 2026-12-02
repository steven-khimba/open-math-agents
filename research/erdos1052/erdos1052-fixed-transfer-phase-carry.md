# A second-generation mass bound at bounded first-generation width

Write $a=v_2(n)$, $D$ for binary transfer, $r$ for the number of simple binary seed roots, and $m$ for the number of their immediate simple children. Let $G$ be the product of the simple grandchildren of the seed roots. Then
$$
a<2^m\big(2+3r+m+\log_2(DG)\big),\qquad
r\le m+\Omega(D)+1.
$$
In particular at bounded $D$ and $m$, the simple grandchildren have total logarithmic size at least $a/2^m-O_{D,m}(1)$. Their parent costs may be unbounded. This strengthens the [first-generation mass inequality](erdos1052-fixed-transfer-upper-seed.md) in this range.

Write the direct repeated portion of $2^a+1$ as $D_0$. For root $P_i$, let $d_i$ be its dyadic cost and let $R_i$ be its repeated output. Write each first-generation simple row $x_j$ as $x_j=2^{c_j}u_j-1$. Then
$$
2^a+1=D_0\prod_i P_i,\qquad
P_i=2^{d_i}R_i\prod_{x_j\text{ child of }P_i}x_j-1,\qquad
D_0\prod_iR_i\prod_j u_j\le DG.
$$
The last product counts distinct repeated contributions and exactly the second-generation simple primes. Seed roots have $d_i\le2$: a prime $7\bmod8$ has odd order for base 2 and cannot divide $2^a+1$. Every root with a child accounts for one of the $m$ children. A childless root spends a copy of a repeated base from $D$, or has successor a power of two with cost at most two and hence is 3. This gives the bound on $r$.

## Truncation at a child cost

Let $K$ be any first-generation cost and put $S_{<K}=\sum_{c_j<K}c_j$. For $K\ge3$ the parent of a row of cost $K$ is at least $2(2^K-1)-1>2^K+1$, so $K+1\le a$. Replace every $x_j$ with $c_j\ge K$ by $-1$ in the displayed product for $2^a+1$, obtaining an integer $N$. The root coefficients are all even, so $N\equiv1\pmod{2^{K+1}}$. Also
$$
|N|\le 5^r D G\,2^{S_{<K}},
$$
because each root factor has magnitude at most $5R_i\prod_{c_j<K,\ j\text{ its child}}x_j$, and $x_j<2^{c_j}u_j$. If $N\ne1$, then $2^{K+1}\le |N|+1$, yielding
$$
K\le r\log_2 5+\log_2(DG)+S_{<K}.
$$

## The exceptional truncation

If $N=1$, every truncated factor has magnitude one. A root term of negative sign before subtracting 1 has magnitude at least three. A positive root term has magnitude one only when $d_i=1$, $R_i=1$, and that root has no child with cost below $K$. Thus $D_0=1$, every root has a nonzero even number of children, and $K=\min_j c_j$. At least one root has two children of size at least $2^K-1$. If $K\ge3$, this gives $2^a+1\ge 2(2^K-1)^2-1>2^{2K}+1$, so $a\ge2K+1$. Expanding the original product to first order in the quantities $2^{c_j}u_j$ gives
$$
2^a\equiv -2\sum_j 2^{c_j}u_j\pmod{2^{2K+1}}.
$$
Indeed, a quadratic term inside a root is multiplied by two, and cross terms between roots are multiplied by four. Thus $2^K\mid \sum_j 2^{c_j-K}u_j$.

In this sum retain just the terms with $c_j-K<K$, in increasing order of their exponents. At least one exponent is zero. Before adding a subsequent term at exponent $b<K$, the positive partial sum is a multiple of $2^b$, because every later term and the full sum are multiples of $2^b$. Adding that term multiplies the partial sum by at most $1+u_j$. The retained positive sum is a multiple of $2^K$. Starting with the first term at exponent zero therefore proves
$$
2^K\le\prod_j(1+u_j)\le 2^m DG.
$$
The exceptional case gives $K\le m+\log_2(DG)$.

## Summing the cost bounds

Let $L=2+3r+m+\log_2(DG)$. Including $K=1,2$, the estimates show $K\le L+S_{<K}$ for every first-generation cost. Sorted in increasing order, the $j$th cost is consequently at most $2^{j-1}L$. Finally the seed identity gives $a<2r+\log_2(DG)+\sum_j c_j$, which is less than $2^m L$. The argument also covers an empty first generation directly from that identity. It leaves open unbounded $m$, where the factor $2^m$ can absorb the linear size of the seed.

For bounded $D$, put $X=a/2^m$. If $X$ tends to infinity and $m=o(X)$, then $\log_2 G\ge (1-o(1))X$. The grandchildren form an antichain and their factors at most $B$ have product at most $B^{M(B)+\Omega(D)}$, by assigning distinct terminal descendants as in the [size-cut argument](erdos1052-unrestricted-width-cut.md). For $B=2^{\gamma\sqrt{X\log X}}$ with a sufficiently small absolute $\gamma>0$, this product carries less than half the lower bound on $\log_2 G$. Hence at least one grandchild exceeds $2^{\gamma\sqrt{X\log X}}$. At fixed $m$ this gives a third stretched-exponential prime, distinct from the large seed and level-one primes of the earlier argument.

The inequalities were checked on the five known unitary perfect numbers. A separate exact replay checked 37,780 positive carry sums with one to four terms, exponents through five and odd coefficients through nine. These checks complement the general proof.
