# A uniform weighted sieve for short terminal high components

For \(M=2^t\) with \(t\ge23\), put
\[
\mathcal P_M=\{k\ge1:\ 1+6Mk,\ 1+12Mk\hbox{ are both prime}\}.
\]
Uniformly in \(M\),
\[
\sum_{k\in\mathcal P_M}\frac1k<11.475.
\]
Together with the [high-component inequalities](erdos1052-valuation-phase-cut.md#terminal-high-components-away-from-the-low-bridge),
this excludes every nonempty set of at most \(2t+1\)
high rows whose odd outputs stay entirely in the set,
for every \(t\ge4\). It removes the previous finite
cutoff on \(t\). See the [exact arithmetic replay](erdos1052-terminal-prime-pair-sieve.py)
for the numerical inequalities used below.

## Initial and intermediate sums

Write \(A(Y)=|\mathcal P_M\cap[1,Y]|\). For every prime
\(\ell\ge5\), the two linear forms exclude two distinct
residue classes in \(k\bmod\ell\). Up to \(e^{12}<163000\)
use \(\ell=5,7,11,13,17\), checking the 120 values of
\(t\bmod120\). The replay sums upward-rounded reciprocals
of surviving integers and gives a bound below 4.163.

For \(u\in[j,j+1]\), \(j=12,\ldots,34\), use the first
\(L_j\) primes at least 5, with \(L_j\) listed in the replay.
Their survivor density is \(\delta_j=\prod_\ell(1-2/\ell)\).
Inclusion-exclusion gives \(A(Y)\le\delta_j Y+3^{L_j}\)
because each squarefree modulus has \(2^{\omega(d)}\)
excluded joint residue classes. The primes used in these
ranges are below \(6M+1\), so a genuine prime form is
never removed for equalling the sieving prime.
Integrating \(A(e^u)/e^u\) from 12 to 35 bounds this part
by \(\sum_j(\delta_j+3^{L_j}(e^{-j}-e^{-j-1}))<3.428\).
For partial summation over \(k>e^{12}\), the omitted
boundary term is nonpositive.

## Selberg upper bound for the tail

For \(Y=e^u\), \(u\ge35\), set \(Z=Y^{2/5}\).
All sieve moduli below are squarefree, coprime to 6,
and at most \(Z\), except for the least common multiples
in the error bound. Put \(g(\ell)=2/\ell\),
\(h(\ell)=g(\ell)/(1-g(\ell))\), and extend
multiplicatively on squarefree moduli. Define
\[
G(Z)=\sum_d h(d),\qquad D(Z)=\sum_d 2^{\omega(d)}.
\]
The following weight calculation gives
\[
A(Y)\le Y/G(Z)+D(Z)^2+Z/(6M).
\]
To see this, square the sum of weights \(\lambda_d\)
over divisors of the product of the forms at \(k\).
The square majorises the surviving indicator if
\(\lambda_1=1\). Its main term divided by \(Y\) is
\(\sum_{d,e}\lambda_d\lambda_e g([d,e])
=\sum_r y_r^2/h(r)\), where
\(y_r=\sum_{d:r\mid d}\lambda_d g(d)\).
Choose \(y_r=\mu(r)h(r)/G(Z)\) and invert over multiples.
This gives \(\lambda_1=1\), main term \(1/G(Z)\), and
\[
|\lambda_d|=\frac{h(d)}{g(d)}
   \frac{\sum_{k\le Z/d,\ (k,d)=1}h(k)}{G(Z)}\le1
\]
with the same squarefree and coprimality restrictions.
The inequality follows by multiplying each summand in
the numerator by the weights of all divisors of \(d\),
since \(\sum_{v\mid d}h(v)=h(d)/g(d)\).
The counting error is bounded by \(D(Z)^2\) since
\(2^{\omega([d,e])}\le 2^{\omega(d)}2^{\omega(e)}\).
The last term adds back genuine prime forms that
equal a sieving prime, which requires \(k<Z/(6M)\).

For explicit estimates write \(H_6(x)=\sum_{n\le x,\,(n,6)=1}1/n\).
The elementary bounds
\[
\tfrac13\log x+0.45\le H_6(x)\le\tfrac13\log x+1\qquad(x\ge1)
\]
follow by grouping \(6j+1,6j+5\).
For the lower bound use \(1/(6j+1)+1/(6j+5)\ge1/(3(j+1))\).
For \(k\ge2\) complete pairs, the first two pairs supply
\(13/15+1/7+1/11-1/6\) extra. Combine this with
\(H_k-\log(k+1)\ge H_2-\log3\) and \(x<6(k+1)\).
For \(k<2\) check the intervals cut by
5 and 7. For the upper bound use \(1/(3j)\) for
each pair with \(j\ge1\), using \(x\ge6j+1\) for the
last partially or fully counted pair; the first pair sums to \(6/5\).

Let \(F(Z)=\sum_{vw\le Z,\,(vw,6)=1}(vw)^{-1}\).
Removing pairs with a square divisor in \(vw\) loses at
most \(3F(Z)\sum_{\ell\ge5}\ell^{-2}<0.291F(Z)\),
summing over prime \(\ell\). Use
\(\sum_{\ell\ge5}\ell^{-2}\le\pi^2/9-1\) and \(\pi<3.142\).
The remaining contribution at \(d=vw\) is
\(2^{\omega(d)}/d\le h(d)\), so \(G(Z)\ge0.709F(Z)\).
Partial summation with the lower bound on \(H_6\) gives
\[
F(Z)\ge\tfrac1{18}(\log Z)^2+0.3\log Z+0.2025
       \ge(\log Z+2.5)^2/18\quad(\log Z\ge14).
\]
For \(D(Z)\) count all divisor pairs coprime to 6 instead
of squarefree ones. By the hyperbola division one
coordinate is at most \(\sqrt Z\); the number of choices
for the other up to \(x\) is at most \(x/3+1\).
The upper bound on \(H_6\) gives
\(D(Z)\le Z(\log Z/9+1)\) for \(Z\ge e^{14}\).

Integrating the sieve bound divided by \(Y\) over
\(u\ge35\) gives three terms, bounded respectively by
\[
\frac{18}{0.709(2/5)(14+2.5)}<3.847,\qquad
\int_{35}^\infty e^{-u/5}(2u/45+1)^2\,du<0.036,
\qquad
\int_{35}^\infty e^{-3u/5}/(6M)\,du<0.001.
\]
The boundary term at infinity is zero by this sieve
bound. Adding the first two ranges gives the claimed
strict upper bound of 11.475.

## Application to terminal components

For a set \(K\) of size \(z\le2t+1\) whose odd outputs
all stay within \(K\), its small simple
rows are exactly of the prime-pair form used in the
[earlier harmonic bound](erdos1052-valuation-phase-cut.md#the-short-no-bridge-component-is-absent-through-dyadic-depth-44999).
Each contributes at most \(1/(12Mk)\).
All other full powers are at least \((2M+1)^2\).
Consequently
\[
M\log A(K)<11.475/12+z/(4M).
\]
The exact cut forces \(M\log A(K)>1-1/(2M)\).
These contradict one another for \(t\ge23\),
as \(z\le2t+1\). The elementary finite harmonic bound
already covers \(4\le t\le22\).

## The equality case requires an unseeded prime input

For a closed high set with \(z=2t+2\), the same
abundance bounds give \(M\log A(K)<1-1/(4M)\).
For \(t\ge23\), use \(11.475/12+z/(4M)\).
For \(4\le t\le22\), use \(H_z/12+z/(4M)\).
Hence \(2^z-J<4M-1\). Because the gap is positive
and is \(-1\) modulo \(2M\), the gap is exactly
\(2M-1\), giving
\[
J=4M^2-2M+1=\Phi_6(2^{t+1}).
\]
Since \(J<(2M+1)^2\) and all receiving bases are
high, this value is one prime.

Write \(n=t+1\). If a prime \(\ell\ge5\) divides \(n\)
then \(\Phi_6(2^{n/\ell})\) is a proper factor of \(J\).
If \(n\) is odd, \(3\mid J\). If \(n=2m\) for odd
\(m>1\), set \(y=2^{(m-1)/2}\) and use
\[
16y^8-4y^4+1=
(4y^4-4y^3+2y^2-2y+1)
(4y^4+4y^3+2y^2+2y+1).
\]
Both factors exceed one. Thus \(n=2^i3^j\) with
\(i\ge2\) is necessary. For such \(n\),
\(\Phi_6(2^n)=\Phi_{6n}(2)\).
If this is prime, it exceeds \(6n\), so its
order for 2 is \(6n\) by the cyclotomic
order criterion. The dyadic valuation of that
order is \(i+1<t+1\). Hence \(J\) is not a seed
prime when \(M\mid a\), and its unique incoming
valuation unit must come from an odd row outside
the closed set.

The finite replay also checks \(H_z/12+z/(4M)<
1/2-1/(4M)\) for \(z=2t+2\) and \(4\le t\le112\).
The exact cut would require a larger abundance,
since its gap is at least \(2M-1\). Therefore
the equality size is excluded throughout that
finite range.
