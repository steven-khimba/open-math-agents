# Restrictions on a single growing chain of simple rows

## Bounded costs before the terminal

Consider a family of fixed residual width. After taking a subsequence, suppose that its growing residual rows consist of one repeated prime power $p^e$, with $p$ growing, followed by a single chain of growing simple primes $x_1,\ldots,x_m$ with $m\ge1$. Suppose the total dyadic cost of the nonterminal growing rows is bounded. Then these rows cannot all tend to infinity. The constant residual rows may absorb arbitrary odd output up to their fixed valuations.

Set $x_0=p^e$. Each simple row has one supplier and each row's odd output to the constant rows belongs to a fixed finite set. Along a subsequence the equations for the chain have the form
$$
x_0+1=A_0x_1,\qquad
x_i+1=A_ix_{i+1}p^{u_i}\ (1\le i<m),\qquad
x_m+1=2^fH p^{u_m},
$$
where $A_i$ are positive fixed even integers, $H$ is a fixed positive odd integer, $f\ge1$, and $u_i\ge0$. If some $u_i>0$, take the first such $i$. Reducing the $i$ previous links and $x_0=p^e$ modulo $p$ gives
$$
0\equiv -1-A_0-A_0A_1-\cdots-A_0\cdots A_{i-1}\pmod p.
$$
This bounded negative integer cannot be zero modulo a growing prime. Thus all $u_i=0$ eventually. Substitution gives
$$
p^e+K=C2^f,\qquad
K=1+A_0+A_0A_1+\cdots+A_0\cdots A_{m-1},\quad
C=H A_0\cdots A_{m-1}.
$$

If $e$ is even, the [quadratic unit equation argument](erdos1052-width5-two-simple-even.md) makes $p^e$ bounded, since $K,C$ are fixed. If $e$ is odd, $e\ge3$ and $2^{v_2(p^e+1)}\le p+1$. The first successor equation then implies $x_1\ge (p^e+1)/(A_0)>p+1$ for large $p$. As $p+1\mid p^e+1$ and $x_1$ is prime, $p+1$ must divide $A_0$. This also bounds $p$. Neither parity is possible.

This excludes the unary chain at arbitrary fixed length when just the terminal has unbounded cost. With one growing repeated row and all other moving rows simple, it also handles every shape without returns and only one row of unbounded cost: every leaf other than that row would have its value bounded by its bounded dyadic cost and bounded odd output. A finite rooted tree with one leaf is a chain.


## Odd repeated exponent at any fixed chain length

The same shape is impossible for odd $e$ even when **all** costs may grow. Define $A_i=2^{c_i}F_i$ for the repeated origin $i=0$ and every simple vertex $i\ge1$, with the fixed odd factors $F_i$ sent to the constant rows. The last row has no simple child, so $x_m+1=A_m p^{u_m}$. Fix all exterior factors on a subsequence.

The bound $A_0\le(p+1)F_0$ gives $x_1\gg_{F_0}p^{e-1}>p+1$. Thus $p+1=2^{c_0}K$ for some $K\mid F_0$. Fix this $K$ on a subsequence and put $H=F_0/K$. The alternating quotient gives
$$
Hx_1=\frac{p^e+1}{p+1},\qquad Hx_1\equiv1\pmod p,\qquad Hx_1\equiv e\pmod {2^{c_0}}.
$$

To bound $e$, cancel the growing simple factors in the product of the row successors and divide by the product of the original rows. This gives
$$
\prod_{i=0}^m(1+1/x_i)=2^C F/p^d,\qquad
C=\sum_{i=0}^m c_i,\quad F=\prod_{i=0}^m F_i,\quad
d=e-\sum_{i=1}^m u_i\ge1.
$$
The inequality holds because the abundance tends to one and $2^CF\ge2$. The [ordered-prefix logarithmic estimate](erdos1052-width5-two-simple.md#logarithmic-estimates-for-the-group) applies with $m+1$ rows. Specifically, after each prefix subtract its exact abundance logarithms from $C\log 2+\log F-d\log p$. The positive remainder is at most $(m+1)/x$ for the next physical row $x$. Applying Matveev successively yields $T\le(C_{m,F}\log p\,\log(2T))^{2^m}$, with $T=\log(2p^e)$ because the simple rows are successively smaller than the repeated row. Hence $e$ is at most a fixed power of $\log p$ for large $p$.

Set $B_1=H$ and $S_i=\sum_{j=1}^i B_j$. At each link set $B_{i+1}=B_i A_i$ after excluding a return. Inductively these coefficients are bounded by fixed powers of $\log p$ and
$$
B_i x_i\equiv 1+S_{i-1}\pmod p,\qquad
B_i x_i\equiv e+S_{i-1}\pmod {2^{c_0}},
$$
where $S_0=0$. The initial congruences were proved above. At row $i$, if $u_i>0$, then $p\mid B_i(x_i+1)$ and hence $p\mid1+S_i$. This is impossible for large $p$ because $1+S_i$ is positive and bounded by a fixed power of $\log p$. The second congruence gives $2^{\min(c_0,c_i)}\mid e+S_i$. Since $2^{c_0}=(p+1)/K$ exceeds $e+S_i$ for large $p$, we get $2^{c_i}\le e+S_i$. Hence $A_i$ is at most a fixed power of $\log p$. For a nonterminal row the identity $B_i(x_i+1)=B_{i+1}x_{i+1}$ now proves the next congruences. The depth is fixed, so these bounds hold through the terminal.

At the terminal we would have $x_m+1=A_m$ bounded by a fixed power of $\log p$. But each step reduces the row by at most a factor $A_i$ and $x_1\gg p^{e-1}\ge p^2$ up to a fixed factor. Thus $x_m$ exceeds $p^{3/2}$ for large $p$. This contradiction excludes a growing odd repeated origin followed by a single simple chain, including transfers back to that origin.
