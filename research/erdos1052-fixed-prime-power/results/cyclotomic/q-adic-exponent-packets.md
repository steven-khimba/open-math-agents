# A growing prime divisor on the exponent side requires growing residual charge

Fix an odd prime core \(q\), and write its exponent as \(e=A m\)
with \(A=2^s\) and \(m\) odd. Factor the core seed \(q^e+1\)
into \(\Phi_{2Ad}(q)=\Phi_{2d}(q^A)\) for \(d\mid m\).
Each ordinary prime in a witness has one supplier, so the roots
of these factors have disjoint ordinary forests. For a packet
with seed \(P\), write \(r=\deg\Phi_{2Ad}\), let \(J\) be the total
\(q\)-charge of the packet, and put \(u=r-J\).
For \(d>1\), \(P\) is odd, and the packet identity is
\[
 P\rho=2^Bq^J,\qquad
 2^B=q^u\, U\rho,\qquad U=P/q^r ,
\]
where \(B\) sums the positive shift valuations of its ordinary primes
and \(\rho\) is their abundance. The first packet \(d=1\) also
contributes the 2-valuation of its seed to \(B\).
The global residual charge \(w=e-J_{\rm core}\) is \(\sum_{d\mid m}u_d\).

All \(u_d\) are nonnegative. Put \(Y=q^A\ge3\). The odd-divisor
product for \(\Phi_{2d}(Y)\) gives \(U\le\prod_{h\ge1}(1+Y^{-h})\le2\).
Also \(\rho<2\), so \(2^B/q^u<4\). The packet has \(B\ge1\),
and a negative \(u\) would give \(2^B/q^u\ge 2q>4\).
In particular \(2^B<4q^u\).

Let \(b\) be any fixed odd positive integer and let \(\ell\) be
an odd prime prime to \(b\), with \(b\ell\mid m\). Put
\(F=\Phi_{2Ab}(q)>1\), and let \(u\) be the residual charge
of the \(b\ell\) packet. Then
\[
 A(\ell-1)\le u+4q^u\bigl(\lceil\log_q(F+1)\rceil+2u+4\bigr).
\]
In particular \(u\to\infty\) whenever \(\ell\to\infty\) for fixed
\(b,q\), uniformly in \(s\). Indeed
\(\lceil\log_q(F+1)\rceil \le A\varphi(b)+2\) by the same upper
bound on \(U\). Thus the displayed inequality gives a lower
bound of order \(\log_q\ell-O_{b,q}(\log\log\ell)\).

To prove the inequality, use the cyclotomic identity
\[
  FP = \Phi_{2b}\bigl(q^{A\ell}\bigr) \equiv 1 \pmod{q^{A\ell}},
\]
since \(\ell\nmid 2b\) and the polynomial has constant term one.
For any positive integer threshold \(\lambda\), replace each
ordinary vertex with shift exponent \(j_v\ge\lambda\) for \(q\)
by the integer \(-1\), discarding its descendants in the evaluation.
Re-evaluate the remaining values recursively by
\(p_v=2^{b_v}q^{j_v}\prod p_c-1\).
The resulting signed root product \(T_\lambda\) equals \(P\)
modulo \(q^\lambda\). If the packet has \(N\) vertices and
\(S_{<\lambda}\) sums the charges below the threshold, then
\[
 |T_\lambda|\le2^{B+N}q^{S_{<\lambda}} .
\]
This follows by bounding each nontruncated value by
\(2^{b_v+1}q^{j_v}\prod_c |p_c|\), since all evaluated integers are
odd and nonzero. Moreover \(FT_\lambda-1\) is a nonzero integer,
as \(F>1\), and is divisible by \(q^{\min(\lambda,A\ell)}\).
With \(C=\lceil\log_q(F+1)\rceil+2u+4\), the size bound and
\(N\le B\) give
\[
 \min(\lambda,A\ell) \le C+S_{<\lambda}.
\]

Order the positive charges from least to greatest. For every charge
strictly below \(A\ell\), the inequality bounds it by \(C\) plus the
sum of all earlier charges. If a charge at least \(A\ell\) appears,
applying the same inequality at that charge gives
\(A\ell\le C2^N\). Otherwise the total charge is at most
\(C(2^N-1)\), and \(J=A\varphi(b)(\ell-1)-u\). In both cases use
\(2^N\le2^B<4q^u\) to obtain the displayed result.

For an unbounded prime \(\ell\) attached to a fixed ordinary divisor
\(b_0\mid m\), apply the argument separately for every \(b\mid b_0\)
with \(\ell\nmid b_0\). Their distinct packets all contribute a
growing residual charge to \(w\). This complements the
[whole-core finite-for-charge bound](charge-conservation.md).
The argument constrains possible growth of the exponent side.
A bound on the binary exponent for any fixed \(q^e\) still requires
another step.
