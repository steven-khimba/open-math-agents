# Exact dyadic gaps in a supplier cut

Use the [pruned supplier cuts](erdos1052-compressed-suppliers.md#deleting-suppliers-from-a-strongly-connected-component) in the repeated-origin graph. Fix the current set of origins and keep the simple ancestry of the selected internal suppliers. Let \(P\) be the odd external input product after accounting for any transfers removed earlier, and let \(A\) be the abundance of the retained rows. Then \(K=PA\) is an integer. It is divisible by \(2^c\), where \(c\) is the dyadic cost of those rows. The exact gap \(\delta=K-P\) is a positive integer. Its value need not equal the least positive residue of \(-P\) modulo \(2^c\).

## Large retained cost forces a large exact gap

Suppose the repeated support \(R\) is fixed. Then \(P\) is
supported on \(R\), and \(\delta\) is odd because \(K\)
is even. Put \(H=1+\log\delta\). Applying
[Yu's Theorem 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3)
to \(P/(-\delta)-1\) at the prime 2 gives
\[
 c\ll_R H\left(1+\log^+\frac{1+\log P}{H}\right).
\]
Its valuation is \(v_2(K)=c\), by cancellation of odd
factors only. Place the base \(-\delta\) last with
coefficient \(-1\), preceded by the fixed odd prime
bases and their exponents \(O_R(1+\log P)\). All bases
are 2-adic units in the fixed field \(\mathbb Q(\zeta_3)\),
unramified at 2. Choose Yu's free parameter proportional
to \(\min(1,H/(1+\log P))\), as in the
[supplier valuation bound](erdos1052-odd-trunk.md#a-supplier-cannot-carry-almost-the-whole-origin-size).

Consequently, if \(c\ge\theta\log P\) for fixed \(\theta>0\),
then \(\delta\ge P^\epsilon\) for some \(\epsilon>0\)
depending only on \(R,\theta\), for large \(P\).
In a nested cut with \(k\) supplier chains this gives
\(\log A\ge\delta/(P+\delta)\ge P^{\epsilon-1}/2\)
since \(A<2\). The smallest current supplier is therefore
at most \(1+4kP^{1-\epsilon}\) by the chain abundance
bound. If deleting it leaves the component unchanged,
then \(\log P'\le(2-\epsilon)\log P+O(\log(2k))\).
The result concerns steps where the retained cost is
a positive fraction of the incoming log weight.

## Removing a simple leaf

Suppose a simple terminal \(v\) of the retained forest is removed, with its total selected internal transfer \(B>1\). Assume the origin set stays the same and all the other retained rows stay in the forest. Put \(C=(v+1)/B\), an even integer. After the deletion, the new input product is \(P'=PB\) and the new abundance is \(A'=A/(1+1/v)\). Writing \(K'=P'A'\) and \(\delta'=K'-P'\) gives
\[
 K'=\frac{Kv}{C},\qquad
 C(B\delta-\delta')=P+\delta.
 \tag{1}
\]
In particular, for \(g=\gcd(P,B)\),
\[
 g\mid C\delta'+\delta.
 \tag{2}
\]
The expression on the right is positive. If \(g>\delta\), equations (1) and (2) give
\[
 (g-\delta)(B\delta-\delta')\le(P+\delta)\delta'.
\]

Suppose \(\delta,\delta'\le D\) for some \(D\ge1\). If \(B\mid P\), then (1) and (2) give \(B\le2D+2\sqrt{D(P+D)}\). Indeed, either \(B\le2D\) or both \(B-\delta\) and \(B\delta-\delta'\) are at least \(B/2\). If \(P\mid B\) and \(P>2D\), the same inequality gives \(B=O(D)\). When \(P\le2D\), (1) gives \(B\le P+2D=O(D)\). In particular when \(P,B\) are powers of the same prime, bounded exact gaps give a square-root bound on the new transfer. The resulting growth estimate is
\[
 \log P'\le\tfrac32\log P+O(1+\log D).
\]

For consecutive unit gaps, (1) reduces to \(C(B-1)=P+1\). If \(B\mid P\), then \(C\ge B-1\) and hence \(B\le1+\sqrt{P+1}\). If \(P\mid B\), then \(C\ge P-1\) and \(B-1\le(P+1)/(P-1)\). The latter case forces \(P=B=3\) for odd \(P,B>1\), realised by the leaf \(5\) at the repeated origin \(9\) in the unitary perfect number \(90\).

## Removing a whole path

When the removed leaf was the sole reason to retain some of its simple ancestors, pruning removes a path \(v_0,\ldots,v_{m-1}\), where \(v_0=v\) and \(v_{m-1}=V\) is its highest removed ancestor. Assume again that the origin set stays the same and that no other selected transfer is removed. There can be no retained branch off this removed path. Absorb unretained children and other unselected successor factors into coefficients \(C_j\), so
\[
 v_0+1=C_0 B,\qquad v_j+1=C_jv_{j-1}\quad(1\le j<m).
\]
Every \(C_j\) is an even positive integer. Set \(C=\prod_{j=0}^{m-1}C_j\) and write \(V=CB-S\). The offset is \(S=1\) for one row, and otherwise
\[
 S=1+C_{m-1}+C_{m-1}C_{m-2}+\cdots+C_{m-1}\cdots C_1.
\]
In particular \(0<S<C\). The removed abundance telescopes to \(CB/V\). Thus \(P'=PB\), \(K'=KV/C\), and the gap identity becomes
\[
 C(B\delta-\delta')=S(P+\delta),\qquad g\mid C\delta'+S\delta.
 \tag{3}
\]
When \(S\) is small, this gives the same kind of restriction as (1). For \(\delta,\delta'\le D\), uniformly in \(P,B,S\),
\[
 B\gcd(P,B)\le4DS(P+D).
 \tag{4}
\]
If both \(B,g>2DS\), then \(C\ge(g-S\delta)/\delta'\ge g/(2\delta')\) by the divisibility in (3), and \(B\delta-\delta'\ge B\delta/2\). Substitution into (3) proves (4). If \(B\le2DS\), use \(g\le P\). If \(g\le2DS\), use \(B\le P+2D\), which follows from \(S<C\) in (3).

Thus in general the log weight of the deleted transfer that exceeds the old input valuation at its receiving primes satisfies
\[
 \sum_q\bigl(v_q(B)-v_q(P)\bigr)_+\log q
 =\log\frac{B}{\gcd(P,B)}
 \ge 2\log B-\log\bigl(4DS(P+D)\bigr).
\]
In particular, a transfer much larger than \(\sqrt{DS(P+D)}\) with small exact gaps must outrun the old input at some receiving prime. When \(P,B\) are powers of the same prime, (4) gives \(B\ll DS+\sqrt{DS(P+D)}\). In the case \(P\mid B\), use (4) if \(P\ge D\), and the bound \(B\le P+2D\) otherwise.

Only the multipliers above \(v_0\) enter the offset \(S\). If these are powers of two, and \(c_{\mathrm{path}}\) is the dyadic cost of the removed path, then \(S\le2^{c_{\mathrm{path}}}\). More generally, unselected odd factors at those ancestors can enlarge \(S\). For same-prime \(P,B\), if \(S\le P\) and the exact gaps are bounded, the transition estimate gives
\[
 \log P'\le\tfrac32\log P+\tfrac12\log S+O(1+\log D).
\]
Successive paths with power-of-two multipliers above their terminal use disjoint dyadic costs. In a component whose initial input and cost are \(P_0\) and \(c_0\), there is always a retained origin. Hence \(c_{\mathrm{path}}\le c_0-1\) and \(S\le2^{c_0-1}<P_0\le P\), using the initial inequality \(2^{c_0}<2P_0\). If the same-prime and gap conditions persist for \(k\) deletions, iteration gives \(\log P_k\ll (3/2)^k(1+\log P_0+c_0+\log D)\). The hypotheses constrain actual integer gaps, path offsets and incoming valuations. Dyadic alignment of the minimal residue alone does not impose them.
