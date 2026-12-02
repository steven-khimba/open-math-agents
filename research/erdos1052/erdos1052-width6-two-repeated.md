# The two growing repeated origins must reach each other at width six

In a hypothetical family with unbounded binary transfer at residual width six, [exactly four rows grow](erdos1052-width5-transfer-bound.md). Suppose two of them are repeated and two simple. Then each growing repeated origin must reach the other by a directed path of odd successor factors. The intervening vertices on such a path can be simple.

## No forward closure with one growing repeated origin and at most two simple rows

All odd output from a growing row into the fixed rows can be fixed on a subsequence, since it is bounded by the fixed demands. A forward-closed subset of the growing supply graph therefore has bounded exterior odd output. All its included simple descendants have unique suppliers and receive nothing from outside this subset when they descend from its sole repeated origin.

Take the forward closure of a growing repeated origin $p^e$. Suppose it contains no other growing repeated origin. With no growing simple descendant, we would have $p^e+1=2^c F$, with $F$ fixed. Since $2^c\le p+1$, this bounds the repeated row. With one simple descendant, the [single-chain argument](erdos1052-terminal-cost-simple-chain.md) gives a contradiction for odd $e$ and also for even $e$, since then the nonterminal dyadic cost is one.

Consider two simple descendants. If they form a chain, the same result applies: for even $e$ the first simple prime dividing $p^e+1$ is $1\bmod4$, so it and the origin have cost one. The terminal may have arbitrary cost. For an odd-exponent fork the [logarithmic and congruence arguments](erdos1052-width5-two-simple.md#odd-exponent-and-a-fork) apply verbatim, because all equations and estimates use only the three growing rows and their fixed exterior factors.

In an even-exponent fork, let the two simple primes be $q,r$. They divide $p^e+1$, so they are $1\bmod4$ and both have cost one. The equations are
$$
p^e+1=2Fqr,\qquad q+1=2Gp^u,\qquad r+1=2Hp^v.
$$
Since $q,r$ grow, the fixed exterior factors force $u,v>0$ eventually. Now $q,r\equiv-1\pmod p$, and reducing the first equation modulo $p$ gives $p\mid 2F-1$. This fixed positive integer cannot have a growing prime divisor.

Thus the forward closure cannot contain just one repeated origin. Applying this to each of the two growing repeated origins proves mutual reachability.

## Consequence when both repeated exponents are even

Every simple prime supplied directly by an even power is $1\bmod4$. If both simple rows were direct children of the two even repeated rows, all four growing rows would have cost one and the total residual dyadic cost would be bounded. Hence the simple rows make a chain $p^e\to q\to r$, and $r$ must have unbounded dyadic cost. The other repeated row has only one possible growing recipient, the base $p$, since both simple receivers are already supplied. Its exponent is even, so its entire successor is prime to 3. By the [classification of the two fixed rows](erdos1052-bounded-denominator-finiteness.md#classifying-the-bounded-two-row-part), the sole fixed receiving base available to a growing row is 3. The other repeated row $t^f$ therefore satisfies $t^f+1=2p^v$, $1\le v\le e$. The row $p^e$ must reach $t$ either directly or through $q$ or $r$ by the mutual reachability result.

## Two high simple rows attached to different low repeated rows

Suppose each repeated origin directly supplies one of the two high simple rows, and both repeated rows are low. Write $p<q$ for the repeated bases and $s,t$ for their respective simple children. Both repeated exponents $e,f$ are odd, since an even power cannot supply a prime $3\bmod4$. The whole odd output to the fixed rows is supported on 3, with bounded multiplicities.

The growing odd part of $p+1$ can contain neither $q>p$ nor the already-supplied $t$. It must therefore contain $s$, and $p+1=2Ks$ for a fixed power $K$ of 3. Because $p^e+1$ contains just one copy of $s$, cancellation gives
$$
\frac{p^e+1}{p+1}=Hq^h
$$
with $H$ a fixed power of 3 and $h>0$. Without $q$ the quotient would be bounded. The prime $s$ cannot return to its direct donor $p$ by reciprocity. It cannot supply $q$ because $s<p<q$ and an odd divisor of $s+1$ is at most $(s+1)/2$. So $s$ is terminal among the growing rows.

Now $p$ cannot divide $q+1$. If it did, reduction of the displayed quotient modulo $p$ would give $1\equiv H(-1)^h\pmod p$, forcing $H=1$ and even $h$ eventually as $p$ grows. Then the displayed quotient would be a square, which is impossible by [Ljunggren's theorem for negative bases, as stated and applied in Terai's Lemma 2.1](https://doi.org/10.1017/S0004972713000981) with base $-p$ and odd exponent $e\ge3$. Consequently $q+1=2L t$ for a fixed power $L$ of 3 and
$$
\frac{q^f+1}{q+1}=Jp^v
$$
with $J$ a fixed power of 3 and $v>0$.

For each divisor $m>1$ of $e$, the [Bang–Zsigmondy theorem](https://zenodo.org/records/2131326) applied at order $2m$ gives a prime dividing the first quotient with that order for base $p$. There is no exceptional case here for an odd base and $2m\ge6$. Such a prime differs from 3, so it must be $q$. Distinct $m$ would require different orders at $q$, hence $e$ is prime. Likewise $f$ is prime. Lifting the exponent at 3 shows $H,J\in\{1,3\}$, with $H=3$ requiring $e=3$ and $J=3$ requiring $f=3$. In the first case $h=1$ since $p<q$ and $(p^3+1)/(p+1)<p^2$. The branch remains open under these restrictions.
