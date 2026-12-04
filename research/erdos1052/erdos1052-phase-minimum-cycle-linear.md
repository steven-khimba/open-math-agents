# A linear secondary-payment bound for a high cycle

Let $Q$ be a positive even integer. Consider a directed cycle of $z$ distinct full odd rows of a unitary perfect number. Number the rows cyclically and write
\[
x_i=p_i^{e_i}, \qquad p_i\equiv1\pmod{2Q}.
\]
Suppose the selected payment on the edge from row $i$ to row $i+1$ is $p_{i+1}^{u_{i+1}}$, where $1\le u_j\le e_j$. Write
\[
D_i=\frac{x_i+1}{2p_{i+1}^{u_{i+1}}},\qquad
D=\prod_i D_i,\qquad
d_i=e_i-u_i,\qquad
J=\prod_i p_i^{d_i}.
\]
Thus $D_i$ is the product of payments omitted from the selected edge. It may include other payments to the cycle or payments outside it, to either high or low primes. The selected amount need not be the full payment to its selected receiver.

Assume that every selected edge satisfies
\[
v_2(D_i p_{i+1}^{u_{i+1}}-1)\ge v_2(p_{i+1}^{u_{i+1}}-1).
\tag{1}
\]
A sufficient condition is to select, at each row, a full receiving prime power with least $v_2(q^u-1)$ among the odd receiving prime powers of that row. The omitted product is then congruent to 1 modulo the corresponding power of two. In a closed high strongly connected component such a selection is possible at every row, and its finite functional graph has a cycle. More generally, the same statement applies when each row has an internal recipient attaining the global per-row minimum, despite other outputs leaving the component.

**Claim.** For any fixed constant $C$, there is $Q_0(C)$ such that if $Q\ge Q_0(C)$ and $z\le C Q$, then
\[
\log_2 D>\frac{z}{100}.
\tag{2}
\]
In particular this applies along any family with high cutoff $Q\asymp a$ and $z\le a+1$, such as the high phases at a pure dyadic exponent or at a top odd-primary layer with bounded remaining index. More generally, the same proof with asymptotic constants rules out $\log_2 D=o(z)$ when $\log_2 z\le(1+o(1))\log_2 Q$.

## Product, height, and dyadic gain

Put $T=\log_2(2Q+1)$, $B=\log_2D$, and $\Lambda=z+B$. Multiplication of the row equations gives
\[
2^z D=J\prod_i(1+1/x_i).
\tag{3}
\]
Thus both sides of $J<2^zD$ are integers. The strict positive difference and $1-\exp(-v)\le v$ give
\[
1\le 2^zD-J
=2^zD\left(1-\prod_i(1+1/x_i)^{-1}\right)
<2^{\Lambda}\frac{z}{\min_i x_i}.
\]
The only integer gap needed is $1$. In particular no condition on the odd part of $Q$ is used to bound the height gap. Also, each cyclic transition gives
\[
x_{i+1}=p_{i+1}^{d_{i+1}}\frac{x_i+1}{2D_i}>\frac{x_i}{2D_i}.
\]
Following the directed path from a largest row to a smallest row therefore gives $\max_i x_i<2^\Lambda\min_i x_i$ and hence
\[
\max_i x_i< z\,2^{2\Lambda},
\qquad
\max_i e_i<\frac{2\Lambda+\log_2 z}{T}.
\tag{4}
\]

From the edge equations,
\[
v_2(x_i-1)=1+v_2(D_i p_{i+1}^{u_{i+1}}-1)
\ge 1+v_2(p_{i+1}^{u_{i+1}}-1).
\]
Since $Q$ is even, each $p_i$ is 1 modulo 4, so
$v_2(p_i^m-1)=v_2(p_i-1)+v_2(m)$ for every positive integer $m$.
Summing around the cycle and cancelling the base terms gives
\[
z\le\sum_i \bigl(v_2(e_i)-v_2(u_i)\bigr).
\tag{5}
\]
Only indices with $d_i>0$ contribute. Let their number be $k$. Their total multiplicity and total base height are bounded by
\[
\sum_i d_i < \Lambda/T,\qquad \sum_{d_i>0}\log_2 p_i <\Lambda .
\tag{6}
\]
Also $D_i\equiv1\pmod Q$: $(x_i+1)/2$ is 1 modulo $Q$, and the retained factor is 1 modulo $2Q$. Thus if $D_i>1$ then $D_i\ge Q+1$, even if some omitted recipients are low.

