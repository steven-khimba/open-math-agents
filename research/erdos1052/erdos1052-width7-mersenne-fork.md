# The fixed triple cannot be a Mersenne fork

In the [width-seven fixed-triple reduction](erdos1052-width7-fixed-triple.md#the-one-repeated-row-has-odd-exponent-and-mersenne-base), suppose the repeated row is an odd power $p^e$, $e\ge3$, of a Mersenne prime. Its two direct simple children are distinct terminal Mersenne primes $q=2^b-1<r=2^c-1$. As $p+1$ is a power of two and $e$ is odd, the successor equation reads
$$
A_e(p)=qr,\qquad A_j(x)=\frac{x^j+1}{x+1}\quad(j\text{ odd}).
$$
We show that this equation has no solutions, including when $p=3$. The least-base bound and any bound on the binary exponent are unnecessary for this local argument.

## The smaller child and the exponent

As $b<c$, the identity $qr-1=2^b(2^c-1-2^{c-b})$ gives $v_2(qr-1)=b$. On the other hand
$$
A_e(p)-1=\frac{p(p^{e-1}-1)}{p+1}.
$$
Every Mersenne prime is $3\pmod4$. Thus $v_2(p-1)=1$ and the even-exponent lifting formula gives $v_2(A_e(p)-1)=v_2(e-1)$. In particular
$$
v_2(e-1)=b,\qquad e\ge 2^b+1>q.
$$

If $e$ is prime, then $p^e\equiv-1\pmod q$ and $q\nmid p+1$. The order of $p$ modulo $q$ is therefore $2e$, forcing $q\ge2e+1$. This contradicts $e>q$.

## Composite exponents

For odd $1<i<j$ with $i\mid j$, $A_i(p)$ is a strict, nontrivial divisor of $A_j(p)$. If $e$ had at least three prime factors counted with multiplicity, the partial products of the first one and two would give a chain of two strictly nested nontrivial proper divisors of $qr$. Hence $e$ has exactly two prime factors counted with multiplicity. If $e=uv$ with distinct primes $u<v$, the distinct proper divisors $A_u(p), A_v(p)$ of $qr$ must be $q,r$. This is impossible since
$$
A_u(p)A_v(p)<p^{u+v-2}<\tfrac12 p^{uv-1}<A_{uv}(p).
$$
Here $u,v\ge3$ and $p\ge3$.

It remains that $e=\ell^2$ for an odd prime $\ell$. The factorisation $A_{\ell^2}(p)=A_\ell(p)A_\ell(p^\ell)$ gives $q=A_\ell(p)$, because the second factor is larger. For instance $A_\ell(p)<p^{\ell-1}$, whereas $A_\ell(p^\ell)>p^{\ell(\ell-1)}/2$. As before, $p$ has order $2\ell$ modulo $q$, so
$$
\ell\mid(q-1)/2=2^{b-1}-1.
$$
This order already excludes $q=3$. The Mersenne index $b$ is therefore an odd prime. As $v_2((\ell-1)(\ell+1))=b$, and exactly one of these two even factors has valuation one, $\ell\equiv\pm1\pmod{2^{b-1}}$. The bound $1<\ell\le2^{b-1}-1$ forces $\ell=2^{b-1}-1$. Since $b-1$ is even, $2^{b-1}-1=(2^{(b-1)/2}-1)(2^{(b-1)/2}+1)$ can be prime only for $b=3$. Hence $\ell=3$, $q=7$ and $e=9$.

Finally $A_3(p)=p^2-p+1=q=7$ gives $p=3$, whose other factor $A_3(27)=703=19\cdot37$ is composite. This rules out the final candidate. The fixed triple, if present at width seven, must therefore be a chain. This is a written proof without Lean formalisation.
