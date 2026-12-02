# Shifted binary residues and bounds for a single physical supplier

Let $a=v_2(n)$ in a unitary perfect number with a repeated odd component, $D$ the total binary transfer to repeated bases, and $C$ the dyadic cost of the binary simple forest. The arguments below use only the [physical supplier cut](erdos1052-ordered-transfer-cost.md#freezing-the-smallest-transfers). They allow changing receiving primes, arbitrary residual width and arbitrary binary branching.

## Transfers aligned with a shifted power

Choose odd transfer factors $D_i>1$ at $r\ge1$ distinct binary simple rows and put $Q=\prod_iD_i$ and $W=D/Q$. Suppose $0\le t<a$ and $Q\mid 2^a-\varepsilon 2^t$, where $\varepsilon\in\{1,-1\}$. Order $h_i=\log_2D_i$ increasingly and partition them into consecutive nonempty blocks of sizes $m_i$, with largest height in each block at most $\kappa$ times its smallest. Put
\[
 M=C+\log_2 W+\log_2(2r),\qquad P=\prod_i(1+\kappa m_i).
\]

Then $a<M P+t+1$, or $\varepsilon=-1$, $t>0$, and one of the block-start cuts compresses $n$ to a smaller unitary perfect number with exponent $a-t$, the same repeated odd components and the same total binary transfer $D$. Every unfrozen selected factor at that cut is supplied directly in the smaller number. More precisely, if the cut is before block $k$, the new direct output contains a divisor $Q_j$ with
\[
 \log_2 Q_j>a-M\prod_{i<k}(1+\kappa m_i).
\]

Freeze the first $j$ factors at their actual values, let $Q_j=\prod_{i>j}D_i$, and keep the marked rows of the remaining factors and all their ancestors active, including the binary origin. The leading value $L_j$ is computed by omitting the subtracted one at each active row. With $I_j$ the set of active odd rows, its two expressions are
\[
 L_j=A_j Q_j=(2^a+1)\prod_{x\in I_j}\frac{x+1}{x},\qquad
 A_j\le 2^C W\prod_{i\le j}D_i.
\]
The product formula follows by cancellation of the active child factors against their unique suppliers. In particular $v_2(L_j)=c_j$, the cost of the active rows. The [ancestral error bound](erdos1052-index-aligned-transfer-cost.md#the-minus-side-of-the-binary-exponent) gives
\[
 0<L_j-2^a\le L_j\sum_{i>j}D_i^{-1}\le\frac{rA_jQ_j}{D_{j+1}}.
\]

At a block start with $Q_j\le 2^{t+1}$, the unfrozen total height is at most $t+1$. Otherwise the positive deficit has residue $-\varepsilon 2^t$ modulo $Q_j$. For $\varepsilon=1$ its least possible value is $Q_j-2^t>Q_j/2$. For $\varepsilon=-1$, it is also greater than $Q_j/2$ unless the deficit is exactly $2^t$. Each block start with deficit at least $Q_j/2$ therefore satisfies
\[
 h_{j+1}\le M+\sum_{i\le j}h_i.
\]
Freezing that whole block multiplies $M$ plus the current frozen height by at most $1+\kappa m_i$. Compare the final height with $a<C+\log_2 D$, the binary abundance inequality. Stopping at $Q_j\le 2^{t+1}$ gives the stated bound. Stopping at the exceptional deficit gives the displayed lower bound on $Q_j$ by the same comparison.

At the exception $L_j=2^a+2^t$ forces $c_j=t$. Since an odd simple row is active, $t>0$. The abundance of the binary origin and active rows is exactly $1+2^{-(a-t)}$. Delete the active odd rows and replace $2^a$ by $2^{a-t}$. The complete product of abundances stays equal to two. The initial successor of the smaller number is
\[
 2^{a-t}+1=(2^a+1)\prod_{x\in I_j}\frac{(x+1)/2^{v_2(x+1)}}{x}.
\]
After cancelling active children, its factors are precisely the odd boundary supplies from the active rows, including the binary origin. The retained binary simple trees keep all their downstream supplies. Thus the original direct transfer and the transfer at the deleted physical rows become direct, and the total transfer is unchanged. Along the nested block-start cuts all exact exceptions share the same active odd set: their cost must be $t$, and every strict removal of an odd row decreases cost.

If the selected transfer support is fixed, then $\log_2 Q_j=O_S(\log(2+a))$ at the exception by lifting the odd prime valuations in $2^{a-t}+1$. Hence the bound $a<M P+t+1+O_S(\log(2+a))$ holds without an exception in that case. In particular the unshifted plus alignment $Q\mid 2^a+1$ has no exceptional cut for selected odd rows, even with moving support.

An exact check of the 51 ancestry-closed binary cuts in the five known examples finds the three nonempty compressions $60\to6$, $87360\to60$ and $87360\to6$. They remove respectively $\{5\}$, $\{7,13\}$ and $\{5,7,13\}$. The cost and boundary identities give the smaller exponents $1,2,1$.

## One selected supplier with moving prime support

Choose a single physical supplier and a factor $F>1$ of its odd transfer, and put $W=D/F$. Let $c$ be the dyadic cost of the active rows on its ancestry. These may include the binary row, which costs zero. Write $B=2^{C-c}W$ and $H=a-c$. Then as $H$ grows,
\[
 2\log B+\log\operatorname{rad}(F)
 \gg \frac{\log H\,\log\log H}{\log\log\log H}.
\]
In particular $B$ and $\operatorname{rad}(F)$ cannot both be polynomially bounded in $H$. This forbids an unbounded family in which a single selected site carries all but polynomially bounded transfer, the dyadic cost outside its ancestry is $O(\log H)$, and the receiving primes of its contribution have polynomially bounded product. Their number and identity may change.

Indeed its leading value is $L=2^c U F$ for a positive odd $U\le B$. The geometric bound with one selected site gives $0<L-2^a\le L/F=2^c U$. As $L\le2^C D<2^{a+1}$, one has $c<a$. Therefore
\[
 2^H+Y=UF,\qquad 1\le Y\le U,\quad Y\text{ odd}.
\]
This is a coprime positive integer sum whose radical $R$ is at most $2B^2\operatorname{rad}(F)$. In [Stewart and Yu, Theorem 2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf#page=2) the minimum of the three greatest-prime-factor values is at most two because the first term is a power of two. In particular $\log(UF)\ll_\epsilon R^\epsilon$ for every fixed $\epsilon>0$. Their explicit estimate for large $R$ is
\[
 \log(UF)\le 2\exp\left(K\log R\,\frac{\log\log\log R}{\log\log R}\right).
\]
Since $UF>2^H$, put $X=\log R$ and $Z=\log H$. This gives $Z\ll X\log\log X/\log X$. For $X\ge Z^2$ the proposed lower bound on $X$ follows immediately. Otherwise the inequality also gives $X\gg Z$, so $\log X\gg\log Z$ and $\log\log X\ll\log\log Z$. Substitution gives $X\gg Z\log Z/\log\log Z$. Finally insert the radical upper bound.

The lower bound concerns the cost outside the marked ancestry. Charging its internal dyadic losses as well would weaken the statement for a long marked path. The estimate does not require the example to satisfy a shifted sign condition.
