# Transfers across a cut defined by large exponents

Let \(n\) be unitary perfect. For an odd prime base \(p\) of \(n\),
write \(e_p=v_p(n)\), \(H_p=e_p\log p\), and define the raw
edge weight
\[
 J(p,q)=v_q(p^{e_p}+1)\log q
\]
at each odd receiving prime \(q\). These weights count actual
successor factors, before compression into origin groups.

Fix \(B>1\) and \(R\ge3\), and let \(U\) be any set of odd bases
\(p\ge R\) satisfying \(e_p>p^B\). For any two subsets \(P,Q\) of
\(U\), put \(W_P=\sum_{p\in P}H_p\) and \(W_Q=\sum_{q\in Q}H_q\).
Then for some \(\delta_B>0\),
\[
 \sum_{p\in P}\sum_{q\in Q}J(p,q)
 \ll_B R^{-\delta_B}(W_P+W_Q).
 \tag{1}
\]
In particular a set of bases with unusually large exponents
cannot recycle a positive proportion of its total valuation
weight within the set when its least base tends to infinity.
The conclusion allows arbitrary row count and arbitrary ratios
of exponents and base sizes.

## Incoming and outgoing estimates at different heights

For a contributing edge \(p\to q\), put
\(d=\operatorname{ord}_q(p)/2\). Lifting the exponent gives
\[
 v_q(p^{e_p}+1)=v_q(p^d+1)+v_q(e_p),\qquad d\le (q-1)/2.
\]
Indeed \(e_p/d\) is odd and \(q\nmid d\). The baseline summed
over small prime bases is
much smaller than the sum of its individual upper bounds.
In fact, for \(X\ge3\),
\[
 \sum_{\substack{p\le X\\p\ {\rm prime}}}
 v_q(p^{q-1}-1)\ \ll\ X+q\log X .
 \tag{2}
\]
To see this, write \(N_j\) for the number of primes \(p\le X\)
with \(p^{q-1}\equiv1\bmod q^j\), and take \(k=\lceil\log q\rceil\).
The solutions to this congruence form a subgroup of order
\(q-1\) modulo \(q^j\): each nonzero root modulo \(q\) lifts
uniquely, since its derivative is nonzero modulo \(q\).
If \(X^k\le q^j\), products of \(k\) distinct qualifying primes
are distinct integers at most \(q^j\) by unique factorisation.
They are all units modulo \(q^j\), so their residues are
distinct and remain in this subgroup. Hence
\[
 \binom{N_j}{k}\le q-1,\qquad N_j\ll\log q,
\]
where the second assertion uses \(\binom{N}{k}\ge(N/k)^k\)
for \(N\ge k\). For \(j<k\log X/\log q\) use the ordinary
prime count \(N_j\ll X/\log X\). This part sums to \(O(X)\),
since its number of levels is \(O(\log X)\). The remaining
part sums to \(O(q\log X)\), since no level exceeds
\((q-1)\log X/\log q\). Summing \(N_j\) proves (3).

Fix a receiver \(q\in Q\) and count donors in \(P\) with
\(H_p\le H_q\). They satisfy \(p\le X=H_q^{1/B}\) and
\(\log e_p\le \log H_q\). The source baseline \(v_q(p^d+1)\)
equals \(v_q(p^{q-1}-1)\) on a contributing edge, by lifting
\(p^d\equiv-1\bmod q\) through the multiple \(q-1\) of \(2d\),
which is coprime to \(q\). Thus (2) bounds the aggregate
baseline log weight by \(O((X+q\log X)\log q)\). The exponent
corrections add at most \(O_B(X)\), since each contributes
at most \(\log H_q\) and there are \(O(X/\log X)\) prime bases.
Also \(q<X\). Dividing by \(H_q\), the total is
\[
 O_B\bigl(H_q^{1/B-1}(\log H_q)^2\bigr)
 =O_B(R^{-\delta''_B})
\]
for some \(\delta''_B>0\), since \(H_q>q^B\ge R^B\) and \(B>1\).
Summing over \(q\) bounds this part of (1).

For the remaining edges fix a donor \(p\in P\). Every receiving
base \(q\in Q\) with \(H_p>H_q\) has
\(q<H_p^{1/B}=:Y\). Group those receivers by the half
order \(d=\operatorname{ord}_q(p)/2\). It divides \(e_p\) and
satisfies \(2d\mid q-1\). Since \(p\) has exact order \(2d\) modulo \(q\), it cannot divide the other cyclotomic factors of
\(p^{2d}-1\), whose indices are proper divisors of \(2d\).
Consequently the part \(q^{v_q(p^d+1)}\) divides
\(\Phi_{2d}(p)\). For fixed \(d\), multiplying over the distinct
receivers shows that the baseline log valuation is at most
\[
 \log\lvert\Phi_{2d}(p)\rvert
 \le\varphi(2d)\log(p+1)\le Y\log(p+1).
\]
The middle bound comes from the roots of the cyclotomic
polynomial on the unit circle. Summing over the at most
\(\tau(e_p)\) possible \(d\) bounds the baseline outgoing
weight from \(p\) by \(Y\tau(e_p)\log(p+1)\).
The sum of its exponent corrections is at most \(\log e_p\),
because \(\sum_{q\le Y}v_q(e_p)\log q\le\log e_p\).

