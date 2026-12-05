# Second-generation restrictions below a singleton cyclotomic child

Use the [cyclotomic divisor gap](erdos1052-local-cyclotomic-divisor-gap.md)
inside a downstream-closed collection of repeated groups. Let \(P\)
be its largest repeated base and \(X\) a lower bound for all its
physical rows. A prime above \(P\) supplied by one of these rows
must be simple and hence at least \(X\).

## A second cyclotomic gap when the donor is three

Assume the sole simple child of \(3^{2^s}\) is
\(r=(3^{2^s}+1)/2\), with \(s\ge1\). Its exact successor is
\[
  r+1=\frac{3(3^{2^s-1}+1)}{2}.
\]
Thus every odd prime divisor of \(3^{2^s-1}+1\) is supplied
by \(r\) itself, independently of any later branching or
repeated payments. For each divisor \(d>(P-1)/2\) of
the odd integer \(2^s-1\), Bang–Zsigmondy applied to
\(3^{2d}-1\) gives a prime of order \(2d\). There is no
exception because \(d>1\) and the larger base is 3.
The prime exceeds \(P\), so it is a simple child of \(r\)
of value at least \(X\). It divides \(\Phi_{2d}(3)\), whose
logarithm is at most \(\varphi(2d)\log3+1/2\) by the
[raw-layer formula](erdos1052-local-cyclotomic-divisor-gap.md#raw-appearances-and-the-gap).
Consequently
\[
 \varphi(2d)\log3+\tfrac12\ge\log X,\qquad
 d\mid2^s-1,\quad d>(P-1)/2.                              \tag{1}
\]
Different \(d\) produce different simple children, each
costing at least one dyadic unit. In particular every
\(t\mid s\) must avoid
\[
 (P-1)/2 < 2^t-1 < (\log X-1)/\log3 .
\]
This follows by taking \(d=2^t-1\) and using
\(\varphi(2d)\le d\). For even \(s\) it excludes a
singleton whenever \(2^{s/2}-1\) lies in that interval.
This is a restriction on the exponent of the dyadic
phase \(s\), distinct from the original restriction on
\(2^s\). It leaves, for instance, indices \(s\) with
no divisor in that window.

## Unit-cost unary descent below a low-phase child

Let \(x=q^h\) and \(r=(x^\ell+1)/(x+1)\), with \(\ell\)
an odd prime and \(r\) the singleton simple quotient.
Then
\[
 r-1=x(x-1)\sum_{j=0}^{(\ell-3)/2}x^{2j}.
\]
Odd lifting on the last sum, or on \((x^{\ell-1}-1)/(x+1)\),
gives
\[
 v_2(r-1)=v_2(x-1)+v_2(\ell-1)-1 .
\]
Along a pure unary segment with unit dyadic cost the row
at depth \(i\) is \(r_i=1+(r-1)/2^i\). At every such row
there is no immediate return to \(q\), since \(q\mid r-1\).
The same applies to every odd prime dividing \(r-1\).
This concerns individual physical successors along the unit-cost
segment and allows arbitrary behaviour after that segment.

## A limitation of finite congruence screens

Fix \(x=q^h\), a nonnegative depth \(k\), and any finite
set of odd test primes. Put \(M=2^{k+2}\prod t\), where
the product omits \(q\), and \(m=\operatorname{ord}_M(-x)\).
For every prime \(\ell\equiv1\bmod Mm\), the expansion
\[
 r=\sum_{j=0}^{\ell-1}(-x)^j
\]
gives \(r\equiv1\bmod M\). In fact after the initial term
the geometric sum consists of \((\ell-1)/m\) identical
blocks modulo \(M\), and the number of blocks is a multiple
of \(M\). The \(q\)-part satisfies \(r\equiv1\bmod q\)
separately. For every \(0\le i\le k\), the candidate row
\(r_i=1+(r-1)/2^i\) is therefore congruent to 1 modulo
every tested prime and is 1 modulo 4. In particular
\(r_i+1\) has dyadic cost one and none of these odd divisors.
Dirichlet's theorem supplies arbitrarily large prime
indices in the class. This certifies survival against a
fixed list of divisibility tests, without a primality
claim for \(r_i\) or a closed descendant configuration.

## Exact cross-parent residue tests

Let \(t\le P\) be an odd candidate repeated receiver of
\(z=(Q^\ell+1)/(Q+1)\). A direct payment from the simple row
\(z\) is possible exactly under one of the following tests.

- If \(Q\equiv0\) or \(1\bmod t\), there is no payment.
  The alternating quotient is \(1\bmod t\) in both cases.
- If \(Q\equiv-1\bmod t\), then the alternating quotient
  reduces to \(\ell\bmod t\), so the test is
  \(\ell\equiv-1\bmod t\).
- Otherwise write \(d=\operatorname{ord}_t(Q)\).
  The condition is \(Q^\ell=-Q-2\bmod t\).
  Since \(\ell>P\ge t\), \(\ell\) is coprime to \(d\).
  Therefore \(-Q-2\) must be nonzero and have exact
  order \(d\). Conversely, equality of orders puts it
  in \(\langle Q\rangle\), the unique subgroup of
  \(\mathbb F_t^\times\) of order \(d\), and imposes
  one explicit congruence \(\ell\equiv k_t\bmod d\)
  with \(\gcd(k_t,d)=1\).

Tests at different recipients must be jointly compatible
by the Chinese remainder theorem. In reciprocal payments
from two singleton children to the opposite parent bases,
one applies the tests in each direction. For example, for
\(Q=3,t=7\), \(3\) has order 6 whereas \(-5\equiv2\)
has order 3. In the other direction \(Q=7\equiv1\bmod3\).
Thus odd rough singleton exponents at bases 3 and 7 cannot
pay either parent from the other's first simple child.
For \(Q=79,t=67\), the order of 79 is 66 and the unique
discrete log of \(-81\bmod67\) is 3, not coprime to 66,
so a rough exponent cannot make this payment either.

These tests do not forbid cross-payments at arbitrary indices.
For example \(67^2-67+1=4423\) and \(79^2-79+1=6163\)
are primes whose successors respectively pay 79 and 67.
These local examples have index 3 rather than an index
above the cap. No incoming valuations or full solution
are asserted.

For the generic residue test, put
\[
  \sigma=v_t(Q^d-1),\qquad \sigma'=v_t((-Q-2)^d-1).
\]
Since \(t\nmid\ell\), lifting gives \(v_t(Q^{d\ell}-1)=\sigma\).
If \(\sigma\ne\sigma'\) and the residue test passes, the
difference of the \(d\)-th powers and the difference of the
bases have the same valuation, since \(t\nmid d\).
The denominator \(Q+1\) is a unit. Thus any allowed payment
sends exactly \(\min(\sigma,\sigma')\) copies. For \(Q=7,t=11\)
both orders are 10, but \(\sigma=1,\sigma'=2\), so any allowed
rough singleton exponent sends just one copy of 11.

## Exact exclusions from medium-sized successor factors

At the strong gap \(\log X>1+P^2\log P\), an odd certified
prime \(t\) with \(P<t<2P^{P^2}\) in any actual successor
contradicts the row lower bound. If a certified prime
\(u>P\) divides the root's successor, it must itself be
an actual simple child, so the same test applies to \(u+1\).
At \(P=7\), the two prime quotients used as first-generation
examples in the divisor-gap note are excluded by the factors
233 and 277, respectively. At \(P=3\), the prime quotient
\((3^{359}+1)/4\) has the prime divisor 125003 in its
successor, and \(125003+1=2^2\cdot3\cdot11\cdot947\) is
then forbidden because 11 is in the gap.

A bounded search over \(P=3,5,7,11,13\), low-phase prime
indices at most 800 with \(h=1,2,4\), and high-phase dyadic
exponents at most 1024 screened 990 eligible exponent forms.
Eligibility used \(r\ge3P^{P^2}\) and the baseline conditions.
The 26 quotient candidates that passed the primality screen
yielded 64 cap checks. The [PARI/GP witness replay](erdos1052-singleton-gap-witnesses.gp)
certifies 50 first-edge exclusions and one two-edge exclusion.
The other 13 checks had incomplete factorisations. The
witness replay checks every divisor and intermediate primality
claim and certifies the three headline root primes. The
remaining exclusions are conditional on the displayed
quotient being a simple row.

## Closing the remaining checks with the exact subtree abundance

The remaining 13 cap checks above can be excluded under the
strong gap on the full residual abundance,
\[
       D/G>\exp(1)P^{P^2}.
\]
This is a condition on the global ratio \(D/G\) even if the
cap \(P\) is imposed only on the selected downstream closure.
Write \(L=2P^{P^2}\), so \(D/G>L\). The exact cut through
the singleton's entire simple subtree gives
\(r A_F=U=2^c T\), with \(T\) supported on repeated
primes at most \(P\). Consequently
\[
  1<U/r<1+1/L .
\]
This condition avoids factoring any successor beyond the root.
For \(P\le5\), enumerate the possible odd parts
\(3^u5^v<2r\) (omit 5 when \(P=3\)). For each, the
least dyadic multiple strictly above \(r\) is determined
by an integer bit length. It already lies outside the interval.

For the other caps let \(A=q+1\), as all the unresolved
forms have \(h=1\). Then \(Ar=q^e+1\). Each prime of
\(A\) is at most \(P\) in these cases. Hence
\[
  0<\log(AU)-e\log q=\sum_{p\le P} b_p\log p<2/L,
\]
with integers \(b_p\) of sum of absolute values at most
\(\operatorname{bitlen}(2r)+e+\operatorname{bitlen}(A)\).
The factor 2 allows both the subtree abundance and
\(\log(1+q^{-e})\), since \(q^e>L\). Lattice reduction
proposes integers \(m>0\). For each proposed \(m\),
let \(d_p\) be the nearest integer to \(m\log p\), and
certify a bound \(\varepsilon\) on all the errors using
the rational atanh series for \(\log p\).
If \(B\) is the stated coefficient budget, then
\[
  B\varepsilon+2m/L<1\quad\Longrightarrow\quad
  \sum_{p\le P}b_p d_p=0,
\]
since the left-hand linear combination of the \(d_p\)
is an integer of absolute value below one. Full rank of
the certified integer rows \((d_p)\) forces \(b=0\),
contradicting the strict positivity of the form. Lattice
reduction only proposes the multipliers. The verification
uses rational inequalities and rational matrix rank.

The same test applies to a whole repeated group with
baseline \(A=1\), where \(U=2^cT\) and
\(U/q^e=A_q\). The coefficient budget for any \(e\le e_0\)
can be taken as \(e_0(\operatorname{bitlen}(P)+1)+2\),
because \(U<2q^e\). At the same strong global gap the
certificate excludes **every** repeated exponent in the
closure through the following bounds, whether or not its
root is a singleton.

| Cap \(P\) | Exponents excluded |
|---|---:|
| 7 | \(e\le10^7\) |
| 11 | \(e\le10^{20}\) |
| 13 | \(e\le10^{27}\) |

The [smooth-cut replay](erdos1052-singleton-smooth-cut-replay.py)
runs the 13 conditional exclusions and the three uniform
exponent certificates using Python 3 and PARI/GP.
The 51 earlier successor-factor certificates use the
physical row height bound alone. Four more of the
13 checks also have elementary cofactor-size exclusions:
after removing factors at most \(P\), a composite
cofactor below \(L^2\) cannot decompose into the simple
primes at least \(L\) required by closure. The smooth
certificate disposes of all 13 under the global gap
without relying on those additional factorizations.
