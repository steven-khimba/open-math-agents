# How much of the cyclotomic factors must be split

Let the total ternary width be \(N=Kg\), and set \(S=3^g\).
Write
\[
 C_1=(S-1)/2,\qquad C_j=\Phi_j(S)\quad(j\mid K,\ j>1),
 \qquad R_N=\prod_{j\mid K} C_j .
\]
Given a hypothetical square pair \(B^2,Y^2=B^2+R_N\),
write \(d=Y-B\) and \(e=Y+B\). Any allocation into the
two factors can be described by positive integers
\(a_j b_j=C_j\) with \(d=\prod a_j\), \(e=\prod b_j\).
Such a decomposition exists even when different
cyclotomic values share primes: distribute the exponent
of each prime among the individual factors.

For each \(j\), orient the whole \(C_j\) towards the
factor receiving the larger part of \(C_j\), breaking ties
arbitrarily. Let \(J_d,J_e\) be the two sets of indices and put
\[
 A=\prod_{j\in J_e}a_j,\qquad
 C=\prod_{j\in J_d}b_j,\qquad
 U=AC=\prod_{j\mid K}\min(a_j,b_j).
\]
Write \(A'=A/\gcd(A,C)\), \(C'=C/\gcd(A,C)\) and \(V=A'C'\).
The conclusions below hold for every decomposition,
even when the orientation is chosen for a different
reason. Orienting towards the larger part gives the
displayed interpretation of \(U\) as the product of
the smaller parts. In every orientation \(V\le AC\),
and the ratio depends only on \(C'/A'\).

## Size estimates

Let \(H=2^{\omega(K)}\) and assume \(S\ge8H\).
For any choice of coefficients \(\sigma_j\in\{-1,0,1\}\),
the cyclotomic product formula gives
\[
 \left|\log\prod_{j\mid K}
       \left(\frac{\Phi_j(S)}{S^{\varphi(j)}}\right)^{\sigma_j}\right|
 \le H\sum_{i\ge1}-\log(1-S^{-i})
 \le \frac{HS}{(S-1)^2}
 =:\eta .
\]
For an exponent of \(1-S^{-i}\) in the product there
are at most \(2^{\omega(K/i)}\le H\) squarefree quotients
\(j/i\) contributing. The final estimate follows from
\(-\log(1-x)\le x/(1-x)\). In particular \(\eta\le
9H/(4S)\le9/32\), so signed normalised products are between
\(1/2\) and 2. An individual normalised product \(E\) has
\(\lvert E-1\rvert\le2\eta\) by the mean value theorem.
This includes \(\Phi_1(S)=S-1\); the factor of two is kept
out of the estimates.

Let \(\epsilon=1\) if \(1\in J_e\) and \(\epsilon=0\)
otherwise. Define
\[
 u=2^{-\epsilon}C/A,\qquad v=2^{\epsilon-1}A/C,\qquad
 k_e=\sum_{j\in J_e}\varphi(j),\qquad k_d=K-k_e .
\]
Then \(e=u S^{k_e} E_e\) and \(d=v S^{k_d} E_d\) for
the respective normalised products. In particular
\(uv=1/2\). Let \(\Delta=k_e-k_d\).

## Unequal degrees

The ratio with the entire values oriented to one side is
\[
 \rho=2^{1-2\epsilon}S^\Delta E_e/E_d .
\]
The actual ratio is \(\rho(C'/A')^2\).
The ternary bounds give \(4<e/d<6\).
If \(\Delta>0\), then \(\rho\ge S^\Delta/4\), so
\((A'/C')^2>S^\Delta/24\). If \(\Delta<0\), then
\(\rho\le4/S^{|\Delta|}\), so
\((C'/A')^2>S^{|\Delta|}\). Thus either unequal-degree case gives
\[
 V^2>S^{|\Delta|}/24 .
\]
When \(K\) is odd the degrees cannot agree, so every
counterexample in this regime must have \(V>3^{g/2}/\sqrt{24}\).
Some individual cyclotomic value then has both parts larger
than \((3^{g/2}/\sqrt{24})^{1/\tau(K)}\), by using the
orientation towards the larger parts.

## Equal degrees

