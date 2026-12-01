# Spacing of exact binary seed matches along two paths

Take two fixed infinite pure paths of odd primes,
\[
 p_{n+1}=2^{u_n}p_n-1,\qquad
 q_{m+1}=2^{v_m}q_m-1,
\]
with cumulative dyadic costs \(S_n,T_m\) and normalized
limits \(\alpha,\beta>0\). Suppose a fixed odd integer \(D\)
and infinitely many pairs of strictly increasing indices
on both paths give exact roots
\[
 Dp_nq_m=2^a+1.
\]
No synchronization of the multiplier words is assumed.

## Spacing in the binary exponent

Along the matched pairs,
\[
 2^{a-S_n-T_m}
 =D\frac{p_n}{2^{S_n}}\frac{q_m}{2^{T_m}}
     -2^{-(S_n+T_m)}
 \longrightarrow D\alpha\beta .
\]
This limit is positive, so the integer \(a-S_n-T_m\)
is eventually a fixed \(c\), and \(D\alpha\beta=2^c\).
At a matched pair the normalized product defect is
exactly \(2^{-(S_n+T_m)}/D\). The individual errors
are strictly greater than their first omitted terms
\(2^{-S_n-u_n}\) and \(2^{-T_m-v_m}\). Hence
\[
 \begin{aligned}
 D^{-1}2^{-(S_n+T_m)}
 &>\beta 2^{-S_n-u_n}+\alpha 2^{-T_m-v_m}\\
 &\ge 2\sqrt{\alpha\beta}\,
             2^{-(S_n+T_m+u_n+v_m)/2}.
 \end{aligned}
\]
Thus \(u_n+v_m>a+2+\log_2 D\). Any later matched pair
with exponent \(a'\) advances both paths, so
\[
 a'>2a+2+\log_2 D
\]
once the offset \(c\) has stabilized. Individually the
same positive error terms give
\(u_n>T_m+\log_2(D\beta)\) and
\(v_m>S_n+\log_2(D\alpha)\).

The same bounds on \(a'\) hold for two finite matched
pairs with a known common offset \(c=a-S_n-T_m\).
In the comparison, use the later normalized values
in place of \(\alpha,\beta\). Their product is greater
than \(2^c/D\), and the difference between the two
normalized products is strictly less than
\(2^{-(S_n+T_m)}/D\). The finite decrease on either
path includes its first omitted term. Expanding the
product difference with the initial value on the
untouched path also gives
\[
 2^{u_n}>D q_m,\qquad 2^{v_m}>D p_n.
\]
For example that difference is at least
\((q_m/2^{T_m})2^{-S_n-u_n}\).

## Spacing in the path indices

Between two matched pairs with the same offset, write
\(p'=2^u p-A,\ q'=2^v q-B\). If the paths advance by
\(\ell_1,\ell_2\) steps, then \(A,B\) are sums of that
many distinct powers of two, each with constant digit
one. Their product has at most \(\ell_1\ell_2\) nonzero
terms with coefficients at most \(l=\min(\ell_1,\ell_2)\).
The two seed identities give
\[
 2^{u+v}=D(2^u pB+2^v qA-AB)+1,
 \qquad DAB\equiv1\pmod{2^{\min(u,v)}}.
\]

For \(D>1\), set \(M=\min(u,v)\) and truncate \(AB\) at
each of its nonzero exponents below \(M\), appending
\(M\) as the final cutoff. For consecutive exponents
or cutoffs \(j,j'\), the truncated product through \(j\),
multiplied by \(D\) and diminished by 1, is divisible
by \(2^{j'}\). That integer is positive since \(D>1\),
and less than \(Dl2^{j+1}\) by the coefficient bound.
Starting at the constant digit gives
\[
 \log_2(D\min(p,q)) < M
 \le \ell_1\ell_2\log_2(2Dl).
\]
The strict first inequality follows from the pointwise
bounds on the first new costs. In particular if one
path advances by a single step, the other must advance
by order at least \(\log\min(p,q)\) steps for fixed \(D>1\).

For \(D=1\), suppose both paths advance by one step,
so \(A=B=1\). Parity in the exact identity forces
\(u=v\) and \(p+q=2^u\). But \(pq=2^a+1>p+q\) since
\(p,q>1\) are odd, so \(a\ge u\ge2\). The sum forces
\(pq\equiv-1\pmod4\), contradicting \(pq=2^a+1\).

One step on the first path and two on the second are
also impossible at \(D=1\). Write \(v=v_1+v_2\), so
\(A=1,\ B=2^{v_2}+1\). In the exact identity the terms
of least possible valuation on the right occur at
exponents \(u,v_2\), so these must be equal. Dividing by
\(2^u\) gives
\[
 2^{v_1+v_2}=p(2^{v_2}+1)+2^{v_1}q-1.
\]
Hence \(p\equiv1\bmod 2^{\min(u,v_1)}\). If the minimum
is \(v_1\), this contradicts \(2^{v_1}>p>1\). If the
minimum is \(u\le a\), the identity \(pq=2^a+1\) gives
\(q\equiv1\bmod 2^u\), contradicting \(2^u>q>1\).
If the minimum is \(u>a\), the congruence for \(p\)
already contradicts \(1<p<2^a\). By symmetry two steps
on the first path and one on the second are excluded.
Thus each interval at \(D=1\) uses at least four steps
across the paths.

These spacing estimates permit sparse matches. They
also do not force a finite path to extend to any later
matched pair.

## Spacing for more than two exact roots

The same finite comparison works for \(h\ge2\) pure paths.
Suppose all paths advance between two exact products
\(D\prod_i p_i=2^a+1\) and \(D\prod_i p_i'=2^{a'}+1\)
with the same offset between \(a\) and the sum of their
cumulative costs. Write \(s_i\) for the initial cumulative
cost, \(u_i\) for the first new cost on path \(i\), and
\(S=\sum_i s_i\). The later normalized values \(y_i\)
have product greater than \(2^c/D\), and the difference
between the two normalized products is less than
\(2^{-S}/D\). Expanding the product of the later values
plus the individual positive decreases gives
\[
 D^{-1}2^{-S}
   >\sum_{i=1}^{h}2^{-s_i-u_i}\prod_{j\ne i}y_j
   \ge h\,2^{-(S+\sum_i u_i)/h}
            \left(\prod_i y_i\right)^{(h-1)/h}.
\]
Thus \(\sum_i u_i>(h-1)a+h\log_2 h+\log_2D\) and
\[
 a'> ha+h\log_2 h+\log_2D .
\]
The pointwise comparison using the initial values on all
other paths gives \(2^{u_i}>D\prod_{j\ne i}p_j\).

Let \(M\) be the least total cost advanced on any path,
and \(\ell_i\) the step counts. The affine offsets \(A_i\)
have \(\ell_i\) unit terms. Their product has at most
\(K=\prod_i\ell_i\) terms, with grouped coefficients at
most \(l=K/\max_i\ell_i\). The root congruence now reads
\(D\prod_i A_i\equiv(-1)^h\bmod2^M\). If \(h\) is odd
or \(D>1\), subtracting \((-1)^h\) from \(D\) times
any initial part of this product gives a nonzero integer.
The same digit bound therefore gives
\[
 \log_2\left(\frac{D\prod_i p_i}{\max_i p_i}\right)
     <M\le K\log_2(2Dl+1).
\]
The finite comparison again applies along an infinite
sequence on fixed paths with fixed \(D\) once the offset
stabilizes.
