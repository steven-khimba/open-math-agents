# A uniform binary forest tail at squarefree transfer

Let $n$ be unitary perfect, $a=v_2(n)$, and $D$ the total [binary transfer into repeated odd bases](erdos1052-compressed-suppliers.md). Let $\mathcal F$ be the simple forest of the binary group. If $D$ is squarefree, then there is an absolute effective constant $K$ such that
\[
   \sum_{p\in\mathcal F,\ p>T}\log(1+1/p)
       \le \frac{K}{\log(3+T)}\qquad(T\ge3).                         \tag{1}
\]
This allows arbitrary width, branching, depths and number of receiving bases. In particular a binary simple forest with abundance sufficiently close to two has a charged row below one absolute cutoff, even if its squarefree transfer grows.

## Large rows that transfer to repeated bases

Call a simple row charged when it sends a factor to a repeated base. Write the successor of a charged row as $p+1=2^c U W$, where $U>1$ is its repeated output and $W$ is the product of its immediate simple children. The charge products $U$ are pairwise coprime by squarefreeness of $D$. Also a simple child belongs to just one supplier. Let $Y\ge2$.

If $W>1$, select a prime $q\mid U$ and a simple child $r\mid W$. Across this class of rows the selected $q$ are distinct and the selected $r$ are distinct. We have $p-1\ge qr$. Among these rows with $p>T$, those with $q\le Y$ or $r\le Y$ contribute $O(Y/T)$ to the sum of $1/(p-1)$. For the others, Cauchy–Schwarz bounds the sum by
\[
 \sum\frac1{qr}
 \le
 \left(\sum_{q>Y}\frac1{q^2}\right)^{1/2}
 \left(\sum_{r>Y}\frac1{r^2}\right)^{1/2}
 \ll \frac1Y .
\]
If $W=1$ and $U$ is composite, select its least prime $q$. Then $U\ge q^2$ and $p-1\ge q^2$. The selected primes are again distinct. Splitting at $Y$ gives the same bound. Taking $Y=\sqrt T$ makes these two contributions $O(T^{-1/2})$.

