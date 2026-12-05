# A two-adic congruence for mediated repeated transfer

Take a downstream-closed collection of repeated origins
and their simple descendants. Suppose all its repeated
exponents are even. For any odd rational unit \(u\),
let \(\langle u\rangle\) be the one of \(u,-u\) that is
\(1\bmod4\). Write \(L_p=\log_2^{\mathrm{adic}}\langle p\rangle\)
and \(\lambda_p=v_2(L_p)\); thus
\(\lambda_p=v_2(\langle p\rangle-1)\) for every odd prime.
Set \(\lambda=\min\lambda_p\) over repeated bases and
\(s=\min v_2(e_p)\) over their exponents.

For repeated source \(p\) and repeated target \(r\), define
\(T_{pr}\) by summing its direct valuation and, for every
simple row \(x\) in the group at \(p\), adding
\(2^{d(x)}v_r(x+1)\), where \(d(x)\) is the number of simple
rows on the path from \(p\) to \(x\), including \(x\).
These paths are unique because simple primes have one
supplier. Define
\[
  B=T-\tfrac12\operatorname{diag}(e_p).
\]
For a simple row \(x\) write \(k(x)=v_2(x+1)\) and define
\[
 \rho(x)=\begin{cases}
           2v_2(x-1)-2,&k(x)=1,\\
           2,&k(x)=2,\\
           3,&k(x)\ge3.
         \end{cases}
\]
Put
\[
  m=\min\left(2(\lambda+s)-3,\
      \min_{x\ {\rm simple}}(d(x)-1+\rho(x))\right).
\]
An empty minimum is ignored. Whenever \(m>\lambda\),
\[
                          2^{m-\lambda}\mid\det B.        \tag{1}
\]
If also \(s\ge2\), the direct repeated valuation matrix
modulo 2 annihilates the indicator vector of repeated primes
with \(\lambda_p=\lambda\). Thus a nonsingular direct parity
matrix requires an explicit shallow simple row with
\(d(x)-1+\rho(x)\le\lambda\). The formula tracks the row
at which the congruence can lose precision.

## The physical-row equation and elimination

For a physical row \(x=p^{e_p}\) (with \(e_p=1\) if simple),
put \(k=v_2(x+1)\) and let \(v_r\) be its odd output
valuations. Multiplicativity of principal units gives
\[
 2\sum_r v_r L_r-e_p L_p
   = \eta_x
   :=\log_2^{\mathrm{adic}}\!\left\langle
                  \frac{(x+1)^2}{2^{2k}x}\right\rangle .
\]
When \(k=1\), the argument is
\(1+(x-1)^2/(4x)\), and \(v_2(\eta_x)=2v_2(x-1)-2\).
For a repeated row, \(e_p\) is even and lifting gives
\(v_2(x-1)=\lambda_p+v_2(e_p)\), including when
\(p\equiv3\bmod4\). When \(k\ge2\), write \(x+1=2^k u\)
with \(u\) odd. The principal unit is \(-u^2/x\), and its
difference from 1 has numerator \(-u^2-2^k u+1\).
Its valuation is exactly two when \(k=2\), and at
least three when \(k\ge3\). On \(1+4\mathbb Z_2\), the
valuation of the two-adic logarithm equals that of the
principal unit minus one.

Recursively substitute the simple-row equations. Each
simple step contributes a factor two to later transfers
and to later residual terms. After dividing each repeated
row equation by two, the result is
\[
  (B L)_p=\eta_{p^{e_p}}/2+
      \sum_{x\ {\rm simple\ in\ group}\ p}2^{d(x)-1}\eta_x.
\]
Every entry on the right is divisible by \(2^m\).
The vector \(L/2^\lambda\) has at least one unit coordinate,
so multiplying by the integer adjugate of \(B\) proves
(1). If \(s\ge2\), every mediated path contribution and
every diagonal \(e_p/2\) is even. This gives the stated
parity test.

The proof can instead be carried out in the finite cyclic
group of units \(1\bmod4\) modulo \(2^N\), using powers
of five. Their discrete-log valuations differ from the
logarithm valuations by two. Taking \(N\) above the
required precision gives the same congruence.

## A terminal cycle using only repeated rows is impossible

Suppose a terminal strongly connected component contains
only repeated physical rows, every exponent is even, and
each donor has exactly one odd destination. Its graph is
a directed cycle and each edge has equation
\(p^e+1=2q^h\). Every base in that cycle is \(1\bmod4\)
by the order of its predecessor's base.

The classification of \(x^2+1=2y^h\) cited in
[Yamada, Lemma 2.4](https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_47_from211to218.pdf#page=5)
excludes \(h>2\), since the exceptional \(x=239\)
would make the source base 239. If \(h=2\), then
\(4\mid e\) is excluded by the Fermat quartic in the
same proof. If \(e=2m\) with \(m>1\) odd, both the
order-four layer \(p^2+1\) and a primitive prime of
order \(4m\) contribute distinct odd divisors.
This also contradicts a single odd destination.
Consequently \(h=2\) can occur only with \(e=2\).

Two consecutive \(h=2\) edges would imply
\(p^2-1=4(r^2-1)\) for their first and last bases,
or \((2r-p)(2r+p)=3\), which is impossible for odd
primes at least three. Pair each decreasing \(h=2\)
edge with the preceding \(h=1\) edge. Those pairs are
disjoint. An \(h=1\) edge sends \(p\) to a base at
least \((p^2+1)/2\), and a following \(h=2\) edge divides
the base by less than \(\sqrt2\). Each pair therefore
increases the starting base strictly. Unpaired \(h=1\)
edges also increase it. This excludes the cycle.
