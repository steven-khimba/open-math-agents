# No gap-one terminal SCC with one repeated origin beyond cost two

Let $X$ be the physical rows of a terminal strongly connected component with one repeated origin $p^e$, $e\ge2$. Every other physical row is a simple prime in the descendant forest of that origin. Write $C$ for the sum of all dyadic costs and $I$ for the odd receipt from outside the component. The component has exact abundance $\prod_{x\in X}(1+1/x)=2^C/I$. If $I=2^C-1$ and $C\ge3$, then no such component exists.

## Receipt and subtree structure

The only repeated base is $p$, so $I=p^h$. Since $p^h=2^C-1\equiv7\pmod8$, the exponent $h$ cannot be even. If $h>1$ is odd, $(p^h+1)/(p+1)$ is an odd integer greater than one dividing $2^C$, impossible. Thus $I=p=2^C-1$, with $p\ge7$. Its primality also forces $C$ to be prime.

Every row $x$ has $x\ge p$, since its abundance factor is at most $1+1/p$. There are at least two rows, since a single row would have to be $p$, whereas the repeated origin is $p^e$ with $e\ge2$. A simple leaf with no odd output would have $x=2^c-1$ and require $c\ge C$, leaving no cost for the repeated origin. There are no such leaves.

Include the repeated origin as the root of the tree and, at each node, consider the complete subtree below it. Let $S$ be its total dyadic cost and let $p^j$ be the total odd output to the repeated origin, counting all valuation units. Every subtree has $j\ge1$ because it has a leaf and no leaf can have zero odd output. The subtree identity is

$$x\prod_{z\text{ in subtree}}(1+1/z)=2^S p^j.$$

A subtree with $j=1$ must be a unary chain terminating in exactly one unit of $p$ output. Each row on that chain has cost at least one, so reconstructing the chain gives $x=2^S p-B$ with $0<B<2^S$. Call its root light. If $j\ge2$, call the root heavy. The abundance bound then gives $x\ge2p^2/(1+1/p)$ at every heavy root.

## A dyadic sum forces one twig to spend almost all cost

The exact abundance implies $\sum_{x\in X} p/x<1$, since there are at least two rows. In particular $U=\sum_{x\text{ light}}2^{-S_x}<1$. If there are light rows, let $K=\max_{x\text{ light}}S_x$ and put $d=C-K$. The number of heavy rows is at most $d$, as the longest light subtree has no heavy row and spends cost $K$. Dyadic integrality gives $U\le1-2^{-K}$. Bounding logarithms by their arguments row by row,

$$1-\frac1{2p}<p\log(1+1/p)<(1-2^{-K})\frac p{p-1}+d\frac{p+1}{2p^2}.$$

If $d\ge2$, rearranging and multiplying by $p$ would give

$$2^d\frac{p^2}{p^2-1}<\frac p{p-1}+\frac{d(p+1)}{2p}+\frac12\le\frac53+\frac{4d}7<2^d,$$

which is contradictory. If there are no light rows then $p\log(1+1/p)<C(p+1)/(2p^2)\le4/7$, also impossible. If the repeated origin is light, then $d=0$, the total internal return is one and $e=2$ directly. When $d=1$, the repeated origin is heavy and it is the only row outside the maximal light twig. The origin has no direct self-payment, so the sole twig supplies exactly one valuation and again $e=2$.

## The forced unary chain contains a composite

If $e=2$, there is exactly one internal return unit, so the entire tree is one unary chain yielding $p$ at its terminal. The expression for its root is

$$p^2=2^C p-\left(1+\sum_{j=0}^{m-1}2^{c_0+\cdots+c_j}\right),$$

where $c_0,\ldots,c_m$ are the successive row costs. Since $2^C=p+1$, the parenthesis equals $p=2^C-1$. Uniqueness of binary expansion forces every cost to be one. The simple rows must be precisely

$$x_j=2^j(2^{C-1}-1)+1\qquad(2\le j\le C).$$

Write $k=v_2(C-1)$. If $C-1$ is not a power of two, choose any prime $q\mid 2^{2^k}+1$. Its order for 2 equals $2^{k+1}$, so $2^{C-1}\equiv-1\pmod q$. The index $j=2^{k+1}-1$ lies in $[2,C]$ and gives $q\mid x_j$. Also $x_j>2^{2^k}+1\ge q$, so $x_j$ is composite. If $C-1$ is a power of two and $C\ge11$, work modulo 11. The order of 2 modulo 11 is 10, and $2^{C-1}-1$ is nonzero modulo 11. One of the ten positions $2\le j\le11$ therefore gives $11\mid x_j$, and $x_j>11$. The prime costs below 11 with $C-1$ a power of two are 3 and 5, yielding $x_3=25$ and $x_3=121$, respectively.

Cost two admits the exact example $(5,9)$ with receipt 3. Several repeated origins are not covered by this argument.

## Small odd gaps force cost into one subtree

Suppose again that there is a sole repeated origin and that its odd receipt is the prime $I=p\ge7$. Let $\delta=2^C-p$ with $1\le\delta<p$. If there is a simple leaf with no odd output, its value $x=2^c-1$ is at least $p/\delta$, so $C-c<\log_2(2\delta)$. Otherwise all subtrees have positive return and the light-heavy argument applies. The exact abundance gives $U<\delta$ and thus $U\le\delta-2^{-K}$ when there is a light twig of maximum cost $K$. With $d=C-K$, the two bounds are

$$\delta-\frac{\delta^2}{2p}<p\log(1+\delta/p)<(\delta-2^{-K})\frac p{p-1}+d\frac{1+\delta/p}{2p}.$$

A light twig must exist. Without one the heavy row bound would give $p\log(1+\delta/p)<C/p<1/2$, using $2^C=p+\delta<2p$ and $2^{(p+1)/2}\ge2p$ for odd $p\ge7$. The lower bound is greater than $\delta/2\ge1/2$.

Since $2^{-K}=2^d/(p+\delta)$, rearranging gives

$$2^d\frac{p^2}{(p-1)(p+\delta)}<\frac{\delta p}{p-1}+d\frac{1+\delta/p}{2}+\frac{\delta^2}{2}.$$

In particular $2^{d-1}<(3\delta+\delta^2)/2+d$. Thus at fixed gap, all but bounded dyadic cost sits on one unary twig with exactly one return unit or on a single pure-dyadic leaf. This applies with no restriction on the other parts of the simple forest.
