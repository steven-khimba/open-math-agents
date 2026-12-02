# Excluding the repeated-third-row Mersenne return

Consider the remaining repeated-third-row branch of the three-row
Mersenne-supplier reduction:
\[
 r=2^z-1,\qquad p=2^d-1,\qquad
 \frac{r^f+1}{r+1}=p^v,
\]
where `d,z,f` are odd primes and `v` is odd.  The preceding elementary
two-adic argument proves
\[
 d\ge D_z:=(z-1)(2^{2z-1}+2),                    \tag{1}
\]
and the reverse Fermat-prime sieve gives `z=1 mod 32` with `z>1`, hence `z>=33`. The factor checks giving the stronger bound `z>=449` are not needed here. This note
combines (1) with an explicit two-logarithm bound to derive a
contradiction.

## The exact two-adic valuation

Set
\[
 \alpha_1=-r=1-2^z,\qquad \alpha_2=2^z+1,
 \qquad \Lambda=\alpha_1^f-\alpha_2.
\]
Since `f` is odd and `r^f+1=2^z p^v`,
\[
 \Lambda=-(r^f+2^z+1)=-2^z(p^v+1).
\]
The odd-exponent form of LTE and `p+1=2^d` give
\[
                         \nu_2(\Lambda)=z+d.       \tag{2}
\]

The two bases are odd 2-adic units.  They are multiplicatively
independent: if `alpha_1^a alpha_2^b=1` for integers `a,b`, taking
absolute values and using
`gcd(2^z-1,2^z+1)=1` forces `a=b=0`.  Thus the two-logarithm estimate
applies.

## The explicit Bugeaud--Laurent bound

Use Corollary 1 of Bugeaud and Laurent, [*Minoration effective de la
distance p-adique entre puissances de nombres
algébriques*](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf),
with
\[
 p=2,\quad D=f_p=1,\quad b_1=f,\quad b_2=1.
\]
The two rational bases generate `Q`, and they are principal units at
2 because
\[
 \nu_2(\alpha_1-1)=\nu_2(\alpha_2-1)=z\ge2.
\]
The corollary requires
`log A_i >= max{h(alpha_i), log(2)/D}`.  This holds on taking
\[
 \log A_1=z\log2,\qquad \log A_2=(z+1)\log2,
\]
because `h(alpha_1)=log(2^z-1)` and
`h(alpha_2)=log(2^z+1)`.  Put
\[
 b'=\frac f{(z+1)\log2}+\frac1{z\log2}.
\]
For `z >= 3` and `f >= 3`, one has
`b' < f`.  Corollary 1 gives
\[
 \nu_2(\Lambda)
 \le \frac{48}{(\log2)^4}
 \max\{\log b'+\log\log2+0.4,10\log2,10\}^2
 (z\log2)((z+1)\log2).                            \tag{3}
\]

It remains to bound the coefficient parameter.  The alternating
quotient is greater than `r^(f-2)`, whereas `p^v < 2^(dv)`.  The
Nagell--Ljunggren restriction in the preceding reduction gives
`v <= 2^(z-1)-1` (and the same upper bound is automatic for `v=1`).
Consequently
\[
 (z-1)(f-2)<dv,
 \qquad f<2+\frac{d(2^{z-1}-1)}{z-1}<d2^{z-1}.      \tag{4}
\]
For `z >= 32`, (1) ensures `log d+z > 10`, while (4) gives
\[
 \log b'+\log\log2+0.4<\log d+z.
\]
Since `log 2 > 2/3`, we have `48/(log 2)^2 < 108`; equations (2)--(3) therefore imply
\[
                         d+z<110z(z+1)(\log d+z)^2. \tag{5}
\]

## Contradiction

Since `d<d+z`, (5) first gives
\[
 \frac d{(\log d+z)^2}<110z(z+1).
\]
For fixed `z`, the function
\[
                         t\longmapsto
 \frac{t}{(\log t+z)^2}
\]
is increasing once `log t+z>2`.  Hence (1) and (5) require
\[
 \frac{D_z}{(\log D_z+z)^2}<110z(z+1).             \tag{6}
\]
On the other hand, for `z >= 32`,
\[
 D_z>(z-1)2^{2z-1},\qquad
 \log D_z<\log(z-1)+2z\log2<3z,
\]
so
\[
 \frac{D_z}{(\log D_z+z)^2}
 >\frac{(z-1)2^{2z-1}}{16z^2}>110z(z+1).           \tag{7}
\]
For the last inequality it is enough to check
`31*2^63 > 3520*32^4`; the ratio of the two sides increases with
`z` thereafter.  Equations (6) and (7) contradict one another.

Therefore the repeated-third-row alternative in the prime-cofactor
Mersenne-supplier branch is impossible.  This closes that branch of
the three-residual-row analysis.  It does not by itself resolve the
simple-third-row alternative, other three-row supplier types, or the
unrestricted Erdős 1052 problem.
