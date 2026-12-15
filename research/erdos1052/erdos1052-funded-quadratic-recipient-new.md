# A saturated funded layer forces an almost-quadratic simple recipient

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect. Fix an odd prime \(q\), put \(e=e_q\), and suppose
along a sequence with \(a\to\infty\) that

\[
 e\ge\kappa a                                             \tag{1}
\]

for a fixed \(\kappa>0\). In the application, \(q\) is the fixed
receiver supplied linearly by one saturated binary cyclotomic layer.
The [funded-layer export result](erdos1052-funded-layer-export-new.md)
then supplies a constant \(c>0\), fixed independently of \(\eta\), such
that, for all sufficiently large members of the sequence, primitive
recipients of \(q^e+1\) carry at least

\[
 ca                                                        \tag{2}
\]

units of base-two logarithmic mass. For example, fix once and for all
the cutoff exponent in (14) of that note; under its hypotheses (7)--(8),
one may then take any fixed \(c<\kappa\log_2q\). Only (1)--(2), together
with the full primitive mass estimate recalled below, are used here.

Define the repeated-recipient share used here by

\[
 W_{\rm rep}=
 \sum_{\substack{r\ {\rm repeated}\\
                  r\ {\rm has\ a\ primitive\ occurrence\ in}\ q^e+1}}
 v_r(q^e+1)\log_2r.                                   \tag{2a}
\]

Thus it is the total direct mass sent from \(q^e+1\) to repeated
recipient columns having a primitive occurrence, with full valuation
multiplicity; it is not the mass later reached through simple
descendants. The full valuation can also include imprimitive copies at
later raw layers. Their total mass over all recipients is \(O(\log e)\),
so \(W_{\rm rep}\) overcounts the strictly primitive repeated share by
at most \(O(\log e)\). This harmless overcount makes every subtraction
below conservative.

For every fixed \(0<\eta<1\), at least one of the following holds for
all sufficiently large \(a\):

1. \(W_{\rm rep}\ge ca/2\);
2. simple primitive recipients \(r>a^{2-\eta}\) carry at least
   \(ca/3\) units of base-two logarithmic mass. In particular, one
   such recipient satisfies
   \[
   \boxed{r>a^{2-\eta}}.                                 \tag{3}
   \]

Consequently, if \(W_{\rm rep}=o(a)\), and \(R_a\) is the largest
simple primitive recipient, then

\[
 \boxed{
 \liminf_{a\to\infty}\frac{\log R_a}{\log a}\ge2.
 }                                                        \tag{4}
\]

The large-recipient alternative is abundance-negligible even though it
carries linear logarithmic factor mass. Let \(\mathcal P_\eta\) be the
set of simple primitive recipients above \(a^{2-\eta}\). Using natural
logarithms for abundance, and recalling that there are at most \(a+1\)
simple physical rows,

\[
 \sum_{r\in\mathcal P_\eta}\log\left(1+\frac1r\right)
 \le\sum_{r\in\mathcal P_\eta}\frac1r
 \le\frac{a+1}{a^{2-\eta}}
 =O(a^{\eta-1})=o(1).                                  \tag{4a}
\]

Thus a set with negligible abundance can still transport the linear
mass asserted above. This observation supplies no global cancellation
or descent by itself.

Thus the alternative of merely having
\(\Omega(a/\log a)\) polynomially large simple recipients cannot remain
entirely below the almost-quadratic scale. This does not exclude one
recipient of size \(a^{2+o(1)}\), nor does it exclude linear repeated
absorption.

## A large exponent already forces mass above the cutoff

Write

\[
 e=2^s m,
 \qquad m\text{ odd}.
\]

The eligible raw layer orders in \(q^e+1\) are

\[
 \mathcal H(e)=\{2^{s+1}d:d\mid m\}.                     \tag{5}
\]

The raw-layer calculation in the funded-layer note gives, uniformly
under (1),

\[
 W_{\rm prim}(q^e+1)=(1-o(1))e\log_2q,                   \tag{6}
\]

where \(W_{\rm prim}\) counts the primitive occurrences, with primitive
valuation multiplicity. A simple recipient has total incoming capacity
one. Hence its valuation in \(q^e+1\) is exactly one, while any larger
full valuation belongs to the repeated share. Replacing the strictly
primitive repeated contribution by \(W_{\rm rep}\) loses at most the
already noted \(O(\log e)\) and is always an upper estimate.

Assume that the first alternative fails, and set

\[
 X:=a^{2-\eta}.                                          \tag{7}
\]

The total dyadic cost of all odd physical rows is \(a+1\), and every
odd row costs at least one. There are therefore at most \(a+1\) simple
rows in the entire number. The primitive mass from this source carried
by simple recipients at most \(X\) is at most

\[
 (a+1)\log_2X=(2-\eta)(a+1)\log_2a.                     \tag{8}
\]

For all sufficiently large \(a\), equation (6) gives
\(W_{\rm prim}\ge e\log_2q/2\). Fix

\[
 M_0=\frac8{\log_2q}.
\]

