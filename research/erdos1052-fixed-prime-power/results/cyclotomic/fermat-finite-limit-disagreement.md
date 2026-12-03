# Finite Fermat supports disagree with their stabilized forest limits

Fix a repeated odd prime power \(q^e\). Take finite pure Fermat witnesses, with \(a=2^t\) and \(t\to\infty\), and write \(S_t\) for the ordinary prime support. The stabilized ordinary limit \(T\) inherits closure, unique ordinary suppliers, a finite charge budget, and the prescribed rational gain by [uniform tail control](limit-abundance.txt). The binary seed is \(F_t=2^{2^t}+1\), coprime to every other Fermat seed. The fixed core seed is \(q^e+1\).

## Forced disagreement and actual escaping charges

Throughout this section restrict to \(t\ge1\) and to \(q\nmid F_t\) when \(q\ne3\). Distinct Fermat seeds are coprime, so the latter condition omits at most one height. The binary seed is \(2\bmod3\) on this range. If \(q=3\), at least one ordinary binary seed root spends positive 3-charge. Every such root has order \(2^{t+1}\) for 2, so grows with \(t\). The complete finite witness spends exactly \(e\) units of 3-charge, and any fixed finite portion of \(T\) avoids these large roots for sufficiently late \(t\). Hence
\[
 J(T)\le e-1.
\]
If the fixed core closure spends \(j_C\), its binary limit has charge at most \(e-j_C-1\). Moreover every positively charged binary seed root belongs to \(S_t\setminus T\) for sufficiently late \(t\), since \(T\) has only finitely many charged vertices.

If \(q\ne3\), exactly one binary root is \(2\bmod3\) because at least one is and two would both supply the ordinary prime 3. Thus 3 is in every finite support, is a leaf since \(3+1=4\), and its unique finite supplier escapes to infinity with the binary seed roots. Accordingly 3 is isolated in \(T\). If the fixed core closure contains 3, there are no pure Fermat witnesses at all, since the binary supplier and core-side supply would collide.

In either case distinct finite pure Fermat supports are nonnested. Indeed a binary root of a later witness cannot be in an earlier support contained in it. The two Fermat seed products are coprime, the binary root cannot also be a fixed core seed root, and if it were an interior old vertex it would retain its old ordinary supplier, colliding with its new binary seed supply. For \(q=3\), a new charged binary root then overfills the unchanged charge budget \(e\). For \(q\ne3\), the new supplier of ordinary 3 would duplicate the old one.

More generally, any legal stabilized forest can contain entire supports of at most \(e\) pure Fermat witnesses with distinct \(t\) for \(q=3\), and at most one for \(q\ne3\). In the first case these whole supports would require distinct charged roots in \(T\); in the second they would require distinct suppliers of 3. This does not presume that the supports contained in \(T\) are nested.

## A sharper obstruction for an embedded prime binary seed

Suppose \(F_t\) is itself prime, write \(X=2^a\), and suppose its root \(r=X+1\) belongs to \(T\). This forces the entire finite ordinary support into \(T\): it consists of the fixed core closure and the finite full descendant subtree of \(r\), and those downward closures are identical in the limit. For all sufficiently late embedded witnesses, their cut includes every charged vertex of \(T\). Write \(G\) for the product of the gains of omitted ordinary vertices. The exact fixed-core balance gives
\[
 G=1+1/X.
\]
Every omitted vertex has label greater than \(X\), since its own gain is a factor of the strictly larger tail product. The core terminal roots remain terminal in \(T\) by stabilization. Every omitted ordinary vertex is therefore on an upward path starting at the first future supplier of \(r\), if any, or at an omitted ordinary leaf. To see the cover, follow a descending chain until reaching a leaf or an old vertex. In the latter case its supplier across the cut belongs to an old terminal, and only \(r\) can be such an open terminal.

