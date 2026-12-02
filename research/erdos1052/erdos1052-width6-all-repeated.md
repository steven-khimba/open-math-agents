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

The factor $q+1$ divides $q^f+1$ and has dyadic valuation one. Its odd part grows and must have a growing prime factor. This cannot be $p$, because reducing $p^e+1=2Fq^v$ modulo $p$ would then give $1\equiv 2F(-1)^v\pmod p$, contradicting $p\to\infty$. Therefore some high base $h$ divides $q+1$, and $p<h<q$. The row $q^f$ sends to $h$, so $h$ cannot send back to $q$ by [quadratic reciprocity](erdos1052-k3-all-repeated-exclusion.md). These are necessary graph restrictions even when many growing high rows are present. The width-six argument below uses the classification of the fixed pair to exclude the two-high case.

## The two fixed pairs exclude two high rows

Now suppose there are four growing repeated rows and the fixed pair is $(9,5)$ or $(27,7)$ as in the [two-row anchor classification](erdos1052-two-row-mersenne-anchor.md). The fixed simple row is already fully supplied by the fixed repeated row. Thus all exterior odd output from the four growing rows goes to 3, with total product at most $27$. We show that exactly one of the four rows can be high along a family of unbounded transfer.

Suppose two are high. By the two-low analysis above, $p^e$ has even exponent, its only growing recipient $q$ is a low base with odd exponent $f\ge3$, and $q>p$. Also $3\nmid p^e+1$ since $p\ne3$. Hence $p^e+1=2q^v$. Write $e=2^t m$ with $m$ odd. Then $p^{2^t}+1$ has dyadic valuation one and has $q$ as its only odd factor. Lifting the exponent at $q$ gives $p^e+1\le (p^{2^t}+1)m$, impossible for $m>1$. Thus $e=2^t$ with $t\ge1$.

In fact $v=1$. If an odd prime $l$ divides $v$, substituting $x=p^{e/2}$ and $y=q^{v/l}$ into Størmer's theorem on $x^2+1=2y^l$ excludes this case. [Abu Muriefah and Arif, Lemma 1](https://doi.org/10.1017/S0004972700031580)

If $v$ is even then $e=2$ is impossible since $q^v\ge q^2>p^2$. Otherwise $4\mid e$. With $a=p^{e/4}$ and $b=q^{v/2}$ we would have $a^4+1=2b^2$. This gives the rational point $(2a^2,4ab)$ on $Y^2=X^3+4X$. That curve has rank zero and rational torsion generated by $(2,4)$ of order four; its finite rational points have $X=0$ or $2$. This contradicts $a>1$. [LMFDB, curve 32.a4](https://www.lmfdb.org/EllipticCurve/Q/32/a/4)

Consequently $q=(p^e+1)/2$, so $q\equiv1\pmod3$. The odd factors of $q+1$ are all high bases: 3 does not divide it, $p\nmid q+1$ for $p>3$ since $2q\equiv1\pmod p$, and $q$ cannot supply itself. Their product with multiplicities is $(q+1)/2>1$. At least one of the two high bases is supplied by $q$ and does **not** divide $q+1$. Indeed, otherwise every growing recipient of $q^f+1$ outside $p$ would divide $q+1$. For each of those odd primes $r$, lifting the exponent gives $v_r(q^f+1)=v_r(q+1)+v_r(f)$. No exterior factor 3 is available since $q\equiv1\pmod3$. Allowing the entire capacity $p^e$ at $p$ yields $q^f+1\le(q+1)f p^e=(q+1)f(2q-1)$, impossible uniformly for $f\ge3$ as $q$ grows, since $q^{f-2}/f\ge q/3$. Thus $(q+1)/2=h^a$ for a single high base $h\equiv3\pmod4$, and $q$ also supplies the other high base $g$.

If $4\mid e$, then $h^a=(p^e+3)/4\equiv1\pmod4$. Thus $a$ is even and $p^e+3=(2h^{a/2})^2$, which lies strictly between the consecutive squares $(p^{e/2})^2$ and $(p^{e/2}+1)^2$. Hence $e=2$. Now $h^a=(p^2+3)/4<p^2<h^2$, forcing $a=1$. In particular $h=(p^2+3)/4\equiv1\pmod3$. Its odd-exponent successor cannot send to 3, and reciprocity prevents it from returning to $q$. If it had a sole moving recipient, the sole-recipient argument would give $h+1=2^c$. This would make $p^2+7=2^{c+2}$, impossible for a growing $p$ by the Ramanujan–Nagell theorem. [Nagell's proof](https://doi.org/10.1007/BF02592006) · [Lean formalisation](https://arxiv.org/abs/2604.09808)

Therefore $h$ supplies both $p$ and $g$. Both $h$ and $q$ supply the high base $g$, so reciprocity prevents $g$ from returning to either one. It must supply $p$, its sole possible growing recipient. At most one copy of $p$ is available there because $e=2$ and $h$ already supplies one. If $k\ge3$ is the high row's odd exponent then $g^k+1\le27(g+1)p$, contradicting $g>p\to\infty$. This eliminates two high rows for both fixed pairs. The case with exactly one high row remains open here.

The elliptic calculation has the following PARI/GP replay.

```gp
E=ellinit([0,0,0,4,0]);
if(ellrank(E)[2]!=0 || elltors(E)!=[4,[4],[[2,4]]],error("rank or torsion"));
if(ellmul(E,[2,4],2)!=[0,0],error("doubling"));
```
