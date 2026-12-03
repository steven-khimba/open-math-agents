# Bounding the repeated core through the binary seed

Write a unitary perfect number as \(n=2^a c\prod_{q\in S}q\), where \(c\) is the product of repeated odd prime powers, \(R\) is its prime support, and \(S\) is the set of simple odd primes. Set \(U=\prod_{p\in R}(1+p^{e_p})\), with \(p^{e_p}\) the component of \(c\). The identity is

\[
(2^a+1)U\prod_{q\in S}(q+1)=2^{a+1}c\prod_{q\in S}q.
\]

## Exact split by source

Start one forest from the odd factors of \(2^a+1\) and another from the odd factors of \(U\). At each reached simple prime \(q\), continue to the odd factors of \(q+1\). Stop at repeated primes. Every simple prime is reached. Otherwise the product of unreached primes would divide the product of the odd parts of their successors, which is strictly smaller. A simple prime has only one incoming copy by the exact balance. Thus the two forests have disjoint simple supports \(S_A\) and \(S_C\).

Let \(w_p\) count the copies of \(p\in R\) supplied by the binary seed and by \(q+1\) for \(q\in S_A\). Put \(W=\prod_{p\in R}p^{w_p}\). Let \(b_A\) and \(b_C\) be the powers of two supplied by the two forests, with \(v_2(U)\) included in \(b_C\). Then \(W\mid c\), \(b_A+b_C=a+1\), and

\[
(2^a+1)\prod_{q\in S_A}(q+1)=2^{b_A}W\prod_{q\in S_A}q,\qquad
U\prod_{q\in S_C}(q+1)=2^{b_C}(c/W)\prod_{q\in S_C}q.
\]

For \(c>1\), the second equality shows that the abundance of \(c\) and the simple components in \(S_C\) is \(2^{b_C}/W\), strictly between \(1\) and \(2\). The number \(k\) of those components is at most \(b_C\), since each odd component contributes at least one power of two. In particular \(W>1\).

This makes H1 equivalent to a uniform bound on \(W\) for the same class of unitary perfect numbers. In one direction \(W\mid c\). In the other, suppose \(W\le M\) and list the \(k\) components on the core side as \(x_i\). Then \(2^k\le2^{b_C}<2M\), and

\[
W\prod_i(x_i+1)=2^{b_C}\prod_i x_i.
\]

