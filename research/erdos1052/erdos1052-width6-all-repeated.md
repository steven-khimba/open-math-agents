# The least moving base among repeated rows has even exponent

Fix a bound on the number of residual physical rows. Consider a family with fixed rows and growing rows along a subsequence, where every growing row is repeated and its base tends to infinity. Assume the three conditions below, as in the [bounded downstream reduction](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width).

- Fixed rows have constant prime powers.
- The odd outputs from growing rows go to residual bases. Copies delivered to any one fixed row cannot exceed its fixed exponent.
- Incoming copies from the binary forest may still enter growing repeated rows.

Pass to a further subsequence fixing the odd exterior factor $F_i$ sent by each growing row to the fixed rows. Every growing row must supply a growing base: a growing $p^e$ with $e\ge2$ satisfies $p^e+1> (p+1) F_i$ eventually, whereas $2^{v_2(p^e+1)}\le p+1$. Call a growing row high if its dyadic cost exceeds one. A high row has odd exponent and base $3\bmod4$.

## The least growing prime

Let $p$ be the least growing base. Its exponent must be even eventually. Otherwise pass to a subsequence on which the exponent $e$ is odd. Then $p+1\mid p^e+1$, and every odd prime factor of $p+1$ is at most $(p+1)/2<p$. Thus all of its odd part is delivered to fixed rows and divides $F_p$. In particular $p+1$ has prime support in the fixed set consisting of 2 and the prime factors of the exterior products.

Take the set of growing bases reachable by directed supply from $p$, including $p$. Each odd factor exported from this set goes to a fixed row, since a growing recipient would be reachable and hence included. This is precisely the bounded-exterior situation of the [smooth-successor argument](erdos1052-width5-three-growing-repeated.md#a-smooth-successor-and-three-large-row-values). For completeness, on any forward closure of at most $k$ repeated rows let $X$ and $Y$ be the least and greatest physical row values and $T=\log(2Y)$. With $M=\operatorname{diag}(e_i)-V$ on the closure, its determinant $\Delta$ and the positive weights $u_i=\operatorname{adj}(M)_{pi}$ satisfy

$$
 b\log2+\sum_i u_i\log F_i-\Delta\log p
 =\sum_i u_i\log(1+1/x_i),\qquad b=\sum_i u_i c_i<3\Delta\log p.
$$

Here the same backwards absorption proof works for a reducible closure, because each state can reach external demand backwards and $p$ reaches every state forwards. All coefficients are $O_k((1+T)^k)$ by the determinant and cofactor expansions. The [ordered-prefix estimate](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base), retaining the fixed logarithms from $F_i$, gives $T\le (C_{k,F}\log p\log(2T))^{2^{k-1}}$. In this closure $X\ge p^2$ since $p$ was least and all exponents are at least two. Subtract $\Delta\log(1+1/p)$ from the right-hand side and replace $\log p$ by $\log(p+1)$ on the left. The result is negative for large $p$ because the original positive tail is below $b/X<3\Delta\log p/p^2$. Its absolute value is below $\Delta/p$. Expanding $p+1$ over its fixed prime support gives a nonzero fixed-base logarithmic form with coefficients $O_{k,F}((1+T)^{k+1})$. [Matveev's lower bound](https://www.mathnet.ru/eng/im314) implies $\log p\ll_{k,F}1+\log T$. This contradicts the preceding upper bound on $T$ for $T\to\infty$.

An odd prime dividing an even power plus one is $1\bmod4$. Thus the least growing row is low, and some other growing row is low as well: its base is a recipient of the least row and is $1\bmod4$. If all growing rows are low, the total residual dyadic cost is bounded and so is the binary transfer. In particular with four growing repeated rows and unbounded transfer there can be only one or two high rows.

## If only two growing rows are low

Write $p^e$ for the least growing row **by base**, and $q^f$ for the other low row. All high bases are $3\bmod4$, so the only growing recipient of the even power $p^e$ is $q$. In particular $q\equiv1\pmod4$ and $p^e+1=2F q^v$, $1\le v\le f$.

If $f$ is even, $q$ must likewise supply $p$ as its only growing recipient. Write $q^f+1=2G p^u$ with $1\le u\le e$. If $u<e$ and $v<f$, multiplying the equations gives $pq<4FG$. If $v=f$, substitution gives $p^u\mid2F+1$. If $u=e$, it gives $q^v\mid2G+1$. All three alternatives contradict the growth of the bases. Hence $f$ is odd.

The factor $q+1$ divides $q^f+1$ and has dyadic valuation one. Its odd part grows and must have a growing prime factor. This cannot be $p$, because reducing $p^e+1=2Fq^v$ modulo $p$ would then give $1\equiv 2F(-1)^v\pmod p$, contradicting $p\to\infty$. Therefore some high base $h$ divides $q+1$, and $p<h<q$. The row $q^f$ sends to $h$, so $h$ cannot send back to $q$ by [quadratic reciprocity](erdos1052-k3-all-repeated-exclusion.md). These are necessary graph restrictions even when many growing high rows are present. They leave the one- and two-high cases open at width six with four growing repeated rows.
