# Fixed-support payments from one binary seed factor

Fix a finite set \(R\) of odd primes and let \(a\ge1\). Let \(q>1\) be
an integer divisor of \(2^a+1\), put \(I=(2^a+1)/q\), and let \(T\)
be a positive divisor of \(q+1\) supported on \(R\). Uniformly over
\(q,T\) as \(a\) tends to infinity,
\[
 \log_2 T\le \log_2 I+o_R(a),\qquad
 \log_2 T\le a/2+o_R(a).
\]
Here the first uniform assertion means that for every
\(\varepsilon>0\) the error is at most \(\varepsilon a\) once \(a\)
is sufficiently large depending on \(R,\varepsilon\). The implied
threshold is not made effective.

## Subspace theorem argument

Set \(x=2^a\) and \(y=I(q+1)=x+I+1\). Take
\(S=\{\infty,2\}\cup R\). Use the independent real forms \(X-Y,X\)
and use the coordinate forms \(X,Y\) at each finite place in \(S\).
Since \(T\mid y\) and \(x=2^a\), their unnormalised product is bounded
by
\[
 |x-y|\,x\,|x|_2|y|_2
 \prod_{r\in R}|x|_r|y|_r
 \ \le\ (I+1)/T.
\]
If \(T>2^{\varepsilon a}I\), this product is at most
\(2^{1-\varepsilon a}\). Divide \((x,y)\) by its common divisor.
The divisor is a power of two, so this scaling preserves the product
by the product formula. For the resulting primitive integer vector
\((u,v)\), all finite local sup norms are one. Its projective height
is \(H=\max(|u|,|v|)\le y\le 2^{a+1}\) and its real sup norm is \(H\).
Thus the normalised product is less than \(H^{-2-\varepsilon/2}\)
for all sufficiently large \(a\).
The [Schmidt–Schlickewei Subspace Theorem, projective form](https://www.rivmat.unipr.it/fulltext/2004-3s/pdf/12.pdf)
then places the projective points \([x:y]\) in finitely many rational
lines, equivalently finitely many rational slopes. But
\(q+1\ge T>2^{\varepsilon a}\) forces \(q\) to infinity, and
\[
 y/x=1+(I+1)/2^a>1,\qquad
 (I+1)/2^a=(1+2^{-a})/q+2^{-a}\longrightarrow0.
\]
Finitely many such slopes cannot converge to one from above. This
proves the first inequality. Since \(q\ge3\), \(T\le q+1\le4q/3\).
Adding the resulting logarithmic bound to the first one and using
\(Iq=2^a+1\) gives the second.

## A phase escape for binary exponents that are powers of two

Let \(a=2^s\) with \(s\ge3\). Since \(2^a+1\equiv2\bmod3\), it has
a prime factor \(q\equiv2\bmod3\). Every such prime factor has
\(\operatorname{ord}_q(2)=2^{s+1}\). In particular \(q\equiv1\bmod8\).
Quadratic reciprocity gives \((2/q)=1\), hence
\(v_2(q-1)\ge s+2\). The odd output of a simple row \(q\) is
\((q+1)/2=3^k M\), where \(k=v_3(q+1)\ge1\) and \(3\nmid M\).
It satisfies
\[
 3^k M\equiv1\pmod{2^{s+1}}.
\]
For \(R=\{3\}\), the half-size bound excludes \(k\ge2^{s-1}=a/2\)
for all sufficiently large \(a\), because then
\(\log_2(3^k)\ge(\log_2 3)a/2>a/2\) by a fixed positive multiple
of \(a\). Hence \(t=v_2(3^k-1)<s+1\): LTE gives \(t=1\) for
odd \(k\) and \(t=2+v_2(k)\) for even \(k\).
The congruence now forces \(v_2(M-1)=t\). In particular \(M>1\),
and at least one of its prime factors \(r\) satisfies \(v_2(r-1)\le t\).
Otherwise their product would be \(1\bmod 2^{t+1}\). Thus the simple
seed row has an odd child other than 3, with phase below \(s+1\),
unless it is itself a repeated rather than simple row. The same
order and congruence calculations hold for general even \(a\)
with \(s=v_2(a)\ge3\); the asymptotic exclusion of \(k\ge2^{s-1}\)
then needs \(2^{s}\log_2 3>a\) by a fixed relative margin.

There is also an elementary unconditional exclusion of \(M=1\) for
\(s\ge3\), valid with \(s=v_2(a)\). If \(M=1\), then
\(q=2\cdot3^k-1\) and \(2\equiv3^{-k}\bmod q\).
The high phase of \(q\) forces \(k\) even. The 2-adic valuation of
the order of \(3^k\) is at most \(v_2(q-1)-v_2(k)\), and the
latter equals 3 by LTE. But the 2-adic valuation of the order of
2 modulo \(q\) is \(s+1>3\), a contradiction. This excludes a
pure power of 3 as the whole odd output even for small \(a\)
in the stated range.
