# Order restrictions in the local receiver sieve

Use the [local receiver sieve](erdos1052-local-receiver-sieve.md) for a
simple forest \(F\) closed under its simple successors. Let \(S\) be
its repeated receiving support, \(R=\min S\), \(a=v_2(n)\),
\(\ell=\log(3+R)\), and \(V=1+\log\log(a+3)\). Assume the abundance of
\(F\) lies in a fixed compact interior part of a certified pure
abundance gap. The same argument applies when the binary abundance
is above \(2-\eta/2\), where \(2-\eta\) is the pure upper gap.

For fixed odd prime relays \(r_1,\ldots,r_k\), a receiver \(q\) is
eligible for relay \(i\) if \(q\mid r_i^{e_i}+1\), where the positive
exponents \(e_i\) may vary. Let \(E\) be the union or intersection of
these eligible prime sets. There is a cutoff \(U=\exp(\ell V)\) such
that
\[
  \sum_{\substack{R\le q\le U\\q\in S\setminus E}}\frac1q
  \ \ge\ \log\ell-\delta\log V-O(1),                 \tag{1}
\]
for the choices of \(\delta\) below. The error depends on the fixed
gap and relays and, for the sharper intersection bounds, a chosen
positive tolerance. In particular, if the left side remains
bounded, then
\[
                 \log(3+R)\ll V^\delta.             \tag{2}
\]
This substitutes a power of \(\log\log a\) in the exponent where
the generic local sieve gives a power of \(\log a\) for \(R\)
itself.

## Local mass required by a pure gap

The prefix through \(R\) is pure, since a charged row has size at
least \(2R-1>R\). The log abundance of that prefix must sit below
the lower gap endpoint. Thus the log tail beyond \(R\) exceeds a
fixed \(g>0\). Put \(M_U=\sum_{q\le U,\ q\in S}1/q\).
Equation (1) of the local receiver sieve gives, for \(a,R\) large,
\[
 g\ll e^{M_U}\left(\frac1\ell+
             \frac{\log\log(a+3)}{\log(3+U)}\right)
 \ll e^{M_U}/\ell.
\]
The remaining terms of the sieve are absorbed by \(g\); bounded
\(a\) or \(R\) can be included in the constants. Hence
\(M_U\ge\log\ell-O(1)\). A harmonic upper bound
\(\sum_{R\le q\le U,\ q\in E}1/q\le\delta\log V+O(1)\)
now gives (1).

## A uniform hole for any finite union of relays

For distinct fixed odd primes \(r_1,\ldots,r_k\), primes
\(q\equiv3\pmod4\) for which all \(r_i\) are quadratic residues
modulo \(q\) are ineligible for all relays, at every exponent.
Their orders all divide the odd number \((q-1)/2\).
By quadratic reciprocity and the Chinese remainder theorem,
these conditions select the fraction \(2^{-(k+1)}\) of the
reduced classes modulo \(4\prod_i r_i\). The prime reciprocal
estimate for a fixed union of reduced residue classes therefore
gives the required harmonic upper bound with
\[
                         \delta=1-2^{-(k+1)}.
\]
This holds for the union with no assumption on the dyadic phases
of the relay exponents.

## Exact order phases for one relay or an intersection

Write \(s_i=v_2(e_i)\). An eligible prime \(q\) has
\(v_2(\operatorname{ord}_q(r_i))=s_i+1\), because \(r_i^{e_i}\)
has order two modulo \(q\). Fix \(t=v_2(q-1)>s_i\). In the
cyclic group modulo \(q\) the exact order condition means that
\(r_i\) is a \(2^{t-s_i-1}\)-th power and is not a
\(2^{t-s_i}\)-th power.

These power conditions can be counted over the fixed cyclotomic
field \(\mathbb Q(\zeta_{2^{t+1}})\). Adjoining the respective
\(2^j\)-th roots of distinct prime radicands gives degree the
product of the \(2^j\)'s over that field. Indeed, at the next
radicand prime the prior fields are unramified, since their
discriminants are supported at 2 and the prior radicands.
The new binomial is Eisenstein at a prime above its radicand.
In the Frobenius fibre over the class
\(q\equiv1+2^t\bmod2^{t+1}\) the action fixes the relevant roots
of unity. A \(2^j\)-th power condition fixes the new radical,
which occurs for one of its \(2^j\) independent choices.
Subtracting the nested power conditions gives
\(2^{s_i-t}\) for relay \(i\), conditionally on that fibre. See
[Sgobba's order-divisibility framework](https://orbilu.uni.lu/handle/10993/46613).

Thus for the intersection of \(k\) relays the density for fixed
phases \((s_i)\), with \(s=\max_i s_i\), is
\[
  \sum_{t>s}2^{-t}\prod_i 2^{s_i-t}
    =\frac{2^{\sum_i s_i-(k+1)s}}{2^{k+1}-1}
    \le \frac1{2^{k+1}-1}.
\]
The initial factor \(2^{-t}\) is the density of the one reduced
class modulo \(2^{t+1}\) specifying \(t\). This gives a harmonic
upper bound uniform in the phases after adding any fixed
\(\varepsilon>0\) to the density. To see the uniformity, first
truncate \(t\) at a constant depending on \(\varepsilon\) and
bound the tail by the class \(1\bmod2^t\) at that cutoff.
There are then finitely many fixed number fields. The [Mertens estimate for fixed Frobenius sets](https://arxiv.org/abs/2103.14747) gives a
bounded error on the whole interval \([R,U]\), uniformly over
the surviving finitely many phase choices. Since
\[
 \log\log U-\log\log R=\log V+O(1),
\]
we may use \(\delta=1/(2^{k+1}-1)+\varepsilon\) in (1). In
particular one fixed relay gives
\(R\le\exp(O_\varepsilon(V^{1/3+\varepsilon}))\) under bounded
exceptional mass, and two mandatory relays give the exponent
\(1/7+\varepsilon\).

If \(R\) is as large as a fixed positive power of \(\log a\),
(1) instead forces a diverging reciprocal mass outside the
eligible relay set, of size at least
\((1-\delta)\log V-O(1)\). The test requires no assumption that
the relay overlap holds. What is open is how to control this
remaining mass when much of the transfer comes through simple
rows or through new repeated donors.