For every \(\varepsilon>0\), \(\tau(e)\ll_\varepsilon e^\varepsilon\).
Indeed \((k+1)\le 2^k\le \ell^{\varepsilon k}\) on all sufficiently
large prime bases \(\ell\), and the ratio
\((k+1)/\ell^{\varepsilon k}\) is bounded separately for each of the
finitely many smaller primes over all \(k\ge0\). Choose \(\varepsilon\)
so that \(1/B+\varepsilon<1\). The far outgoing weight
relative to \(H_p\) is then at most
\[
 O_B\bigl(H_p^{1/B+\varepsilon-1}\log H_p\bigr)
 =O_B(R^{-\delta'_B})
\]
for a fixed \(\delta'_B>0\), since \(H_p>p^B\ge R^B\).
Taking \(\delta_B\) small enough handles both estimates. We may
also take \(\delta_B\le B\), to absorb the dyadic loss below.

## Consequences for a set of large receivers

Take \(P=Q=U\) and write \(W=W_U\). The binary origin together
with odd bases outside \(U\) must send at least
\((1-O_B(R^{-\delta_B}))W\) into \(U\) by exact incoming balance.
The outgoing weight from \(U\) to its complement among the
odd bases has the same lower bound: an odd row sends
\[
 \log(p^{e_p}+1)-v_2(p^{e_p}+1)\log 2
 \ \ge\ H_p-\log(p+1)
\]
to odd primes. Here \(v_2(p^{e_p}+1)\le v_2(p+1)\), and
\(\log(p+1)\le 2H_p/e_p\). Thus the total dyadic loss is
at most \(2R^{-B}W\). Removing internal edges proves the
outgoing estimate.

For a concrete consequence, let \(r\) be the least repeated
odd prime and take \(U=\{p:e_p>p^B\}\) for a fixed \(B>1\).
For \(r\) tending to infinity, the
[receiver progression sieve](erdos1052-group-charge.md#prescribed-residue-classes-of-receivers)
gives a set \(S\subset U\) of even-exponent receivers
\(q\equiv7\bmod8\) with reciprocal mass \(\gg\log r\).
These receivers have
[no binary supply and only odd-exponent donors](erdos1052-odd-phase-supply.md#a-phase-restricted-incoming-cut).
Apply (1) with \(P\) equal to the odd-exponent part of \(U\)
and \(Q=S\). It follows that either odd-exponent donors outside
\(U\) supply at least half the demand \(W_S\), or odd-exponent
bases in \(U\) have combined weight \(\gg_B r^{\delta_B}W_S\).
This separates low-capacity supply from a much larger high-capacity
reservoir without assuming bounded in-degree. It leaves open
alternation between the two sets of bases, and does not give
an upper bound for the full valuation weight.

## Including the binary component

Let \(H_2=a\log2\), with \(a=v_2(n)\). Including the binary
component in \(U\) preserves the small internal weight bound,
now with \(H_2+W_U\) on the right. To check the new edges, first
consider a receiver \(q\in U\) with \(H_q\ge H_2\). The binary
baseline and exponent correction together contribute at most
\[
 \tfrac12(q-1)\log 2+\log 2+\log a
 \ll q+\log(2H_q).
\]
Relative to \(H_q\), this is \(O_B(R^{-\delta})\) for some
\(\delta>0\), since \(H_q>q^B\). For all receivers with
\(H_q<H_2\), use the same cyclotomic bound with donor base two,
exponent \(a\), and \(Y=H_2^{1/B}\). If there are any such
receivers then \(H_2>R^B\), so their total is
\(O_B(R^{-\delta}H_2)\). The dyadic output from all odd bases
in \(U\) is at most \(2R^{-B}W_U\), as above. The binary
component has zero output to itself.

The full incoming weight to the enlarged set is
\(H_2+W_U+\log2\), because the exact dyadic valuation of the
successor product is \(a+1\). If \(W_{\rm out}\) is the
weight of the odd bases outside \(U\), their full outgoing
weight is at most \(W_{\rm out}+\log2\): the total log
abundance over all rows is \(\log2\). Thus
\[
 W_{\rm out}\ \ge\
 (1-O_B(R^{-\delta_B}))(H_2+W_U),
\]
with \(\delta_B\) decreased if needed. Since
\(\log n=W_{\rm out}+H_2+W_U\), the complement carries at
least \((1/2-O_B(R^{-\delta_B}))\log n\). In particular,
if \(U\) contains all bases with \(e_p>p^B\) and their least
base tends to infinity, at least asymptotically half the log
size lies in odd bases with \(e_p\le p^B\).