The remaining rows have $p=2^c q-1$ with $q$ prime. The existing [uniform two-residue upper-bound sieve](erdos1052-rough-terminal-sieve.md#a-uniform-sieve-estimate), with no excluded primes and with $B=2^c$, bounds the number of such prime pairs with $q$ in $(Z,2Z]$ by $O(Z/(\log Z)^2)$, uniformly in $c$. Indeed both primes exceed $Z$, so $q(2^c q-1)$ has no odd prime divisor up to $Z$. Summing the dyadic intervals gives, uniformly in $c$,
\[
 \sum_{\substack{q>X\\q,\;2^c q-1\text{ prime}}}\frac1q
 \ll \frac1{\log(3+X)}\qquad(X\ge1).
\]
Using $p-1\ge 2^{c-1}q$, the rows with $p>T$ have total reciprocal bound
\[
 \ll \sum_{c\ge1}\frac{2^{-c}}{\log(3+(T+1)/2^c)}
 \ll \frac1{\log(3+T)}.
\]
For the last estimate, at $c\le(\log_2 T)/2$ use a denominator comparable to $\log T$ and sum the geometric numerators. The remaining geometric tail is $O(T^{-1/2})$. The same bound with $X=1$ applies to terms where $(T+1)/2^c<1$.

## From charged rows to the entire forest

The simple ancestors of one row form a path, and their prime values satisfy $y-1\ge2(x-1)$ at each upward step. Thus the row and its simple ancestors have log abundance at most $2/(p-1)$. The part above $T$ of a path from any row $p\le T$ has log abundance $O(1/T)$ by starting at the first row above $T$. The charged rows with $p>T$ and their simple ancestors therefore contribute $O(1/\log(3+T))$ by the preceding estimates. There are at most $\pi(T)\ll T/\log(3+T)$ charged rows with $p\le T$, so the tails of their ancestor paths meet the same bound. Counting overlap twice only increases these estimates.

Erase from $\mathcal F$ every charged row and its simple ancestors. Each remaining simple child of a surviving row also survives, since an ancestor of an erased child would be erased. The remainder is a pure forest. Every row of this forest lies on an ancestor path from a Mersenne terminal. There are at most $\log_2(T+1)$ terminals at most $T$, and each contributes an upper path tail of $O(1/T)$. Terminals above $T$ contribute $O(1/T)$ in total by summing $1/(2^j-2)$ over their distinct exponents. The pure remainder therefore contributes $O(\log(3+T)/T)$. This proves (1).

## A fixed small charge when the residual gap is small

Assume $D>1$ and let $C$ be the dyadic cost of $\mathcal F$, with residual cost $c=a+1-C$. Write $G=2^c-D>0$. Binary cancellation gives
\[
 A(\mathcal F)=\frac{2^C D}{2^a+1}
             =2-\frac{2^C G+2}{2^a+1}.
\]
Take $\eta=1/20000000000$ from the [uniform pure forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). Choose an absolute effective $T_0$ so that the right side of (1) is at most $\eta/8$. If no row $p\le T_0$ is charged, the prefix through that cutoff is pure, since simple children are smaller than their supplier. Its abundance is below $2-\eta$, or is one if the prefix is empty. The entire binary simple abundance is then below $(2-\eta)e^{\eta/8}<2-\eta/2$. Consequently
\[
  \frac{2^C G+2}{2^a+1}<\frac{\eta}{2}
  \quad\Longrightarrow\quad
  \text{some binary simple row }p\le T_0
  \text{ supplies a repeated base }q\le (T_0+1)/2 .
\]
In particular this holds eventually when $a\to\infty$ and $G/D\to0$. The same receiving base has $q^{e_q}\ge D/G$, by comparing its row abundance with the full residual abundance $1+G/D$. Therefore $e_q\ge\log(D/G)/\log q$ at a bounded receiving base. For $G$ fixed and $C=o(a)$ this is a linear lower bound in $a$. The charge is from a simple row and is separate from direct binary supply. For comparison, the direct repeated portion $D_0$ divides $\gcd(D,2^a+1)$. When $C\ge1$, it therefore divides $2^{C-1}G+1$, since $2^a+1-2^{C-1}D=2^{C-1}G+1$.

The uniform tail also permits local limits of such binary forests without losing abundance. From any sequence, pass diagonally to a subsequence on which the membership of every fixed prime is eventually constant. The sum through each fixed cutoff then stabilises and (1) uniformly bounds the rest. A sequence of squarefree-transfer forests with abundance tending to two must therefore yield a locally consistent limiting forest with abundance exactly two. Each fixed successor has the same simple children and repeated charges along the subsequence, so no repeated base is charged twice in the limit. The limit need not be finite. This argument leaves open whether such an infinite forest can have abundance exactly two.

## Bounded charge multiplicity

There is a quantitative version for non-squarefree transfer. Put
\[
 M(Y)=\sum_{q\le Y}v_q(D),\qquad S(Y)=\sum_{q>Y}\frac{v_q(D)}{q^2}.
\]
In the first two classes of charged rows, a selected prime $q$ occurs at most $v_q(D)$ times. The chosen simple children remain distinct. The same proof bounds the entire log abundance above $T$, for any $Y\ge2$, by a constant times
\[
 \frac1{\log(3+T)}
   +\frac{M(Y)+Y}{T}+S(Y)+\sqrt{S(Y)/Y}.
\]
Thus any uniform bound on the individual valuations of $D$ gives a uniform tail by taking $Y=\sqrt T$. More generally a family has a uniform tail whenever $M(Y)$ is uniformly bounded for each fixed $Y$ and $S(Y)$ tends uniformly to zero as $Y\to\infty$. Neither condition is known here for unrestricted transfer.

There is a uniform relative gap when the repeated exponents on the support of $D$ are bounded by some $B$. The same bound on the valuations of $D$ gives a cutoff $T_B$ with tail at most $\eta/8$. If the binary simple abundance is below $2-\eta/2$, its exact formula gives
\[
  \frac{\eta}{2}
  < A(\mathcal F)\frac{G}{D}+\frac{2}{2^a+1}
  < 2\frac{G}{D}+\frac{2}{2^a+1},
\]
so $G/D>\eta/8$ for sufficiently large $a$. Otherwise the small-charge argument forces a binary recipient $q\le(T_B+1)/2$. Its row then gives $G/D\ge q^{-e_q}\ge(2/(T_B+1))^B$. This gives an effective positive lower bound on $G/D$ for all large $a$ depending only on $B$, with no rank bound and no restriction on the exponents at repeated bases outside the binary transfer support.