Here \(k_e=k_d=K/2\), and since \(4<e/d<6\) the estimate
on \(E_e/E_d\) gives \(2<u/v<12\). Thus \(u+v<3\).
Put \(\lambda=(u-v)/2\). We have
\[
 \left|\frac{B}{S^{K/2}}-\lambda\right|
 \le (u+v)\eta<3\eta .
\]
Since \(B/S^{K/2}\le1/\sqrt2\) and \(0<\lambda<3/2\),
\[
 \left|\frac{B^2}{S^K}-\lambda^2\right|
 < 8\eta\le 24H/S .
\]

All factors of \(R_N\) are coprime to three, so \(u,v\)
are 3-adic units. Their product is 2 modulo three,
which makes their residues different. Thus \(\lambda^2\)
is a rational 3-adic unit square, with residue one
modulo three. The two possible formulas for \(\lambda\) are
\[
 \frac{2(C')^2-(A')^2}{4A'C'},\qquad
 \frac{(C')^2-2(A')^2}{4A'C'}.
\]
Since \(A',C'\) are coprime, every odd prime of \(V\)
is a unit at the numerator in both formulas. At most
one factor of two can cancel, by checking the parities
of \(A',C'\). Thus \(D\) is either \(16V^2\) or \(4V^2\).
In particular \(3\nmid D\) and \(\operatorname{rad}(D)=
\operatorname{rad}(2V)\).

Let \(E\) be the closed set of real ternary fractions
with digits zero and one. If \(\lambda^2>1/2\), its
distance to \(E\) is at least \(1/(2D)\). Otherwise its
ternary expansion is purely periodic with period at
most \(D\). If the period had only zero and one its
value would be \(W/(3^h-1)\), where the last ternary
digit of \(W\) is zero or one. The residue would be
zero or two modulo three, a contradiction. There is
a digit two within the first \(D\) places. Its open
ternary interval misses \(E\), and both rational endpoints
are at distance at least \(1/(D3^D)\) from \(\lambda^2\)
because the reduced denominator is coprime to three.
The same distance bound holds if \(\lambda^2>1/2\).

The normalised original square \(B^2/S^K\) belongs to
\(E\). Therefore a counterexample requires
\[
 3^g < 24H D\,3^D
      \le 384H V^2\,3^{16V^2}.
\]
In particular, for fixed \(K\), equal-degree assignments
with bounded \(V\), or with \(V=o(\sqrt g)\), are eventually
excluded. More generally the displayed inequality is an
explicit test for any \(K,g,V\) with \(S\ge8H\).

There is also a bound from the trailing zero pairs.
Write \(a=v_3(B)\). Viewing \(e,d\) as polynomials in
\(S\) with the coefficients \(u,v\) held fixed, their
constant terms are \((-1)^\epsilon u\) and
\((-1)^{1-\epsilon}v\). This uses \(\Phi_1(0)=-1\)
and \(\Phi_j(0)=1\) for \(j>1\).
Multiplying \(2B=e-d\) by \(2V\) gives
\[
 4VB\equiv (-1)^\epsilon\, 2V(u+v)\pmod{3^g}.
\]
The integer on the right without its sign is
\(2(C')^2+(A')^2\) or \((C')^2+2(A')^2\).
It is divisible by \(3^{\min(a,g)}\), and since
\(u+v<3\) at equal degrees this gives
\[
 V>3^{\min(a,g)}/6 .
\]
The valuation of this integer equals \(a\) if \(a<g\).

For a given orientation let \(m\) be the first Euler
index with nonzero exponent in either normalised
product. More explicitly, at index \(i\) these
exponents are \(\sum_{j\in J_e,\ i\mid j}\mu(j/i)\)
and \(\sum_{j\in J_d,\ i\mid j}\mu(j/i)\).
They all vanish below \(m\), and \(m\le K\) because the
combined product equals \(1-S^{-K}\).
Starting the logarithmic estimate at \(i=m\) gives
\(\eta\le(9/4)H S^{-m}\), so the equal-degree error is
less than \(24H/3^{mg}\).
Cyclotomic reciprocity shows that the unnormalised
polynomials have zero coefficients in degrees
one through \(m-1\) as well. Therefore the 3-adic bound
strengthens to \(V>3^{\min(a,mg)}/6\).
For instance the grouping into \(S^{K/2}-1\) and
\(S^{K/2}+1\) has \(m=K/2\).

