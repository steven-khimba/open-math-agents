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

## Arbitrary selections with phase drops

The same argument gives a version requiring no hypothesis (1). Set
\[
P=\sum_i\left[v_2(p_{i+1}^{u_{i+1}}-1)
              -v_2(D_i p_{i+1}^{u_{i+1}}-1)\right]_+ .
\]
Then for fixed $C$, all sufficiently large $Q$, and $z\le CQ$,
\[
\log_2D+P>\frac{z}{100}.
\tag{11}
\]
Indeed equation (5) now holds with $z-P$ instead of $z$. If $B+P\le z/100$, the height estimate is unchanged, and the count of unsaturated indices satisfies
\[
(z-P)/T\le k\le\sum_i d_i<(z+B)/T .
\]
Thus $z\le(100/99)kT$. Each of the two deficit sums for the base height and the dyadic exponent is at most $B+P\le z/100$, the number of excess external units is at most $(B+P)/T$, and the count of rows with omitted payment at most $B/\log_2(Q+1)$. The previous bad-index bound $.13k$ can be replaced by $.14k$, and the arc count still leaves a good path. The endpoint contradiction is identical. If $k=1$, the new count gives $z\le T/.99$; the height estimate still gives $\max_i e_i<3$ and the dyadic inequality forces $z-P\le1$, contradicting the external valuation budget for large $T$.

A positive drop occurs only where $D_i>1$ and
\[
v_2(D_i-1)<v_2(p_{i+1}^{u_{i+1}}-1).
\]
Its exact size is the difference of these last two valuations. Thus a dominant cycle with sublinear discarded mass has linear total downward phase defect, concentrated at its branching rows. Since $D_i\equiv1\pmod Q$, if $2^t\mid Q$, a drop of size $d$ forces
\[
v_2(p_{i+1}-1)\ \ge\ t+d-v_2(u_{i+1}).
\]
The bound does not require the selected edges to attain minimum phase.

## Concentration at a large receiver

Let \(L=\log_2(Q+1)\), \(t=v_2(Q)\) and \(B=\log_2D\). If \(B\le z/200\), then (11) gives \(P>z/200\), so \(B>0\). A weighted average over rows with \(D_i>1\) gives a positive drop at some edge \(i\) of size greater than \(z\log_2D_i/(200B)\). Its receiving base \(p\) and full exponent \(e\) satisfy
\[
 \log_2 p+\log_2 e>t+\frac{z}{200B}\log_2D_i .
\]
This follows from the exact drop formula, \(v_2(D_i-1)\ge t\), and \(v_2(p^u-1)=v_2(p-1)+v_2(u)\le\log_2 p+\log_2 e\).

By (4), for \(z\le CQ\) and large \(Q\), \(\log_2 e\le L\) and \(e\log_2p<3z\). Also \(\log_2D_i\ge L\). If \(B\le z/400\), the same receiver therefore satisfies
\[
 \log_2p>t+\frac{zL}{400B},\qquad e<\frac{1200B}{L}.
\]
Thus sublinear omitted mass forces some branching edge to point to a base larger than every fixed power of the high cutoff. The receiving exponent is bounded when \(B=O(\log Q)\).

If additionally \(B(B+1)\le zL/400\), this exponent must be a power of two. In fact, if an odd prime \(\ell\) divides \(e\), set \(x=p^{e/\ell}\). The odd successor splits as
\[
 \frac{p^e+1}{2}=\frac{x+1}{2}\frac{x^\ell+1}{x+1}.
\]
Both factors are at least \((x+1)/2\), and a prime common to them must be \(\ell\). If the selected outgoing prime divides only one factor, the other is omitted in full. If the selected prime divides both, LTE shows that \(\ell\) divides the second factor exactly once. Since \(x+1\ge2\ell\) in this case, the second factor divided by \(\ell\) is at least \((x+1)/2\), by the bound \((x^\ell+1)/(x+1)\ge x^2-x+1\). In either case the outgoing omitted payment is greater than \(p/2\), which contradicts \(\log_2 p>B+1\).

## One branching row and one unsaturated receiver

Suppose exactly one \(D_i>1\), exactly one \(e_i>u_i\), and the branching row pays directly into that unsaturated row \(p^e\). This forces an exponential lower bound on the omitted log mass.
Starting at \(p^e\), telescope \(x_r-1=2(x_{r+1}-1)\) along the saturated edges with \(D_r=1\). The final edge gives
\[
 p^e-1=2^z(Dp^u-1).
\]
There are no self-payments, so \(p^e\) itself has a pure outgoing payment. Its exponent \(e>u\ge1\) is therefore an even power of two by the prime-power successor argument above. Since \(p\equiv1\bmod4\), the odd integer \((p+1)/2\) divides \(p^e-1\). It follows that \((p+1)/2\) divides \(D-1\) when \(u\) is even and \(D+1\) when \(u\) is odd. As \(D>1\), this gives \(p\le2D+1\).

The endpoint relation also gives \(p^u\mid 2^z-1\). Put \(v=v_2(p^u-1)\) and \(t=v_2(Q)\). Since \(p^u\ge2^v+1\), one has \(z>v\), and the quotient \((2^z-1)/p^u\) is \(-1\bmod 2^v\). Thus \(2^z-1\ge(2^v+1)(2^v-1)\) and \(z\ge2v\). The only possible positive drop is at most \(v-t\le z/2-t\). Taking valuations in the endpoint relation therefore gives \(v_2(e)\ge z/2+t\).

The external-supply calculation below gives \(d=e-u>u\), so \(d>e/2\). Since \(d\log_2p<z+B\), this proves
\[
B>2^{z/2+t-1}\log_2(2Q+1)-z .
\]
This eliminates a nearly pure dominant cycle in the aligned single-branch case.

## External supply into a mixed cycle

The presence of any omitted payment gives an additional restriction independently of the size or phase of the bases. Put \(M=2^zD\), so that \(M>J\) and \(M\ge J+1\). Dividing each relation \(x_i-1=2(D_i p_{i+1}^{u_{i+1}}-1)\) by the next selected prime power minus one and multiplying gives
\[
 G=\prod_i\frac{p_i^{e_i}-1}{p_i^{u_i}-1}
   =M\prod_i\left(1+\frac{D_i-1}{D_i(p_{i+1}^{u_{i+1}}-1)}\right)>M .
\]
If there is only one unsaturated receiver \(p\) and its external exponent is \(d=e-u\), then \(G=p^d+(p^d-1)/(p^u-1)\). Hence \(d>u\), so the selected cycle supplies strictly less than half of this row's exponent.

In general let \(k\) be the number of unsaturated receivers. Dividing \(G\) by \(J\), taking logarithms and using \(\log(1+x)\le x\) shows
\[
 \sum_{d_i>0}\frac{1-p_i^{-d_i}}{p_i^{u_i}-1}>\log(1+1/J).
\]
Since \(\log(1+1/J)\ge1/(J+1)\), at least one of the selected prime powers entering an unsaturated row satisfies \(p_i^{u_i}<1+k(J+1)\). Thus a mixed cycle cannot have every selected payment to an externally fed receiver exceed the total outside input by that factor. When there is one receiver, the exponent inequality above gives the stronger exact comparison.
