# Height bounds for a single return with fixed exterior

Consider the [even growing fork with fixed exterior](erdos1052-even-growing-stem-fixed-exterior.md) with one return and unbounded exponent. Write its physical rows as $p^e,q,s,t$, with $p\to\infty$ and $e=2^a\to\infty$. The equations in the earlier note give $F=1$ and
\[
 p^e+1=2q,\qquad q+1=2Gst,\qquad
 s=H2^c p^v-1,\qquad t=J2^d-1,
\]
where $G,H,J$ are fixed positive odd integers and $v\ge1$. Put
\[
 A=4G,\quad K=A-3,\quad D=e-v,\quad C=c+d+2,\quad
 W=At+3=AJ2^d-K.
\]
Then $W=kp^v$ for a positive integer $k$ coprime to $p$, for all sufficiently large $p$. Uniformly along the family,
\[
 v\ll\log(2e),\qquad
 \log(2k)\gg\frac{v\log p}{\log(2e\log p)},\qquad
 e\ll \log p\,(\log\log p)^2.
\]
The implied constants may depend on $G,H,J$. In particular the leaf that does not return contains $1-o(1)$ of the logarithmic height of $p^e$. These estimates extend the [empty-exterior return bounds](erdos1052-width6-even-fork-returns.md#exact-return-multiplicity-and-the-cofactor-at-the-first-binary-order) to arbitrary fixed exterior.

## The return and its cofactor

Put $B=H2^c$. The relation $p^e+3=Ast$ gives $p^v\mid At+3$ and $k=ABt-p^{e-v}$. The group abundance satisfies
\[
 1<\mathcal A=(1+p^{-e})(1+1/q)(1+1/s)(1+1/t)
   =2^C GHJ/p^D<2.
\]
Since $d\to\infty$, this forces $D\ge1$ eventually. Now $k\equiv-3B\pmod p$, so $p\nmid k$ once $p\nmid 3H$. This proves $v=v_p(AJ2^d-K)$ exactly.

Both leaves are at least a constant multiple of $p^v$, since $s=Bp^v-1$ and $t=(kp^v-3)/A$. The origin and $q$ are larger than a fixed multiple of $p^v$ as well. Hence $0<\log\mathcal A\ll p^{-v}$. In the positive logarithmic form $C\log2+\log(GHJ)-D\log p$, take $p$ last in [Matveev's weighted coefficient estimate](https://www.mathnet.ru/eng/im314). The weighted coefficient parameter is $O(e)$ because $C=O(e\log p)$. This gives $v\ll\log(2e)$.

Let $T=2e\log p$. The ordered-prefix argument in the earlier fork note already gives $e\le(\log p)^{O(1)}$. If $k>p^{v/4}$, the asserted cofactor bound follows directly. Otherwise $W\le p^{5v/4}$ and $e/v\to\infty$. In this case $s=(p^e+3)/(W-3)$, so after multiplication by $Wv$ the log-abundances from $s,q,p^e$ are $o(1)$. For instance the term from $s$ is $O(vW^2/p^e)=o(1)$. The two expansions at $t=(W-3)/A$ and at $W$ give
\[
 W\bigl(v\log\mathcal A-D\log(1+K/W)\bigr)=vA-DK+o(1).
\]
Here $vA-DK$ is nonzero for large $e$ since $K>0$ and $v=O(\log e)$. The form on the left before multiplication by $W$ is
\[
 (vC-Dd)\log2+v\log(GHJ)-D\log(AJ)+D\log k.
\]
Its coefficients are $O(T^2)$ and its absolute value is $O(e/W)$. Matveev, omitting $\log 1$ terms if needed, gives $\log W-\log e\ll\log(2k)\log(2T)$. Since $\log e=o(\log p)$ and $W\ge p^v$, this proves the cofactor bound.

## Removing the smaller leaf

If $G>1$, the earlier fork argument fixes $c=v_2(G-1)$ eventually, so $c<d$. If $G=1$ then $K=1$ and expanding $4st=p^e+3$ gives $2^{\min(c,d)+2}\mid p^{2^a}-1$. The odd-base dyadic lifting formula yields
\[
 \min(c,d)\le a+v_2(p^2-1)-3\le a+\log_2(p+1)-2.
\]
If $d\le c$ infinitely often then $W=4J2^d-1=O(ep)$. This implies $k=O(e)$ and contradicts the cofactor bound, which gives $\log(2k)\gg \log p/\log(2T)\gg\log p/\log\log p$. Thus $c<d$ here also, and in either case $c=O(\log p)$.

Consequently $\log s=O((v+1)\log p)=o(e\log p)$, and $Ast=p^e+3$ gives $\log t\sim e\log p$. Remove the abundance of $s$ from $\log\mathcal A$. The resulting positive form is
\[
 (d+2)\log2+\log(GJ)+\log s-e\log p
   =\log(1+1/t)+\log(1+1/q)+\log(1+p^{-e})\ll 1/t.
\]
With $p$ last the weighted coefficient parameter is again $O(e)$, since $d=O(e\log p)$ and $\log s=o(e\log p)$. Hence $\log t\ll(1+\log s)\log p\log(2e)$. Dividing by $\log p$ and using $v\ll\log(2e)$ gives $e\ll\log p\,(\log(2e))^2$. The prior polylogarithmic bound for $e$ now proves the stated estimate. These arguments still allow growing $e$ and $p$.

## Conditional exclusion by a bound for primitive sums

The remaining returning family would give the primitive additive triples
\[
 p^e+(As+3)=AJ2^d s.
\]
Indeed $s\equiv-1\pmod p$, and $As+3\equiv-K\not\equiv0\pmod p$ for large $p$. Their radicals are at most $2AJ\,p s(As+3)$, whose logarithms are $O(\log(2e)\log p)$. The logarithm of the right side is asymptotic to $e\log p$. Thus the quotients of the log sum by the log radical tend to infinity. Any bound of the form $z\le C_0\operatorname{rad}(xyz)^{C_1}$ with absolute constants for all positive coprime $x+y=z$ would exclude this family. The [no-return argument](erdos1052-separated-even-stem.md) shows that the usual abc conjecture would also exclude the other surviving fork. This implication is conditional and concerns these four growing rows with fixed exterior.