The first supplier of \(r\), if it exists, has multiplier at least 4 relative to \(r\): it is uncharged, a mixed step has multiplier at least 6, and the pure multiplier 2 gives the composite \(2r-1=2^{a+1}+1\), divisible by 3 since \(a\) is even. The log-gain along its upward path is therefore at most \(2/(4r-2)<1/(2X)\). If the omitted ordinary leaves do not include \(2^{a+1}-1\), their Mersenne exponents, which are distinct odd primes, are at least \(a+3\). Their combined log-gain is at most
\[
 \sum_{\substack{k\ge a+3\\k\ {\rm odd}}}\frac{2}{2^k-2}
 =(1/3+o(1))X^{-1}.
\]
Thus \(\log G\le(5/6+o(1))/X\), contradicting \(\log(1+1/X)=(1+o(1))/X\). An embedded full Fermat prime therefore forces the omitted Mersenne prime \(2^{a+1}-1\), and consequently \(a+1=2^t+1\) prime and \(t\) a power of 2. In core \(3^{11}\) the [odd-exponent transfer](fermat-exact-seed-transport.md#ordered-prime-refinement-for-core-311) also forces \(a-1=2^t-1\) prime, hence \(t\) prime. These two conditions exclude a late embedded full seed in that core. The first section gives an even more general support disagreement result without the full-seed assumption.

## The first omitted frontier above an embedded witness

Assume a finite support at exponent \(a\) lies in \(T\), contains all charged vertices of \(T\), and every binary seed root acquires an ordinary supplier in \(T\). Let \(u_1,\ldots,u_m\) be their distinct first suppliers outside the cut. The fixed core roots do not enter this frontier. The ordinary child sets at these vertices are disjoint, and the binary terminal product is \(F_t=X+1\). Thus
\[
 \prod_{i=1}^{m}(u_i+1)=D(X+1),
\]
where \(D\) is the dyadic contribution of their shifts times the product of additional ordinary child labels. The tail has gain \(1+1/X\) and includes each \(u_i\), giving \(\prod_i u_i\ge DX\). For positive \(x_i=u_i+1\), the function \(\log(e^y-1)\) is concave in \(y=\log x_i>0\). Hence
\[
 \prod_i u_i\le \bigl((D(X+1))^{1/m}-1\bigr)^m.
\]
For \(m\ge2\) it follows that
\[
 D\ge\bigl((X+1)^{1/m}-X^{1/m}\bigr)^{-m}>m^m X^{m-1}.
\]
In particular a frontier split into two suppliers with only cut-root children requires the sum of those two shift valuations to be at least \(a+3\), irrespective of the depth of the subsequent forest.

## A discrepancy gap for partial embeddings

The full-support obstruction does not quantify the first disagreement, but there is a uniform finite rational separation. For a finite witness and its stabilized limit let \(Z\) be the differing primes up to \(Y\), assume \(Z\ne\varnothing\), and put \(M_Z=\prod_{p\in Z}(p+1)\). The ratio of their low gains differs from 1. In fact the largest disagreeing prime divides the denominator on its own side, and cannot be cancelled by any smaller ordinary numerator \(p+1\). The numerator and denominator of that ratio are bounded by \(M_Z\), so its absolute log is at least \(1/M_Z\). Exact total gain and the uniform reciprocal tail bound give
\[
 \frac1{M_Z}\le \log(1+2^{-a})+
     O_e\!\left(\frac{\log Y}{Y}\right).
\]
Thus \(M_Z\gg_e Y/\log Y\) at \(Y\le2^a\): a nontrivial early discrepancy whose product is too small cannot remain uncompensated until that cutoff. This comparison uses actual finite witnesses and the actual rational limit, without approximating either support by a finite-shape grammar.

## Elementary complete cuts for four small pure Fermat branches

The same lost terminal gains can be deleted in the finite witnesses, giving explicit bounds without taking a limit. Let \(w=e-j_C\) be the charge spent by the binary forest after the fixed core closure. In the following four cases \(q\) does not divide \(F_t\) for \(t\ge1\). For \(q=181\) this follows because the required power-of-two order \(2^{t+1}\) divides \(180\) only for \(t\le1\), and the first two Fermat numbers are too small. Binary cancellation gives its exact gain \(R/(1+2^{-a})\), where \(R=q^w/2^{\lfloor\log_2q^w\rfloor}\). The indicated lane is the unique dyadic scaling in \((1,2)\) for these \(q,w,a\).

For \(q=3\), delete one positively charged binary root. The remaining set is downward closed and has charge at most \(w-1\). For \(q=181\), delete the unique supplier of ordinary 3, making 3 isolated. In each case the deleted prime is at least \(2^{t+2}+1\) for \(t\ge2\). Indeed its order is \(2^{t+1}\), which makes it \(1\pmod8\), and quadratic reciprocity for 2 then places the order in half the multiplicative group. The resulting gain therefore exceeds or equals
\[
 \frac R{(1+2^{-2^t})(1+1/(2^{t+2}+1))}.
\]

The following bounds use a cover by upward supplier paths from neutral leaves and from charged vertices. Stop each path before its next charged vertex, which is covered from its own start. Merges may be counted repeatedly because the factors are all greater than one. A path from \(p\) has gain at most \((p+1)/(p-1)\) by comparison with the doubling path. For a charged start when \(q=3\), its first uncharged unary supplier has multiplier at least 4, since the supplier is \(1\bmod3\) and its child is \(2\bmod3\), forcing even shift valuation. A mixed supplier has multiplier at least 10. Its path gain is therefore at most \(2(p+1)/(2p-1)\).

- For \(3^2\), the core closure is \(\{5\}\), spending one charge, so \(w=1\) and no charged vertices remain after the deletion. The Mersenne-leaf upper bound is \((4/3)(16/15)(189/185)=1344/925\), below the lower bound at \(t=4\), \(1064960/720907\).
- For \(3^3\) and \(3^4\), the core closures are \(\{7\}\) and \(\{41,7\}\), with charges zero and one. Both have \(w=3\). The two smallest possible charged starts are 5 and 11, of combined cap \((4/3)(8/7)=32/21\). Ordinary 7 is unavailable, so the neutral leaves have odd exponents at least 5. Their path factors have product at most \(45/41\), since the sum of their increments is at most \(\sum_{k\ge5,\ k\ {\rm odd}}2/(2^k-2)\le4/45\). Thus the total cap is \(480/287\), below the lower bound at \(t=5\), \(467480346624/279172874305\).
- For \(181^2\), the core closure is \(\{16381,8191\}\), spending no charge. The isolated 3 gives its factor \(4/3\). All charged starts have \(p+1\ge2\cdot181\), so at most two such paths have combined cap \((181/180)^2\). The remaining neutral leaves again have cap \((4/3)(16/15)(189/185)\). The total cap \(3669232/1873125\) is below the lower bound at \(t=4\), \(4258930/2162721\).

For the common neutral bound, the factors at exponents 3 and 5 are \(4/3\) and \(16/15\), and \(\sum_{k\ge7,\ k\ {\rm odd}}2/(2^k-2)\le4/189\). In both tail estimates the product of factors \(1+x_i\) is at most \(1/(1-\sum_i x_i)\). All the lower bounds increase with \(t\), so these comparisons exclude every greater height.

The small heights use the Fermat seeds \(3,5,17,257,65537\). For \(3^2\), height 0 is the witness \(90\), height 1 duplicates core prime 5, and heights 2 and 3 each spend two binary charges instead of one. For \(3^3,3^4\), heights 0 through 3 spend at most two binary charges instead of three. At height 4 the chain \(65537\to331\to83\to7\) supplies the reserved core prime 7 again. For \(181^2\), heights 0 and 1 supply no 181, height 2 supplies ordinary 3 twice in the shift \(17+1=18\), and height 3 duplicates 3 via \(257+1=2\cdot3\cdot43\) and \(43\to11\to3\). Thus no further pure Fermat cases remain for these four cores.

### The core \(11^2\)

Here the fixed core closure is \(\{61,31\}\), spending no 11-charge. The binary gain lane is \(R=121/64\): 11 does not divide any Fermat seed (its multiplicative group has order 10), and the binary charge is 2. Delete the binary supplier of ordinary 3. This makes 3 isolated. In the remaining binary forest 5 is absent, as it would supply 3; no ordinary \(p\equiv4\pmod5\) can be present either, since it would supply 5.

Every remaining 11-charged vertex is \(1\bmod3\), because 3 is isolated, and \(10\bmod11\), so its label is \(10\bmod33\). The first possible odd prime is 43. The next candidate 109 is \(4\bmod5\) and forbidden, and 175 is composite, so any other one is at least 241. A first uncharged unary ancestor of 43 has odd gap by reduction modulo 3. Because 43 is \(3\bmod5\), a gap \(1\bmod4\) would make its successor \(0\bmod5\). Thus the first uncharged unary ancestor multiplier is at least 8. A mixed ancestor multiplier is at least 14, because 3 is isolated and 5 is absent. This gives charge-start path cap \((44/43)(1+2/(8\cdot43-2))=176/171\) at 43 and cap \(121/120\) at any other charged start. If 43 is absent, the same combined bound still holds because \(121/120<176/171\). The neutral cap outside isolated 3 is at most \((4/3)(189/185)=252/185\), since ordinary 31 belongs to the core. Including the isolated 3, the total cap is \(298144/158175\), strictly below
\[
 \frac{121/64}{(1+2^{-128})(1+1/513)}
\]
at height 7. The lower bound increases thereafter.

At heights 0 and 1 the seeds spend no 11. Height 2 duplicates ordinary 3 and height 3 spends only one 11 via \(257\to43\). Height 4 duplicates 3 immediately because \(9\mid65537+1\). At height 5, the prime \(641\mid 2^{32}+1\) requires \(107\mid641+1\), and \(9\mid107+1\). At height 6, the prime \(67280421310721\mid2^{64}+1\) is \(-1\pmod9\), again demanding two copies of ordinary 3. For the last primality assertion, Pocklington's criterion uses the factor \(5\cdot2998279>\sqrt{67280421310721}\) of one less than the label, and base 3 for both prime factors. The factor \(2998279\) is prime by trial division through its square root, \(3^{67280421310720}\equiv1\pmod{67280421310721}\), and for each \(d=5,2998279\) the integer \(3^{67280421310720/d}-1\) is coprime to \(67280421310721\). These comparisons close the full pure Fermat branch for \(11^2\) by finite support bounds.

## The charge and isolation arguments apply at distinct 2-adic heights

The support disagreement, lost charge, and isolated 3 arguments also hold for binary exponents \(a=2^t m\) with \(m\) odd and \(t\to\infty\), without assuming \(m=1\). If an odd prime \(p\mid2^a+1\), its order for 2 divides \(2a\) and not \(a\), so its 2-adic valuation is exactly \(t+1\). Thus the binary seed prime sets at two different heights are disjoint, and the repeated prime \(q\) can occur at at most one height. When \(t\ge2\), the same order and the quadratic character of 2 give \(p\ge2^{t+2}+1\). The binary seed is still \(2\bmod3\). All the supplier and charge arguments in the first section follow unchanged at these distinct heights.

Likewise the large-height cutoffs in the small-core applications apply to every odd part \(m\) at the indicated heights. The exact binary gain is \(R/(1+2^{-a})\), the deleted seed supplier still has size at least \(2^{t+2}+1\), and \(a\ge2^t\) makes the same numerical lower bound valid. Thus these arguments exclude every \(a\) with \(v_2(a)\ge4\) for \(3^2\) and \(181^2\), \(v_2(a)\ge5\) for \(3^3\) and \(3^4\), and \(v_2(a)\ge7\) for \(11^2\). The explicit small-height enumeration above concerns the pure powers only.
