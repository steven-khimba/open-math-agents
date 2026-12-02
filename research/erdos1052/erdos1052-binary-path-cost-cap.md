# A cap on high dyadic cost along any binary-forest path

Let $a=v_2(n)$ and let $r$ be any simple row strictly below a simple binary seed root. Write $r+1=2^h w$ with $w$ odd and $h\ge3$. Let $C$ be the sum of dyadic costs of the ancestors on the path from the seed root down to, and excluding, $r$. Then
$$
2h+C+\log_2 w<a+3.
$$
This uses the exact factorisation of $2^a+1$. It allows arbitrary odd transfer, depth and branching, including at the ancestors and at $r$.

For an edge from a simple parent $x$ to its simple child $y$, write $x=A_i y-1$ where $A_i=(x+1)/y$ is even. Compose these relations along the path. The seed root is $P=Ar-B$, where $A=\prod A_i$, $v_2(A)=C$, and $0<B<A$. The last bound follows by induction: if $P=A'x-B'$ with $B'<A'$, substitution of $x=A_i y-1$ makes the new constant $A'+B'<2A'\le A'A_i$. Put $R=(2^a+1)/P$. This is an odd positive integer and includes every other prime factor of the binary seed, with multiplicity.

We first have $h+C\le a$. Indeed $P\ge A(r-1)+1$ and $r-1\ge2^h-2>2^{h-1}$ for $h\ge3$. If $h+C>a$, then $P>2^{h+C-1}+1\ge2^a+1$, impossible. Now
$$
2^a+1=R(Ar-B)\equiv-R(A+B)\pmod{2^{h+C}}.
$$
Since $2^a$ vanishes modulo this power, the positive integer $1+R(A+B)$ is a multiple of $2^{h+C}$. Using $A+B<2A$ consequently gives
$$
2^a+1=R(Ar-B)>
\frac{(2^{h+C}-1)(2^h w-2)}{2}
>2^{2h+C-2}w.
$$
In the last inequality, $h\ge3$ and $C\ge1$ give $(1-2^{-(h+C)})(1-2/(2^h w))>1/2$. Taking logarithms proves the cap.

In particular no single high-cost row below the seed can spend more than about half the binary exponent. If there are several high-cost rows on the same path, each earlier row consumes part of the ancestral budget $C$ of every later one. The bound also discounts high rows with large odd output $w$. It still allows a fixed number of high rows spread across different paths. The [first-generation mass inequality](erdos1052-fixed-transfer-upper-seed.md) and the [second-generation carry bounds](erdos1052-fixed-transfer-phase-carry.md) address the simultaneous contribution of several rows.