## Application to allocations across varying widths

Fix \(K\) and let \(N=Kq\) with \(q\) a varying prime
exceeding \(K\). Discard the finitely many \(q\) dividing
any \(3^j-1\) for \(j\mid K\). The cyclotomic identity
\(\Phi_j(3^q)=\Phi_j(3)\Phi_{jq}(3)\) identifies
\(\Phi_{jq}(3)\) with the primitive part of \(R_{jq}\)
in this range. For \(j=1\), use \(C_1=\Phi_q(3)\),
since \(\Phi_1(3)=2\).

Suppose the primitive part at every width \(jq\) with
\(j\mid K\) is allocated entirely to one of \(d,e\).
The remainder in the factorisation of \(R_{Kq}\) is
the fixed \(R_K\), and its prime powers can be allocated
among the \(\Phi_j(3)\) so as to realise the pair
\((d,e)\). In each \(C_j\) the part on the other side
of the allocation is at most the fixed \(\Phi_j(3)\)
(or one at \(j=1\)). Thus there is a decomposition
with \(U\le R_K\). The unequal- and equal-degree
bounds both exclude all sufficiently large \(q\),
effectively, even when every primitive part is composite.

## Large splits supported on a fixed set of primes

Fix \(K\) and a finite set \(\mathcal P\) of primes
excluding three. Suppose some decomposition and orientation
give \(V\) supported on \(\mathcal P\).
A sufficient condition is that one can orient each
\(C_j\) so that its prime powers at primes outside
\(\mathcal P\) all go to that side. For example this
includes allocations with each block's whole part
coprime to \(2K\) going to one side and arbitrary splitting
at primes dividing \(2K\). No bound on the valuations of
the primes in \(\mathcal P\) is needed.

For an odd prime \(p\in\mathcal P\), let
\(o=\operatorname{ord}_p(3)\). If \(o\mid N\), lifting
the exponent gives
\[
 v_p(R_N)=v_p(3^o-1)+v_p(K)+v_p(g),
\]
and otherwise the valuation is zero. At two the valuation
is at most \(1+v_2(K)+v_2(g)\). Since \(V\mid R_N\),
we have \(V\le C_{K,\mathcal P}g\).
Unequal degrees are then impossible for sufficiently large
\(g\). The following uniform digit argument excludes equal
degrees as well.

### A short digit bound for denominators supported on small primes

Write \(\Sigma(D)=\sum_{p\mid D}p\). Suppose \(D\to\infty\)
along any sequence with \(3\nmid D\) and
\(\Sigma(D)=o(\log D)\). For any fixed \(\delta>0\), a digit
two occurs within the first \(D^\delta+1\) ternary digits
of \(a/D\) for all large \(D\), uniformly in reduced
numerators \(0<a<D\). Fixed prime support is one case
of this statement.

Choose an integer \(r\ge3\) with \(2/r<\delta\).
Take \(h_0=2\prod_{p\mid D,\ p\ne2}(p-1)\) and
\(c_p=v_p(3^{h_0}-1)\). These valuations are positive
for all \(p\mid D\) and at least two at two.
For odd \(p\mid D\), if \(o=\operatorname{ord}_p(3)\)
then \(c_p=v_p(3^o-1)+v_p(h_0)\), with
\(v_p(3^o-1)\log p\le(p-1)\log3\).
For \(p=2\) we have \(c_2=2+v_2(h_0)\).
Thus
\[
 \log h_0+\sum_{p\mid D}(c_p+1)\log p=O(\Sigma(D)).
\]
Write \(D=\prod p^{e_p}\) and let
\[
 h=h_0\prod_{p\mid D}
 p^{\max(0,\lceil e_p/r\rceil-c_p)},\qquad w=3^h-1 .
\]
Lifting the exponent gives \(v_p(w)=\max(c_p,\lceil
e_p/r\rceil)\). Thus \(D\mid w^r\) and
\(\log h\le(\log D)/r+O(\Sigma(D))\).
For \(j\ge0\), the rotations at exponents \(hj\)
are the fractional parts of the polynomial
\[
 f(j)=\frac aD\sum_{i=0}^{r-1}\binom ji w^i ,
\]
by expanding \((1+w)^j\) modulo \(D\). Its leading
coefficient is \(aw^{r-1}/(D(r-1)!)\).
For any fixed nonzero integer \(\ell\), the reduced
denominator \(Q\) of the leading coefficient of \(\ell f\)
has logarithm \((\log D)/r+O_r(\Sigma(D)+1+\log|\ell|)\).
For \(p\mid D\) the exponent in \(Q\) is
\[
 \max(0,e_p+v_p((r-1)!)-(r-1)v_p(w)-v_p(\ell)).
\]
It differs from \(e_p/r\) by at most
\((r-1)(c_p+1)+v_p((r-1)!)+v_p(\ell)\).
Primes outside \(D\) contribute at most the fixed factorial.
These bounds are uniform in \(a\).