If \(e>M_0a\log_2a\), then the full primitive mass exceeds
\(4a\log_2a\). The mass in repeated recipients is less than \(ca/2\),
while (8) is less than \(3a\log_2a\) for large \(a\). Consequently the
simple primitive mass above \(X\) is at least

\[
 a\log_2a-\frac{ca}{2}>\frac{ca}{3}                     \tag{9}
\]

for all sufficiently large \(a\), which is the second alternative.

It remains to consider

\[
 e\le M_0a\log_2a.
\]

In this range the elementary divisor bound implies

\[
 \tau(e)=a^{o(1)}.                                       \tag{10}
\]

This case split is essential. Without either the direct large-exponent
estimate (9) or the displayed upper bound on \(e\), the number of raw
orders in (5) need not be subpolynomial in \(a\).

## At a moderate exponent, all mass below the cutoff is sublinear

Set

\[
 H=a^{1-\eta/3}.                                        \tag{11}
\]

For fixed \(q\), the cyclotomic product gives a constant \(K_q\) such
that, uniformly for \(h\ge2\),

\[
 \log_2\Phi_h(q)\le\varphi(h)\log_2q+K_q.               \tag{12}
\]

There are at most \(\tau(m)\le\tau(e)\) eligible orders. Since
\(\varphi(h)\le h\le H\), the total mass of all eligible layers whose
order is at most \(H\), including any imprimitive factors and hence also
all their primitive factors, is at most

\[
 \begin{aligned}
 \sum_{\substack{h\in\mathcal H(e)\\h\le H}}
       \log_2\Phi_h(q)
 &\le\tau(e)\bigl(H\log_2q+K_q\bigr)\\
 &=a^{1-\eta/3+o(1)}
 =o(a).                                                 \tag{13}
 \end{aligned}
\]

It remains to bound recipients at most \(X\) whose exact order is
greater than \(H\). If their number is \(n_H\), exact-order slots give
an upper bound for \(n_H\) directly.

## Exact-order slots finish the moderate-exponent case

If \(r\) is primitive at exact order \(h\), then

\[
 h=\operatorname{ord}_r(q)\mid r-1,
 \qquad r\equiv1\pmod h.                               \tag{15}
\]

For a fixed \(h>H\), every possible prime recipient has
\(r=1+jh\) with \(j\ge1\). There are therefore at most
\(\lfloor(X-1)/h\rfloor\le X/h\le X/H\) such integer slots before
imposing primality.
Exact multiplicative order assigns each primitive recipient to a unique
order in (5). Hence (10)--(11) give the unconditional slot bound

\[
 \begin{aligned}
 n_H
 &\le\tau(e)\frac XH\\
 &=a^{o(1)}a^{(2-\eta)-(1-\eta/3)}\\
 &=a^{1-2\eta/3+o(1)}
 =o\!\left(\frac a{\log a}\right).                     \tag{16}
 \end{aligned}
\]

Every simple recipient counted here occurs with valuation one and has
logarithmic weight at most \(\log_2X=O(\log a)\). Equation (16) therefore
shows that the high-order simple mass at or below \(X\) is \(o(a)\).
Together with the low-order estimate (13), the entire simple primitive
mass at or below \(X\) is \(o(a)\).

By (2), and because \(W_{\rm rep}<ca/2\), all simple primitive
recipients together carry at least \(ca/2\) mass. Hence those above
\(X\) carry at least \(ca/2-o(a)>ca/3\) for sufficiently large \(a\).
This proves the strengthened second alternative and the dichotomy.

The argument uses no distribution theorem for primes in progressions:
it counts all integer slots \(1\bmod h\). It also uses no claim that
simple descendant branches remain disjoint. The only capacity facts
needed are that a simple primitive recipient occurs with valuation one
and that the global odd-row dyadic ledger permits at most \(a+1\)
simple physical rows. Since each such recipient is already supplied by
the repeated row at \(q\), it is automatically exterior to the binary
simple forest, but this seed non-overlap is not needed for the numerical
slot contradiction.

## Scope of the improvement

The conclusion strengthens the last-stage alternatives in the funded
layer argument only below exponent two. At the scale \(X=a^M\), the same
count is

\[
 \#\{r\le X:\operatorname{ord}_r(q)>H\}
 \le a^{M-1+\eta/3+o(1)}.
\]

It beats the required \(a/\log a\) roots precisely when \(M<2\), after
choosing the order cutoff exponent sufficiently close to one. For
\(M\ge2\), the available congruence slots are compatible with all the
current dyadic and valuation budgets. Closing the problem still requires
an obstruction to an almost-quadratic or larger simple row, or an
obstruction to the competing linear repeated absorption.

The later [physical-row theorem](erdos1052-high-physical-recipient-mass-new.md)
removes the repeated-share assumption for the location of successor mass:
almost all of it enters rows above the almost-quadratic cutoff, whether
their bases are simple or repeated. The present theorem additionally
identifies linear mass in simple rows when repeated absorption is small.