## Two consecutive large dyadic repeats

Suppose $B\le z/100$. Since $z\le C Q$, (4) gives $\max e_i<2^T$ for sufficiently large $Q$. By (5) and (6),
\[
z\le kT,\qquad
k\le\sum_i d_i < 1.01z/T .
\tag{7}
\]
In particular $k>1$ for large $Q$: if $k=1$, then (7) would give $z\le T$, (4) would give $\max e_i<3$, and (5) would force $z\le1$, contradicting (6).

Call an unsaturated index good if
\[
d_i=1,\quad v_2(e_i)\ge \tfrac45T,\quad
\log_2p_i\le\tfrac65T,\quad D_i=1.
\tag{8}
\]
The number failing the first condition is at most $.01k$, by (7). The number failing the base-height condition is at most $.05k$, since
$\sum_{d_i>0}(\log_2p_i-T)\le .01 z\le .01 kT$.
The number failing the dyadic-exponent condition is also at most $.05k$: by (5), the sum of $v_2(e_i)$ at the unsaturated indices is at least $z$, while each is at most $T$. Finally the number of rows anywhere on the cycle with $D_i>1$ is at most
\[
 B/\log_2(Q+1)\le .02 k
\]
for large $Q$. Therefore at most $.13k$ indices are not good. In the cyclic list of unsaturated indices, the half-open paths from one unsaturated index to the next partition all rows. At most $.26k$ paths have a bad endpoint and at most $.02 k$ contain any omitted payment. There is consequently a path from an index $i$ to the next unsaturated index $j$ with both endpoints good and with $D_r=1$ along the entire half-open path from $i$ to $j$.

Both endpoint exponents are powers of two. Here is an elementary reason: a cost-one row with $(p^e+1)/2$ a prime power has such exponent. If $e=2^s m$ for odd $m\ge3$, put $y=p^{2^s}$. Since $(y^m+1)/(y+1)$ is odd, $y+1$ has dyadic cost one. If the sole odd successor prime is $q$, then $y+1$ has odd part a positive power of $q$ because $y+1>2$. LTE gives
\[
\frac{y^m+1}{y+1}=q^{v_q(m)}\le m,
\]
while its alternating sum is at least $y^{m-2}(y-1)+1>m$. This contradiction excludes an odd divisor of $e$.

At each edge of the half-open path, $D_r=1$. At an intermediate receiver the edge pays its whole full power because that intermediate index is saturated. The final receiving row instead gets $p_j^{e_j-1}$, since $d_j=1$. If $L$ is the positive number of path edges, composition gives the exact endpoint identity
\[
p_i^{e_i}-1=2^L\bigl(p_j^{e_j-1}-1\bigr).
\tag{9}
\]
The last exponent is odd because $e_j$ is a power of two greater than 1. Taking $2$-adic valuations in (9) yields
\[
L=v_2(p_i-1)+\log_2 e_i-v_2(p_j-1)=O(T).
\tag{10}
\]
Ordinary logarithms in (9) now give
\[
|e_i\log_2p_i-(e_j-1)\log_2p_j|=O(T).
\]
Both exponents are at least $2^{4T/5}$, and both base logarithms are between $T$ and $6T/5$. It follows that $e_i/e_j$ lies between $5/6-o(1)$ and $6/5+o(1)$. Since it is a power of two, $e_i=e_j$ for large $Q$. The last display would then force
\[
e_i|\log_2p_i-\log_2p_j|=O(T).
\]
But the two bases are distinct and congruent to 1 modulo $2Q$. The mean value theorem gives
\[
|\log_2p_i-\log_2p_j|
\ge\frac{2Q}{(\ln2)\max(p_i,p_j)}
\gg (2Q+1)^{-1/5}.
\]
The left side of the preceding estimate is therefore $\gg (2Q+1)^{3/5}$, a contradiction. This proves (2).

The proof counts logarithmic mass omitted by a minimum-phase (or other no-drop) choice, not necessarily by the maximum-weight choice. Thus an immediate application to dominant payments is the dichotomy: either the dominant choices cannot all be made internal and no-drop, or on every resulting directed cycle their omitted mass is linear in its length.
