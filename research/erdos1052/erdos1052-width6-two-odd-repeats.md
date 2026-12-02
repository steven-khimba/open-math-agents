# Width six with two growing repeated rows and an odd exponent

Suppose the binary transfer grows without bound at residual width six, with two growing repeated rows and two growing simple rows. The [width-five bound](erdos1052-width5-transfer-bound.md) and [two-row classification](erdos1052-two-row-mersenne-anchor.md) give the fixed pair $(9,5)$ or $(27,7)$. The simple row of that pair is already fully supplied. Every odd output from a growing row to a fixed base is therefore supported on 3, with bounded multiplicity. Fix those exterior factors by taking a subsequence. The two growing repeated origins [must reach each other](erdos1052-width6-two-repeated.md).

## Separate direct children with two low repeated rows

Suppose both repeated rows cost one and each has a different direct simple child. Write $p<q$ for their bases and $s,t$ for their respective children. The low repeated exponents are $e,f$.

### Both exponents odd

Because $p+1$ divides $p^e+1$ and $q>p$, the growing odd part of $p+1$ is exactly $s$. Thus $p+1=2Ks$ for a fixed power $K$ of 3, and $s<p$ prevents $s$ from supplying either growing repeated base. Cancelling $p+1$ gives
$$
\frac{p^e+1}{p+1}=Hq^h,\qquad h>0.
$$
Here $h$ must be positive because the quotient grows. If $p\mid q+1$, reduction modulo $p$ gives $1\equiv H(-1)^h$, hence $H=1$ and $h$ even for large $p$. This contradicts the square case of the Nagell–Ljunggren equation at negative base. [Terai, Lemma 2.1](https://doi.org/10.1017/S0004972713000981)

Thus $q+1=2Lt$ for a fixed power $L$ of 3, and cancelling gives
$$
\frac{q^f+1}{q+1}=Jp^v,\qquad v>0 .
$$
Each divisor $d>1$ of $e$ needs a distinct primitive odd prime at order $2d$ for base $p$. The only possible prime is $q$, since $s$ is in the baseline and 3 cannot have that order. Likewise the primitive prime at each such order for $q$ must be $p$. Therefore $e,f$ are prime and $\operatorname{ord}_p(q)=2f$, so $f\le(p-1)/2$. Odd lifting gives $H,J\in\{1,3\}$, with $H=3$ requiring $e=3$ and $J=3$ requiring $f=3$.

If $H=3$, then $h=1$ because $q>p$ and $(p^3+1)/(p+1)<p^2$. Thus $q=(p^2-p+1)/3$. This makes $(q^f+1)/(q+1)\gg q^2\gg p^4$, contradicting $Jp^v\le3p^3$. Hence $H=1$. Put
$$
\alpha_p=\log(1+1/p)-\log(1+p^{-e})>0,\qquad
\alpha_q=\log(1+1/q)-\log(1+q^{-f})>0.
$$
Eliminating $\log q$ from the two quotient equations gives
$$
\big((e-1)(f-1)-hv\big)\log p
=h\log J+(f-1)\alpha_p+h\alpha_q.
$$
The last two terms sum to less than one because $h\le f\le(p-1)/2$ and $q>p$. If $J=3$, then $f=3$ and $h\le3$, so the whole right side is bounded. If $J=1$, it is also bounded. Its strict positivity makes the coefficient of $\log p$ a positive integer, a contradiction.

### Only the smaller repeated exponent is odd

The same baseline argument gives $p+1=2Ks$ and makes $s$ terminal among the growing rows. Write $s+1=2^c L$ with $L$ a fixed power of 3. Thus
$$
p+B=2K(s+1),\qquad B=2K+1,
$$
has fixed support on 2 and 3. The other simple child $t$ is low, since it receives from the even power $q^f$. It must send to a growing base, since its dyadic cost and exterior factor are bounded. Hence $t\ge2p-1$.

Use the [adjugate identity for the two origin groups](erdos1052-terminal-component-determinant.md#the-valuation-matrix-and-its-inverse), with group at $p$ containing $s$ and group at $q$ containing $t$. If $u_p,u_q$ are the weights in the row at $p$, then $0<u_q\le u_p$. In the identity the dyadic coefficient is at least $cu_p$, while the positive tail is bounded by $u_p$ times the sum of all four reciprocal row values. Since $c\log2=\log p+O(1)$ and the exterior logs are nonnegative, this gives $u_p/\Delta\le1+o(1)$. The normalised positive tail is at most $(2K+1/2+o(1))/p$ because $s=(p+1)/(2K)$, $t\ge2p-1$ and $q^f,p^e\ge p^2$.

Shift $\log p$ to $\log(p+B)$ in the adjugate form. The resulting form on 2 and 3 is strictly negative because the term subtracted is $\Delta\log(1+B/p)$, and its magnitude is $O(\Delta/p)$. The [ordered-prefix estimate](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base), retaining the fixed logarithm of 3 from exterior output, bounds every coefficient by a fixed power of $\log p$. Matveev's fixed-support bound contradicts the size of the form.

### Only the larger repeated exponent is odd

The small repeated row has even exponent, so $p^e+1=2s q^h$ with $h\ge0$, and $s$ is low. Suppose $p\mid q+1$. If $s$ supplies $p$, then $s\equiv q\equiv-1\pmod p$, and reducing the equation at $p$ gives $1\equiv2(-1)^{h+1}\pmod p$. Otherwise $s$ must supply $q$, since its dyadic cost and exterior factor are bounded. Then $s+1=2G q^m$ for a fixed power $G$ of 3 and $m>0$. Reduction at $p$ gives $1\equiv2(-1)^h(2G(-1)^m-1)\pmod p$. Both residues on the right belong to a fixed finite set of even integers, impossible. Therefore $p\nmid q+1$. The baseline at $q$ is $q+1=2F t$, so $t<q$. The child $t$ must be high, because all other growing rows have cost one. Write
$$
t+1=2^d Lp^u,\qquad q+B=2^{d+1}FLp^u,\qquad B=2F+1,
$$
with fixed powers $F,L$ of 3 and $u\ge0$. This includes every possible growing output at $t$, since it cannot supply $q$ and the simple child $s$ is already supplied.

In fact $s$ supplies $q$. Otherwise $s$ must supply $p$, and $h>0$ is needed for $p$ to reach $q$. The only growing source of $q$ would then be $p$. If $h=f$, the successor of $q^f$, whose odd baseline contains just $t$, must supply $p$ to have unbounded quotient after cancelling $q+1$. Then $q^f\equiv-1\pmod p$, and the equation at $p$ gives $1\equiv2\pmod p$ since $s\equiv-1$. Thus $h<f$, which makes $q\mid D$. The residual abundance identity gives $D/2^d\to K_0$ with $K_0=24$ or 216. If $u>0$, then $q/2^d\to\infty$ and $q>D$. If $u=0$, the odd integer $D/q$ converges to $K_0/(2FL)$, which cannot be an odd integer because $K_0/(2FL)$ has positive dyadic valuation. Both contradict $q\mid D$.

Consequently $s\ge2q-1$ and $p^e=2s q^h-1\ge4q-3$. If $u>0$, every growing physical row is at least a constant times $q$, while $2^d=o(q)$. The positive integer $K_0 2^d-D$ is then $O(2^d/q)=o(1)$ by the exact residual abundance identity. If $u=0$, shift by $B$ at $q$ instead. As in the preceding case, the dyadic contribution of $t$ bounds the normalised adjugate weights at $q$ and $p$ by $1+o(1)$. The normalised positive tail has coefficient at most $2F+1/2+1/4+o(1)$ at $1/q$, below $B=2F+1$. The shifted fixed-support form is nonzero and of size $O(\Delta/q)$, contrary to Matveev with the ordered-prefix coefficient bound at $q$.

Thus separate direct children are impossible when both growing repeated rows are low and at least one exponent is odd.

## The smaller repeated row is high and its direct child divides its baseline

Keep the separate direct children $s,t$ of $p^e,q^f$ with $p<q$. Suppose the row at $p$ is high and $s\mid p+1$. Then $s<p$, so $s$ is terminal among the growing rows. The path from $p$ to $q$ must therefore be a direct edge. Reciprocity prevents the reverse direct edge, so $q$ has sole growing recipient $t$, and $t$ must supply $p$. Write
$$
p+1=2^c K s,\quad s+1=2^d L,\quad
\frac{p^e+1}{p+1}=Hq^h,\qquad h>0,
$$
where $K,L,H$ are fixed powers of 3. Here the capacity at $q$ gives $h\le f$, while $q>p$ gives $h<e-1$ from the quotient equation.

In this configuration the [ordered-prefix estimate](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base) at $p$, retaining the fixed logarithm of 3, bounds the logarithms of all row sizes and all coefficients below by fixed powers of $\log p$. We first give a positive form of size $O((\log p)^{O(1)}/p)$ involving fixed primes and $\log(p+1)$ with a positive coefficient.

If $f$ is odd, $q+1$ has fixed prime support on 2 and 3. Indeed the sole growing recipient $t$ must have primitive order $2f$, so $t\nmid q+1$. The positive form is
$$
(e-1)\log(p+1)-h\log(q+1)-\log H
=e\log(1+1/p)-h\log(1+1/q)-\log(1+p^{-e}).
$$
Positivity follows from $q>p$ and $h<e-1$.

If $f$ is even, $q^f+1=2t$ and $t$ has dyadic cost one. The child cannot supply $q$, since $q\mid t+1$ would give $1\equiv-2\pmod q$. Thus $t+1=2G p^u$ for a fixed exterior factor $G$ and $u>0$, and $q^f+3=4G p^u$. Eliminating $\log q$ from this equation and the quotient at $p$ gives
$$
A\log p-f\log H-h\log(4G)
=f\big(\log(1+1/p)-\log(1+p^{-e})\big)+h\log(1-3/(4G p^u)),
\qquad A=(e-1)f-uh .
$$
The right side is positive for large $p$ because $h\le f$, $u\ge1$ and $G\ge1$. Thus $A>0$. Replacing $\log p$ by $\log(p+1)$ yields the required positive form, with coefficient $A$ at $\log(p+1)$.

For either form, replacing $p+1=2^c K s$ by $2^c K(s+1)$ adds a positive term bounded by a fixed power of $\log p$ divided by $s$. All remaining logarithms in the replaced form have fixed support on 2 and 3. Matveev's lower bound therefore forces $s$ to be at most a fixed power of $\log p$. Return to the original positive form, expanding $p+1$ as $2^c K s$. The extra argument $s$ has logarithmic height $O(\log\log p)$, so Matveev gives a lower bound of the form $\exp(-O((\log\log p)^2))$. This contradicts the upper bound $O((\log p)^{O(1)}/p)$.