Apply the generic \(\texttt{product\_bound}\) inequality in [merged Left to Solve PR #41143](https://github.com/lefttosolve2/open-math-agents/pull/41143) with \(C=2^k\). It gives \(c\le\prod_i x_i\le (2M^2)^{2M}\). In particular, unbounded \(e\) for a sole repeated base \(p\) requires unbounded \(w\) when \(W=p^w\), and \(p^w\) is at least of order \(e/\log e\).

## No indirect delivery from the binary side

Suppose \(p\) is the sole repeated base and no simple prime in \(S_A\) supplies \(p\). Then \(w=v_p(2^a+1)\).

First take \(p=3\). The fact \(w>0\) forces \(a\) odd. If \(9\mid a\), the factor \(\Phi_{18}(2)=3\cdot19\) divides \(2^a+1\), and the simple chain \(19\) to \(5\) to \(3\) supplies an indirect copy. Thus \(v_3(a)\le1\) and LTE gives \(w\le2\).

When \(w=1\), the core-side identity forces \(b_C=2\) and abundance \(4/3\). For odd \(e\ge3\), the factor \(3^e+1\) consumes both powers of two, so no core-side simple prime is available. For even \(e\), there is at most one such prime, and the balance requires

\[
q=\frac{3^e+1}{3^{e-1}-1}=3+\frac{4}{3^{e-1}-1}.
\]

Thus \(e=2\) and \(q=5\). When \(w=2\), \(b_C=4\) and the required abundance is \(16/9\). The upper bound for odd \(e\) is \((28/27)(6/5)(8/7)\), since at most two simple components fit the binary budget. For even \(e\) the upper bound is \((10/9)(6/5)(8/7)(12/11)\), allowing at most three. Both are below \(16/9\).

It remains to show \(a=1\) when \(e=2\) and \(w=1\). If an odd prime \(\ell\ne3\) divides \(a\), then \(\Phi_{2\ell}(2)\equiv3\pmod4\). It has a prime divisor \(q\equiv3\pmod4\) of order \(2\ell\) for base \(2\), and Euler's criterion gives \(q\equiv3\pmod8\). The order is exact because a factor of order two would be \(3\), which does not divide \(\Phi_{2\ell}(2)\) for \(\ell\ne3\). Such a \(q\) belongs to \(S_A\). The prohibition on indirect delivery makes every simple prime there \(1\bmod3\). But \(q\equiv3\bmod8\) gives \(v_2(q+1)=2\), so the odd part of \(q+1\) is \(2\bmod3\) and has a prime divisor \(2\bmod3\). That child must be simple and supplies \(3\), a contradiction. Hence \(a\) has no prime divisor other than \(3\), and \(v_3(a)=w-1=0\). The result is \(n=90\).

For fixed \(p\ne3\) and odd \(a\), the same argument gives finiteness. Now \(3\) is simple and already receives its copy directly from \(2^a+1\), so \(3\nmid a\). No other simple binary-origin vertex can supply \(3\) or \(p\). As above, a \(3\bmod8\) seed divisor of order \(2\ell\) cannot be simple. Thus every prime \(\ell\mid a\) equals \(\operatorname{ord}_p(2)/2\). Because \(w>0\), \(a=\ell^j\) for this single odd prime \(\ell<p\). LTE gives \(w=v_p(2^\ell+1)\), independent of \(j\), and hence bounds \(e\). At each fixed \(e\), at most one such \(a\) is possible by the [odd-exponent antichain argument](virtual-odd-layer.md). If \(\ell\equiv2\bmod3\), then \(j=1\). Otherwise \(\Phi_{2\ell^2}(2)\equiv\ell\equiv2\bmod3\) has a simple prime factor \(2\bmod3\) of order \(2\ell^2\), which supplies an extra \(3\).

## One binary-origin leaf carrying all delivery

Suppose the binary-origin simple forest has exactly one leaf \(L\) and all of \(W\) is supplied by \(L+1\), with no direct seed supply. Its single chain has abundance at most \((L+1)/(L-1)\le W/(W-1)\), since \(L\ge2W-1\). Write \(k=b_C-1\). The exact binary-side identity gives

\[
(1+2^{-a})\prod_{q\in S_A}(1+1/q)=W/2^k,\qquad a-k=b_A\ge1.
\]

Consequently \(W>2^k\) and the positive integer \(W-2^k\) satisfies

\[
W-2^k\le \frac{2^k}{W-1}+2^{k-a}\frac{W}{W-1}<2.
\]

Thus \(W=2^k+1\). For a sole repeated base \(p\), \(W=p^w\). If \(w>1\) is odd, the geometric sum in \(p^w-1\) is a nontrivial odd divisor of \(2^k\), impossible. If \(w\) is even, \(p^{w/2}-1\) and \(p^{w/2}+1\) are powers of two differing by two, hence are \(2\) and \(4\). This forces \(p=3\) and \(w=2\). In all cases \(W\le\max(p,9)\), so the exponent of any fixed sole repeated base is bounded in this class.

## One core-origin prime at an even exponent

Suppose \(p^e\) is the sole repeated component, \(e\) is even, and \(S_C\) has at most one simple prime. The odd part \((p^e+1)/2\) is greater than one and not divisible by \(p\), so it must be a simple prime \(q\). Its successor \(q+1=(p^e+3)/2\) has 2-valuation \(1\), since \(p^e\equiv1\bmod8\). The odd part \((p^e+3)/4\) can be supplied only to \(p\), and is greater than one. Thus \(p^e+3=4p^u\) for some \(u\ge1\). This forces \(p=3\), and \(3^{e-1}+1=4\cdot3^{u-1}\) then gives \(u=1\) and \(e=2\). The single core-origin prime is \(q=5\).
