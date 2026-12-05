# A prime-adic bound on the integer gap of a residual cut

Let a nonempty union of residual odd rows have incoming odd product \(I\), outgoing odd product \(O\), and dyadic cost \(K\). Put \(d=\gcd(I,O)\), \(I'=I/d\), \(O'=O/d\). Its exact abundance \(A=2^K O'/I'\) satisfies \(1<A<2\). Define the positive reduced integer gap
\[
 G'=2^K O'-I',\qquad J=\log I',\qquad
 H=\log\max(O',G').
\]
Here \(I',O',G'\) are odd, \(\gcd(I',O')=\gcd(I',G')=1\), and \(O'<I'\), since \(K\ge1\) and \(A<2\). In particular \(I'\ge3\). Let \(P\) be the largest prime divisor of \(I'\).

## A uniform asymmetric prime-adic sum

For each odd \(q\mid I'\), the exact relation is
\[
 v_q(I')=v_q\bigl(2^K(O'/G')-1\bigr).
\]
The two arguments \(2,O'/G'\) are units at \(q\), and the form is nonzero and positive. The coefficient of the second argument is one. Apply Yu, *p-adic logarithmic forms and group varieties II*, Theorem 2, page 339, equations (1.13)–(1.14). For \(q\equiv3\bmod4\) use the rational field, and for \(q\equiv1\bmod4\) use a split place of \(\mathbf Q(i)\). In both fields the degree is bounded by two and the local residue and ramification degrees are one. This satisfies (1.2) and leaves rational valuations unchanged. The coefficient one attains the minimum valuation in (1.13), and no multiplicative independence is needed by the theorem as stated. See [Yu 1999](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii).

Write \(h_1,h_2\) for the heights from (1.5), so \(h_1\asymp\log q\) and \(h_2=\max(H,\log q/d_f)\), with \(d_f\le2\) the field degree. Choose \(B=\max(K,3)\), \(B_2=1\), and \(\delta=(h_1/2)\min(1,h_2/K)\) in (1.14). Then \(\delta B=O(h_1h_2)\) and the auxiliary logarithm is \(O(\log(2q)+\log^+(K/h_2))\). Formula (1.10) gives the coefficient \(O(q/(\log q)^2)\) for these two arguments. Thus
\[
 v_q(I')\log q
 \ll q\,h_2\,[\,\log(2q)+\log^+(K/h_2)\,].
\]
The estimate is valid also if \(O'/G'=1\), by the stated theorem or directly by lifting \(2^K-1\).

Put \(\ell=\log(3P)\) and \(U=H+\ell\). The function \(u(\ell+\log^+(K/u))\) is increasing. Sum over \(q\mid I'\), using \(\sum_{q\le P,\ q\text{ prime}}q\ll P^2/\ell\), to obtain
\[
 J\ll \frac{P^2}{\ell}U\,[\,\ell+\log^+(K/U)\,].                 \tag{1}
\]
In fact the first factor \(P^2/\ell\) may be replaced by the actual sum \(\sum_{q\mid I'}q\). If the input has sparse support this is an immediate further gain.

The exact cut gives \(K\log2=\log(I'/O')+\log A\le J+\log2\), hence \(K\ll J\). Equation (1) can therefore be inverted without a residual logarithmic loss:
\[
 \boxed{\quad \log\max(O',G')+\log(3P)\gg \frac{\log I'}{P^2}.\quad}       \tag{2}
\]
Indeed if \(U\le\eta J/P^2\), the right hand side of (1), with its absolute constant, is at most \(C\eta J[1+\log^+(cP^2/\eta)/\ell]\). Choose the absolute positive \(\eta\) small enough to make this less than \(J\). This contradicts (1). The estimate is unconditional for all these cuts, whether or not a near-ceiling assumption is imposed.

## The global gap and all downstream suffixes

For the full residual, put \(D\) for binary transfer, \(b\) for its dyadic cost and \(G=2^b-D>0\). Then \(I'=D,O'=1,G'=G\). In particular
\[
 \log G+\log(3P)\gg \frac{\log D}{P^2},
\]
where \(P=\max\operatorname{supp}D\). If \(\log(D/G)\ge\gamma a\) and \(P\le a^\theta\) with fixed \(0<\theta<1/2\), then \(\log D\ge\gamma a\) and
\[
 \log G\gg_\gamma a/P^2
\]
for large \(a\). This excludes bounded or polynomially bounded \(G\) in that regime, without restricting valuations or the number of receiving primes.

More generally, remove any predecessor-closed prefix of the residual condensation graph, with dyadic cost \(s\) and abundance \(A_{\rm pre}\ge1\), leaving a nonempty downstream-closed suffix. (Equivalently take the complement of any nonempty downstream-closed collection.) Its incoming odd product \(I_{\rm suf}\) has no odd outflow and satisfies
\[
 2^s I_{\rm suf}=D A_{\rm pre},\qquad
 G_{\rm suf}:=2^{b-s}-I_{\rm suf}>0,\qquad
 2^sG_{\rm suf}=2^b-D A_{\rm pre}\le G.
\]
Thus \(G_{\rm suf}\le G/2^s\); the bound is strict for a nonempty removed prefix. Using \(I_{\rm suf}=2^{b-s}/A_{\rm suf}>2^{b-s-1}\), (2) gives, with \(P_{\rm suf}=\max\operatorname{supp}I_{\rm suf}\),
\[
 \boxed{\quad
 \log G-s\log2+\log(3P_{\rm suf})
 \gg \frac{(b-s-1)\log2}{P_{\rm suf}^2}.
 \quad}
\]
The same argument works for a downstream-closed set of actual residual rows with no odd outflow, not just complete repeated groups. This measures the cost of a long topological prefix: stripping its already-spent dyadic cost decreases the integer gap available to the remaining receivers. Every bound above is about the reduced odd input support and requires no cap on other residual bases.

## Small-prime receipts in every component

The summation for (1) can be restricted to primes at most
\(Y\), regardless of the other prime factors of \(I'\).
Writing \(I'_{\le Y}\) for their part of \(I'\) and
\(\ell_Y=\log(3Y)\), it gives
\[
 \log I'_{\le Y}\ll
  \frac{Y^2}{\ell_Y}(H+\ell_Y)
       [\ell_Y+\log^+(K/(H+\ell_Y))].                         \tag{3}
\]
Apply this to each odd frontier product \(F\) immediately
before processing a strongly connected component. If \(s\)
is the cost already spent, then \(F\) is the incoming
product of the remaining downstream-closed suffix and
\(F=2^{b-s}-G_{\rm suf}\). Consequently \(K=b-s\le a+1\)
and \(H=\log G_{\rm suf}\le\log G-s\log2\). The incoming
product \(I_Q\) of the next component divides \(F\), since
all of its exterior receipts come from the binary transfer
or previously processed components. Also
\(\log I_Q\ge g=\log(D/G)\), by the positive integer
gap in its own cut.

Suppose \(g\ge\gamma a\) for fixed \(\gamma>0\). For any
fixed \(0<\beta<1/2\), take \(Y=a^\beta\). If
\(\log G=o(a^{1-2\beta})\), the right side of (3) is
\(o(a)\), uniformly over all frontiers. Thus every
strongly connected component receives at least \(g-o(a)\)
log weight through receiving primes above \(a^\beta\).
Each component therefore contains such a prime, even if
its other repeated bases are small. The same estimate
at the initial frontier \(F=D\) shows that binary
transfer into all primes up to \(a^\beta\) is \(o(a)\).
When \(G>1\), the [direct binary factor bound](erdos1052-near-ceiling-direct-factor.md)
also gives log weight \(o(a)\) for direct binary transfer.
Under those hypotheses the binary simple forest sends
\(\log D-o(a)\) to repeated primes above \(a^\beta\).

## Receiving rank at polynomial-sized gaps

If \(G\le a^B\) for fixed \(B\), then at every frontier
the individual valuation bound above gives
\[
             v_q(F)\log q\ll_{B,\theta}q\,(\log(a+3))^2
             \qquad(q\le a^\theta)
\]
for each fixed \(\theta>0\). Indeed \(K\le a+1\),
\(H=O_B(\log a)\), and \(h_2=O_{B,\theta}(\log a)\)
in the odd-prime estimate before summing. Therefore
a component whose exterior receiving primes are all at
most \(a^\theta\) needs at least
\[
       \gg_{\gamma,B,\theta} a^{1-\theta}/(\log(a+3))^2
\]
distinct exterior receiving bases when \(g\ge\gamma a\).
This also holds for the whole binary transfer or for
any downstream-closed suffix under the respective cap
on its exterior input. It applies for \(\theta\ge1/2\)
as well, where the conclusion about almost all transfer
using larger primes from the previous section does not
apply at that threshold.

## If only a few primes carry the large receipts

Suppose \(G\le a^B\), \(g\ge\gamma a\), and choose
\(Y=(\log(a+3))^u\) for any fixed \(u>0\). For any
downstream-closed suffix with frontier \(F\), (3) bounds
\(\log F_{\le Y}\) by a fixed power of \(\log(a+3)\).
Retain only the \(t\) prime factors of \(F\) above \(Y\)
as separate arguments in the exact positive form
\(2^K/F-1\). Pool \(F_{\le Y}\) as one integer argument
of coefficient \(-1\) if nontrivial. All other
coefficients are \(O(a+1)\); the form is at most \(e^{-g}\).
The rational [Matveev estimate](https://www.mathnet.ru/eng/im314)
now gives
\[
  \log a\ \le\
  \sum_{\substack{q\mid F\\q>Y}}\log\!\big(30(1+\log q)\big)
      +O_{B,\gamma,u}(\log(t+3)+\log\log(a+3)).
\]
In particular if at most \(t_0\ge1\) primes lie above
\(Y\), at least one of them has
\(\log q\ge a^{1/t_0-o(1)}\). This allows arbitrarily many
small receiving primes and isolates a large-prime
alternative with no upper bound on the other bases.

## Exact bounded frontier scan

The [integer sieve replay](erdos1052-prime-adic-cut-gap-scan.py)
excludes all \(16{,}648{,}192\) pairs \(64\le K\le8192\),
\(1\le G'\le4095\) with \(G'\) odd, for which
\(2^K-G'\) could have every prime factor at most 127.
For each odd prime \(q\le127\), the sieve marks its
valuation at all gaps in the progression
\(G'\equiv2^K\bmod q^j\) for each possible power \(q^j\).
The integer bit length of \(q^{64}\) is an upper bound
for \(64\log_2q\). Thus the sieve gives an exact upper
bound for the small-prime log mass. A smooth candidate
would need mass greater than \(64(K-1)\) on that scale.
There are no finalists even before exact trial division.

In particular if \(76\le b\le8192\) and \(G\le4095\),
every nonempty downstream-closed cut has an exterior
receiving prime above 127. Its complement spends at
most 11 dyadic units because \(2^sG_{\rm suf}\le G\)
with \(G_{\rm suf}\ge1\). Its remaining cost and gap
therefore lie inside the checked box.

## Common primes at successive frontiers

If two distinct processed prefix costs are \(s<t\), with
positive suffix gaps \(G_s,G_t\), then
\[
  0<2^{t-s}F_t-F_s=G_s-2^{t-s}G_t<G_s.
\]
The sign follows because the groups processed between
the two cuts have abundance greater than one. Hence
\(\gcd(F_s,F_t)<G_s\le G/2^s\). In particular all prime
factors of \(F_s\) above \(G_s\) must belong to the next
component: a prime in any other unprocessed component
would persist to the next frontier. The same argument
bounds the whole bypass factor by \(G_s\), since all
valuation units assigned to other unprocessed components
remain in the frontier. Across distinct nonempty frontiers
the prime supports above the global \(G\) are disjoint.

## A near-linear receiving base before the final component

Let a component \(Q\) be processed at cost \(s\) in
topological order, with at least one component remaining
after it. Put \(H_s=\log G_s\) and let \(k\) be the cost
of \(Q\). Applying the remaining integer-gap identity
after this step gives \(2^k\le G_s\), so
\(k\le H_s/\log2\). The number of different exterior
receiving primes of \(Q\) is at most \(k\), because these
are repeated origins of \(Q\) and each costs at least
one unit. For a receiving prime \(q\le a\), the individual
form of (3) bounds its log weight by
\(O(q(H_s+\log(a+3))\log(a+3))\). Since \(Q\) needs incoming
log weight at least \(g\), its largest exterior receiving
prime \(P_Q\) satisfies
\[
 P_Q\gg \frac{g}{H_s(H_s+\log(a+3))\log(a+3)}
\]
if \(P_Q\le a\); the asserted scale needs no estimate
when \(P_Q>a\).

In particular, when \(g\ge\gamma a\) and \(G\le a^B\)
for fixed \(\gamma,B>0\), every component processed
before the last needs an exterior receiver
\(\gg_{\gamma,B}a/(\log(a+3))^3\).
If all repeated bases are bounded by \(a^\theta\) for
fixed \(\theta<1\), this forces the entire residual
graph to be strongly connected for sufficiently large
\(a\). More generally if \(\log G\le a^\eta\) for
fixed \(\eta>0\), the same conclusion holds when
\(\theta+2\eta<1\).

## Cross-transfer needed at every repeated base

For an individual repeated group at \(q\), cancel its
self-returns from the exact group abundance. The remaining
denominator is \(q^{d_q}\), where \(d_q\) is the valuation
received from the binary group and from other repeated
groups. Its positive integer gap gives
\(d_q\log q\ge g\). If \(G\le a^B\), \(g\ge\gamma a\)
and every repeated base is at most \(a^\theta\) for
fixed \(\theta<1\), the binary receipt at each \(q\)
has log weight \(O(q\log^2(a+3))=o(a)\), uniformly
in \(q\). Thus every repeated base needs at least
\(g-o(a)\) log weight from other repeated groups.
The lower bound on binary receiving rank above gives
a total cross-transfer of
\(\Omega_{\gamma,B,\theta}(a^{2-\theta}/\log^2(a+3))\).
Transfers directly from repeated rows account for only
\(O(P^2)\) when \(\theta<1/2\), by the
[cyclotomic divisor gap](erdos1052-local-cyclotomic-divisor-gap.md),
so in that range almost all the cross-transfer has to
pass through simple rows.

## Extended bounded scan

Running the replay with `--extended` checks
\(133{,}959{,}680\) pairs, with \(64\le K\le32768\),
odd \(G'\le8191\) and prime cap 1021. The same integer
upper-log test has no finalists.
Thus if \(77\le b\le32768\) and \(G\le8191\), every
nonempty downstream-closed cut has an exterior receiving
prime above 1021, since at most 12 dyadic units can have
been spent before the cut.
