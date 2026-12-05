# The direct binary factor near the dyadic ceiling

Let \(n\) be unitary perfect, \(a=v_2(n)\), \(D>1\) its binary
transfer, \(C\) the binary simple cost, and
\[
 b=1+\lfloor\log_2D\rfloor,\qquad
 G=2^b-D,\qquad a+1=C+b.
\]
Write \(D=D_0 I\), where \(D_0\) is the transfer straight from
the binary row and \(I\) goes through its simple forest.
If \(C\ge1\) and \(G>1\), then for every integer \(M\ge1\),
\[
 \log_2 D_0\le 1+a/M+M\log_2 G.
 \tag{1}
\]
In particular \(\log D_0\ll \sqrt{a\log G}+\log G\).
If \(D\) dominates the binary budget and \(\log G=o(a)\)
along a sequence with \(G>1\), then almost all transfer on
a logarithmic scale is indirect:
\[
 \log D_0=o(a),\qquad \log I=\log D-o(a).
\]
There is no bound on repeated width, receiving support or
multiplicities in this statement.

## Compressing the two congruences

The direct factor divides both \(D\) and the seed \(2^a+1\).
Since \(a=b+C-1\), exact subtraction gives
\[
        D_0\mid 2^a+1,\qquad D_0\mid 2^{C-1}G+1.
\]
Also \(\gcd(D_0,G)=1\) because \(D+G\) is a power of two.
Apply the [modular offset bound](erdos1052-split-layer-dyadic-offset.md#a-modular-approximation-inequality)
with modulus \(D_0\), half-period \(a\), exponent \(C-1\)
and rational offset \(-1/G\). Its non-dyadic hypothesis holds
because \(G\) is odd and greater than one. This proves (1)
when \(D_0>1\), and the trivial case is immediate.
Taking \(M=\lceil\sqrt{a/\log_2G}\rceil\) when
\(\log_2G\le a\), and using \(D_0\le2^a+1\) otherwise,
gives the claimed square-root estimate. Under dominance
\(\log D\gg a\), so the stated transfer consequence follows.
If \(C=0\) then \(D=2^a+1\) and \(G=2^a-1\), a case
outside a growing small-gap sequence.

For a sharper layer test, let \(U\) be any divisor of \(D_0\)
supported on primes of exact order \(h\) for 2, and suppose
\(U\mid 2^h-1\). This full-power hypothesis holds for the
primitive portion of a single raw cyclotomic factor at index
\(h\). Put \(j=h/\gcd(h,C-1)\). Modulo \(U\), the rational
\(-1/G\) is \(2^{C-1}\), and it has exact order \(j\) modulo
every prime of \(U\). Thus
\[
       U\mid G^{\varphi(j)}\Phi_j(-1/G).
\]
Indeed for each prime power of \(U\), reduce the homogeneous
factorisation of \((-1)^j-G^j\) modulo that power. At its odd
prime only the index \(j\) factor can vanish, by the exact
order. It follows that
\(\log U\le\varphi(j)\log(G+1)\) when \(G>1\), by the
complex-root product for the homogeneous factor.

## The exact gap \(G=1\)

For \(G=1\) and \(C\ge2\), let \(g=\gcd(a,C-1)\).
Then the exact common divisor of the two moduli is
\[
 \gcd(2^a+1,2^{C-1}+1)=
 \begin{cases}
  2^g+1,& a/g\text{ and }(C-1)/g\text{ both odd},\\
  1,&\text{otherwise}.
 \end{cases}
\]
One proof uses Bezout exponents on the powers of 2 modulo the
odd common divisor. When both quotients are odd, a Bezout
combination has odd sum and shows \(2^g\equiv-1\); in the
other case, raising the two congruences to the opposite
quotients gives incompatible signs. For \(C=1\), \(D_0=1\).
Under dominance, \(C-1<a/2\), so a nontrivial resonance
requires \(g\le a/3\), and has \(g\le a/\ell\) where
\(\ell\) is the least odd prime factor of \(a\).
If \(a\) is a power of two, there is no resonance.

In particular \(G=1\) and dominance still force
\[
       \log_2 I\ge b-a/3-O(1),
\]
and hence a positive linear fraction of the transfer comes
through simple rows. On growing sequences where the least
odd prime factor of \(a\) tends to infinity, or \(a\) is a
power of two, the direct part is again negligible.

These bounds force actual indirect binary input in the
small-gap regime. They leave open how to cap its supply
through arbitrarily large simple forests.
