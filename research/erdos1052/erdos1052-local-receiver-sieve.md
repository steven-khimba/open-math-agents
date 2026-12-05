# A local receiver sieve for binary and residual abundance gaps

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(F\) be any
set of its simple odd rows. Let \(S_F\) be the repeated odd
primes paid by some row of \(F\). For \(U\ge3\), write
\[
 M_U=\sum_{\substack{q\in S_F\\q\le U}}\frac1q .
\]
There are absolute effective constants for which, for \(H\ge 3\),
\[
 \sum_{\substack{p\in F\\p>H}}\log(1+1/p)
 \ll e^{M_U}\left(
     \frac1{\log(3+H)}+\frac{\log\log(a+3)}{\log(3+U)}
 \right)+H^{-1/2}+(1+a)^{-1}.                    \tag{1}
\]
Only the receiving primes below \(U\) occur on the right.
Their valuations, and all receiving support above \(U\), are
unrestricted. The proof uses the dimension-one and
dimension-two residues of the
[full incoming ledger sieve](erdos1052-receiving-columns.md#a-stronger-condition-from-the-full-incoming-ledger).
For this support-only bound, the omitted small-prime columns
each have capacity at most one, so counting exceptional rows
directly suffices.

## Proof of the local tail

Work in a dyadic block \(Z<p\le 2Z\) and take a sieve
cutoff \(z=\lfloor Z^{1/12}\rfloor\). Choose a sufficiently
small absolute \(\gamma>0\). Put \(V=\min(U,z^\gamma)\).
Each odd prime \(q\le V\) outside \(S_F\) divides \(p+1\)
for at most one row in \(F\). Indeed, if it is received from
\(F\), its global exponent is one, since repeated recipients
are in \(S_F\). Thus at most \(V\) rows in the block fail
some restriction \(p\not\equiv-1\bmod q\) for such \(q\).
Their reciprocal contribution is at most \(V/Z\ll Z^{-1/2}\).

Every remaining row avoids residue 0 at odd sieve primes,
and avoids residue \(-1\) at \(q\le V\) outside \(S_F\).
Put \(\nu(q)=1+\mathbf 1_{\{q\le V,\ q\notin S_F\}}\).
The Selberg quadratic form in the linked proof bounds their
count by \(O(Z/G+z^6)\), with
\[
 G=\sum_{\substack{d\le z\\d\ {\rm odd,\ squarefree}}}
      \prod_{q\mid d}\frac{\nu(q)}{q-\nu(q)}.
\]
To bound \(G\) below, form the product of the local factors
over odd primes \(q\le z^\gamma\). Normalise its expansion as
a distribution over squarefree products of these primes.
The expected log of the product is
\(\sum_{q\le z^\gamma}\nu(q)\log q/q\ll\gamma\log z\).
Choose \(\gamma\) so at least half the total product weight
is on \(d\le z\), by Markov's inequality. The usual Mertens
product gives the contribution \(\gg\log z\) from residue 0.
The extra factor at a prime with two residues is
\((q-1)/(q-2)\ge e^{1/q}\), so
\[
 G\gg \log Z\,\log(3+V)\,e^{-M_U}.
\]
Here the extra prime reciprocal sum is at least
\(\log\log(3+V)-M_U-O(1)\). Bounded values of \(Z\) can be
absorbed in the constants. The block's reciprocal sum is
therefore at most a constant times
\[
 \frac{e^{M_U}}{\log Z\,\log(3+\min(U,Z^{\gamma/12}))}
     +Z^{-1/2}.
\]
Terms through \(Z\asymp(a+1)^2\) sum to the first two
terms of (1). In detail, the inverse of the second log is
bounded by the sum of the inverses of
\(\log(3+U)\) and \(\log(3+Z^{\gamma/12})\).
The resulting dyadic sums are \(O(\log\log(a+3))\) and,
for the product of both logarithms, \(O(1/\log(3+H))\).
There are at most \(a+1\) odd rows, since their successor
costs sum to \(a+1\). Above \((a+1)^2\) their reciprocal
contribution is \(O((1+a)^{-1})\). Finally
\(\log(1+1/p)\le1/p\).

## A polylogarithmic receiver in every certified gap

Suppose now \(F\) is closed under its simple successors, as
is the binary simple forest or the union of all residual
simple forests. If no receiver from \(F\) has base at most
\(H\), then the rows of \(F\) at most \(H\) form a pure
closed squarefree configuration. Every odd factor of a
successor lies below its parent. A repeated factor at that
level would be a receiver below \(H\), and each actual
simple receiver has valuation capacity one.

Let \((L,V_0)\) be a certified gap for pure abundance, and
let \(J\) be a compact subinterval of this gap. Consider
forests with \(\mathcal A(F)\in J\). For each fixed \(M\),
one can choose \(H=H(J,M)\) and \(C=C(J,M)\) such that,
for all sufficiently large \(a\), at least one of the
following holds:
\[
  \min S_F\le H,\qquad
  \sum_{\substack{q\in S_F\\q\le(\log(a+3))^C}}\frac1q>M.
\]
Indeed, if both fail, choose the cutoff \(U=(\log(a+3))^C\).
First enlarge \(H\) and then \(C\) in (1). The difference
between the logs of the whole and prefix abundances is then
less than the positive logarithmic distance from \(J\) to \(L\).
The prefix also has abundance below \(V_0\), since it is a
subproduct. Purity contradicts the lower endpoint of the gap.

For the binary forest, the exact identity
\(\mathcal A(F)=W/(1+2^{-a})\), with
\(W=D/2^{\lfloor\log_2D\rfloor}\), transfers this conclusion
to \(W\) in a compact interior subinterval of any of the
[53 certified pure gaps](erdos1052-prime-transfer-intervals.py).
The endpoints of the gap below 2 can be treated separately:
if \(\eta=1/17{,}645{,}000{,}000\) and
\(\mathcal A(F)>2-\eta/2\), the prefix is still below 2, and
the assumption of a sufficiently small tail would put it
strictly above \(2-\eta\), forbidden by
[Hargrave's Theorem A](https://zenodo.org/records/24734755).

For example, set \(M=1\) in either conclusion. There is then
a repeated prime fed by \(F\) at most \((\log(a+3))^{O_J(1)}\).
Near the upper dyadic endpoint this improves the earlier
[subpolynomial bound](erdos1052-binary-transfer-support-tail.md)
for the least **indirect** binary receiver. If
\(G=2^{1+\lfloor\log_2D\rfloor}-D\), that receiver's exponent
is \(\gg\log(D/G)/\log\log(a+3)\), since its full prime power
has abundance at most \(1+G/D\). This estimate targets
specific mantissa regimes and does not bound \(a\) uniformly.