Take \(L=\lfloor D^\delta/h\rfloor\). Then \(Q\to\infty\)
and \(L/Q\ge D^{\delta-2/r-o(1)}\to\infty\) uniformly.
The averages of \(\exp(2\pi i\ell f(j))\)
for \(0\le j<L\) tend to zero uniformly, by fixed-shift
van der Corput differencing. For completeness, after
\(r-2\) nonzero fixed differences the polynomial is linear,
with slope its original leading coefficient times the
fixed integer \((r-1)!\) and the product of the shifts.
The slope is nonintegral for large \(D\), and its
denominator is bounded above by \(Q\) and below by \(Q\)
divided by a fixed integer. The geometric sum divided by
\(L\) is therefore \(O(Q/L)\). Induct back by the
van der Corput inequality with any fixed bound \(J\)
on the shifts, so a normalised squared sum has limiting
upper bound \(1/J\) when all the fixed-shift correlations
tend to zero. Letting \(J\) increase finishes the induction.

It follows from the Fourier criterion for equidistribution
that the fractional parts of \(f(j)\) hit \((2/3,1)\)
for large \(D\), uniformly in \(a\). For instance,
a nonnegative continuous function supported in that
interval has positive integral, and can be uniformly
approximated by a trigonometric polynomial. The hit gives
a digit two of \(a/D\) at position \(hj+1\le D^\delta+1\).

### Applying the digit bound to the equal-degree case

The denominator \(D\) of \(\lambda^2\) is supported on the
fixed set \(\mathcal P\cup\{2\}\) and bounded above by
\(16V^2=O_{K,\mathcal P}(g^2)\). Use \(\delta=1/4\) in
the digit bound. Along any sequence with \(D\to\infty\),
if \(0<\lambda^2<1/2\), the forbidden digit occurs at
position \(O_{K,\mathcal P}(\sqrt g)\), and the endpoint
argument bounds its distance to \(E\) below by
\[
 \frac{1}{D\,3^{O_{K,\mathcal P}(\sqrt g)}} .
\]
For bounded \(D\) the earlier period bound suffices, and
for \(\lambda^2>1/2\) use \(1/(2D)\).
Each lower bound eventually exceeds \(24H/3^g\).
Therefore these allocations are excluded for all
sufficiently large \(g\), for both parities of \(K\).

More generally, suppose \(g\to\infty\) with \(K=g^{o(1)}\)
and \(\Sigma(V)=o(\log g)\). The same valuation estimates
over the primes of \(V\), using
\(p^{v_p(3^{\operatorname{ord}_p(3)}-1)}<3^{p-1}\)
at odd \(p\), give
\(\log V\le\log(Kg)+O(\Sigma(V))\).
Thus \(V\le g^{1+o(1)}\), which excludes unequal degrees.
For equal degrees \(D\le g^{2+o(1)}\).
The basic cylinder test forces \(D\ge g/2\) for large
\(g\), since \(H\le K=g^{o(1)}\).
Then \(\Sigma(D)\le\Sigma(V)+2=o(\log D)\).
The short digit bound gives a forbidden position
at most \(g^{1/2+o(1)}\), when \(\lambda^2<1/2\).
Again the cylinder separation contradicts the
\(24H/3^g\) error, and a value above \(1/2\) is
excluded directly. Therefore along any unbounded
sequence of hypothetical counterexamples in this
regime, the sum of the distinct primes in the
reduced splitting \(V\) is bounded below by a positive
multiple of \(\log g\).

For unrestricted allocations the bounds give a minimum
on the net splitting and, when oriented towards larger
parts, on the total splitting across all cyclotomic values.
