# Two growing repeated rows and one growing simple row at width five

At residual width five and unbounded binary transfer, the [bounded-group argument](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width) leaves two fixed physical rows and three growing ones along a subsequence. Exactly one growing simple row is impossible. Throughout, the odd output from a growing row to the two fixed rows is bounded by the fixed recipient exponents. Pass to a subsequence fixing these exterior factors $F_i$. Fixed rows eventually send nothing to growing bases.

Suppose $s$ is the only growing simple row, with the other two growing rows $p^e,q^f$ repeated and their bases tending to infinity. A residual simple row descends from a repeated origin. Its immediate supplier must therefore be one of these two rows, say $p^e$, and supplies exactly one copy. Since every growing repeated row supplies a growing base and $q^f$ cannot also supply $s$, the only growing recipient of $q^f$ is $p$. The bounds on exterior factors are essential in these assertions. In particular $q^f+1\le (q+1)F_q$ would be impossible without a growing recipient.

Use the [sole-recipient and reciprocity arguments](erdos1052-width5-three-growing-repeated.md). An odd exponent at least three with just one growing recipient forces the odd part of its base plus one to divide its fixed exterior factor. A low row has $v_2(x+1)=1$. Thus an odd low repeated row must supply both other growing bases. A high row has higher dyadic valuation and cannot return to its own donor. An even exponent cannot supply a high base, because such a base is $3\bmod4$.

## A high repeated row is impossible

The [smooth-successor argument](erdos1052-width5-three-growing-repeated.md#a-smooth-successor-and-three-large-row-values) applies also to a downstream set of moving origin groups containing simple rows. Here is the precise extension. Take a moving repeated base $t$ and all moving repeated origins reachable from it, grouping their simple descendants with them. Count each odd factor delivered to the fixed rows as part of the bounded exterior output of its origin group. Cancellation of simple edges then gives the group log identity used there. The closed-set inverse has a positive row at $t$, since $t$ reaches every moving origin in this set. For the group's internal odd output $D_i$, cancellation gives $2^{c_i}D_i F_i/t_i^{e_i}=A_i<2$, so $D_i<t_i^{e_i}$. Here $F_i$ is the bounded group exterior output, $c_i$ the group cost and $A_i$ its physical abundance. This yields absorption as in the [closed-set inverse proof](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components). With $X$ the least physical row, $\log A_i<c_i/X$. Thus all the inequalities of the smooth-successor argument hold, including its ordered-prefix bound using the individual physical logarithms with their group weights. In particular it excludes $t\to\infty$ when $t+1$ has fixed prime support and $X\ge c t^2$ for a fixed $c>0$.

If $p^e$ is high, it cannot supply $q$, its donor. Thus $s$ is its only growing recipient. An odd exponent at $q$ is necessary to supply the high base $p$. Since $q$ has one growing recipient, it too must be high. Both $p+1$ and $q+1$ have prime factors confined to 2 and the fixed exterior primes. Also

$$
 s=(p^e+1)/(2^{c_p}F_p)\ge (p^e+1)/((p+1)F_p)\gg p^2
$$

because $e\ge3$. Take the smaller base $t=\min(p,q)$ and its downstream set among the moving groups. Every physical row in this set is at least a fixed positive multiple of $t^2$. The smooth-successor bound gives the contradiction.

If $q^f$ is high and $p^e$ is low, the sole growing recipient $p$ gives $q+1$ fixed prime support. Reciprocity prevents $p^e$ from supplying $q$, so $s$ is the only growing recipient of $p^e$. The two successive lower bounds are

$$
 p^e\ge(q^f+1)/((q+1)F_q)\gg q^2,\qquad s=(p^e+1)/(2F_p)\gg q^2.
$$

Now apply the same bound at $q$, which reaches both other physical rows. This excludes every high repeated row.

## When only the simple row has high cost

With both repeated rows low, $s$ must be high eventually: otherwise the total dyadic cost of the five residual rows stays bounded, bounding the transfer. Supplying the high prime $s$ requires $e$ odd. Thus the low repeated row $p^e$ also supplies $q$. Write

$$
 p^e+1=2F_p s q^h,\qquad q^f+1=2F_q p^v,\qquad h,v\ge1.
$$

If $q\mid p+1$, reduction of the second identity modulo $q$ gives $1\equiv 2F_q(-1)^v\pmod q$, impossible as $q$ grows. Since $p+1\mid p^e+1$ and $p+1$ grows, its odd part must therefore include $s$, which occurs to exponent one. Hence $p+1=2F_0s$ with $F_0\mid F_p$. The high row $s$ cannot return to its donor $p$. Write $s+1=2^dF_sq^j$ with $j\ge0$.

Let $u,w$ be the numbers of copies of $p,q$ delivered by the binary forest. The input balance at $p$ is $e=v+u$. If $u=0$, reducing the second identity above modulo $q$ and using $q\mid p^e+1$ gives $q\mid 1+2F_q$. Consequently $u\ge1$. The total residual dyadic cost is $d+O(1)$, so the binary transfer $D$ satisfies

$$
 p^u q^w\le D\ll 2^d\ll p/q^j.
$$

Both bases grow, forcing $u=1$ and $w=j=0$. Now all copies at $q$ are supplied by $p^e$, giving $h=f$. From $q^f\equiv-1\pmod p$ and the first successor identity we get $1\equiv -2F_p s\pmod p$. Substituting $2F_0s=p+1$ gives $p\mid F_p+F_0$. This bounded positive integer cannot be divisible by the growing prime $p$.

The [transfer bound through five residual rows](erdos1052-width5-transfer-bound.md) combines the cases.
