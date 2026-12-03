# Intersection cuts bridge finite Fermat supports to their limit

Fix a repeated odd prime power \(q^e\) and a sequence of finite witnesses with binary exponent \(a=2^t\to\infty\), avoiding the at most one height at which \(q\) divides the binary seed \(2^a+1\). Let \(S_a\) be the ordinary support and let \(T\) be its stabilized ordinary limit. Put \(F_a=S_a\cap T\) and \(E_a=S_a\setminus T\). The fixed core closure is contained in \(F_a\). Each \(F_a\) is downward closed in both forests. Although the \(S_a\) are nonnested, a subsequence of \(F_a\) is nested and cofinal in \(T\): every finite subset of \(T\) is contained in all sufficiently late witnesses, so choose the next intersection to contain the previous intersection and the next prescribed finite subset of \(T\).

Within the finite witness, \(E=E_a\) is upward closed and its roots are binary seed roots. Write \(Q\) for the product of binary seed roots that belong to \(F=F_a\), and \(C\) for the product of ordinary child labels of \(E\) that belong to \(F\), each counted once. Let \(B,J\) be the total binary span and repeated \(q\)-charge of \(E\). Put \(s=a-B\), \(H=Qq^J C\), and let \(R\) be the exact limiting ordinary gain. For sufficiently late cuts \(s>0\). Cancelling shifts over the exclusive vertices gives the exact identity
\[
 \frac{R}{\rho(F)}=(1+2^{-a})\rho(E)=\frac{Qq^J C}{2^{a-B}}=1+\frac{d}{2^s},
 \qquad d=H-2^s>0.
\]
Indeed the root product of \(E\) is \((2^a+1)/Q\) and \(\rho(E)=2^B q^J C Q/(2^a+1)\). The complete finite witness has ordinary gain \(R/(1+2^{-a})\). This normalizes the intersection defect without the fixed core root product.

## An exact bounded-defect criterion at the bottom of the disagreement

Let \(\mathcal L\) be the bottommost vertices of \(E\), those with no exclusive child. For \(x\in\mathcal L\), write \(x+1=2^{b_x}q^{j_x} U_x\), where \(U_x\) is the product of its common ordinary children. Put \(L=\sum_{x\in\mathcal L}1/(x+1)\). Then
\[
 \frac{H}{4}(2^{-a}+L)\le d\le H(2^{-a}+4L).
\]
For the lower bound use \(\log(1+1/x)\ge 1/(x+1)\) and \(\log(1+2^{-a})\ge2^{-a-1}\). For the upper bound cover \(E\) by the unique upward paths from \(\mathcal L\). Each such path has log gain at most \(2/(x-1)\le4/(x+1)\). The exact ratio has the form \(d/H=1-\exp(-z)\) for \(z=\log((1+2^{-a})\rho(E))\in(0,\log2)\), so \(z/2\le d/H\le z\).

In particular \(H2^{-a}\le2\). Therefore bounded defects are equivalent, up to constants depending on the fixed core, to
\[
 \sum_{x\in\mathcal L} Q(C/U_x)2^{-b_x}=O(1).
\]
This condition uses the first exclusive labels and their actual child sets. It is insensitive to the number or heights of upper exclusive vertices. All of these statements hold without a bound on the number of bottommost vertices.

For \(m=|\mathcal L|\ge1\), put \(U=C/\prod_{x\in\mathcal L}U_x\), the product of common children attached above the bottommost vertices. Distinct bottom vertices have disjoint common children by uniqueness of suppliers. Arithmetic--geometric mean on the preceding sum gives
\[
 2^B\ge (m/(4d))^m Q^m C^{m-1} U.
\]
As \(H>2^{a-B}\), this yields
\[
 s=a-B\le a/m-\log_2(m/(4d))
      +\frac{m-1}{m}J\log_2 q-\frac{\log_2(QU)}{m}.
\]
Thus a bounded-defect intersection with \(m\) bottom starts has common span at most \(a/m-\log_2m+O(1)\). Separately, the product of the bottommost labels divides no prescribed factor, but is bounded by the product of exclusive seed roots: every ordinary parent is at least the product of any subset of its children, so induct through the exclusive forest. In particular \(m\log_2(\min\mathcal L)\le a+1\). If the first finite-only label has logarithm \(s-o(s)\) or greater and \(\log m=o(s)\), the defect itself is at most \(2^{o(s)}\). These intersection cuts can then be used in the [growing-defect spacing theorem](limiting-forest-growing-defect-spacing.md).

## One exclusive path with bounded delayed children

Suppose \(E\) has only one bottommost vertex, so it is one upward path. Let \(C_1\) be the common child product at its bottom and \(U=C/C_1\) the product of all delayed common attachments. Write \(b_i,j_i\) for the successive binary and repeated valuations, \(B_i,J_i\) for their prefix sums, and \(U_{>i}\) for the delayed common child product strictly above vertex \(i\). Exact affine iteration gives the final label
\[
 r=2^B q^J C-A,\qquad
 \frac A{2^B}=\sum_i 2^{-B_i}q^{J-J_i}U_{>i}.
\]
Since \((2^a+1)=Qr\), the defect is exactly \((QA+1)/2^B\). The first term and the geometric tail of the displayed sum give
\[
 Q q^{J-j_1}U 2^{-b_1}\ <\ d\ <\ 2Q q^{J-j_1}U 2^{-b_1}+2^{-B}.
\]
In particular bounded \(Q,U\) force bounded \(d\) and bounded \(b_1\). For distinct Fermat heights a bounded \(Q\) is eventually 1 because all ordinary seed roots grow. In that case the actual exclusive root is the full Fermat prime. The total exclusive span \(B\) is also bounded if \(U\) is bounded. Apply the [exact Fermat quotient walk](exact-seed-denominator-walk.md) from the Fermat prime down to the bottom exclusive vertex, stopping before opening its common children. The odd denominator along that truncated path uses only \(U\) and \(q^J\). Stationary stretches cost less than \(3O^2\) at denominator \(O\); nonstationary changes increase this denominator geometrically and have bounded outgoing valuations. This bounds all binary valuations above the bottom. Its own valuation \(b_1\) was bounded separately, so no bound on \(C_1\) is needed. We obtain cofinal nested bounded-defect intersections with \(s=a-O(1)\).

Every bounded common child attached to the exclusive forest must eventually be a permanent terminal of \(T\). If it had a fixed supplier in \(T\), stabilization would place that supplier in both supports, preventing a different exclusive supplier in any finite witness. This observation applies to delayed and bottom attachments alike.

## Isolated ordinary 3 cannot be the only delayed child on a nontrivial exclusive path

Suppose \(q\ne3\), all actual \(q\)-charges are shared (\(J=0\)), \(Q=1\), and the only possible delayed common child is 3. In a pure Fermat witness the unique supplier of ordinary 3 is a binary seed root. Hence in a nontrivial exclusive path the final vertex is its supplier and attaches 3, with binary valuation 1. This gives \(U=3\) and \(A=6A_{\rm prev}+1\), where \(A_{\rm prev}\) is the affine loss through the preceding segment and has distinct dyadic suffix exponents. The bounds above give \(1\le d\le3\). Also \(d\) is odd and \(3\nmid d\) because \(3\mid C\). Thus \(d=1\), and
\[
 A_{\rm prev}=(2^{B-1}-1)/3.
\]
This integer has alternating binary bits, forcing every shift in the preceding segment to equal 2. But every vertex there and every ordinary child of those vertices is \(1\bmod3\) because 3 has its unique supplier at the final vertex. Neutrality therefore forces all preceding valuations to be odd. This contradiction shows that the only possible exclusive path in this case is the singleton whole Fermat prime. Its intersection cut has exactly \(s=a-1\) and \(d=1\). Since ordinary 3 is terminal in the limit, all other labels of that cut are \(1\bmod3\); as \(Q=1,J=0\), the normalized terminal product \(2^{a-1}+1\) divided by 3 is \(1\bmod3\). Thus \(a-1\equiv1\pmod6\), requiring odd \(t\).

## Permanent factors on repeated bridge data

Suppose the bridge produces bounded \(B,d\). Pass to a subsequence where they are fixed. Every fixed permanent terminal \(p\) of \(T\) outside the core roots eventually divides \(H=2^{2^t-B}+d\), because it is a common binary root or a boundary child in the finite support. Therefore \(2^{2^t}\equiv D_*= -2^B d\pmod p\). For any pair of cut heights with difference \(j\), the common divisor of their two normalized terminal products divides
\[
 d\bigl((2^B d)^{2^j-1}+1\bigr),
\]
by substituting \(2^{2^t-B}\equiv-d\) in the later product. Also the order of \(D_*\) modulo a permanent root divides \(2^j-1\) for all sufficiently late pairs. Thus it is odd. If the gcd of all sufficiently late height differences stabilizes at \(g\), every such permanent root divides \(D_*^{2^g-1}-1\). This includes any sequence with a fixed recurring height difference. In particular, if this eventual gcd is 1, all these permanent roots divide \(2^Bd+1\).

## Variable repeated structures and bi-closed intersections

There is a version that does not require the repeated factorization outside a fixed stable list to have bounded length or fixed prime support. Suppose each finite witness contains a fixed finite collection \(K\) of stable repeated odd prime powers, and let \(C_i\) be the remaining repeated powers in witness \(i\). Let \(S_i\) denote its ordinary simple primes. Assume simple membership stabilizes on the odd primes and the resulting ordinary forest \(T\) has the prescribed rational gain \(R=2/\rho(K)=\alpha/\beta\). This equality is a hypothesis; it does not follow from pointwise membership if other gain can escape. Distinct simple labels have unique ordinary suppliers in each forest.

Let \(F_i\) be the largest subset of \(S_i\cap T\) downward closed in both ordinary graphs. Equivalently, remove a label if an ordinary descendant on either side is absent from the intersection, iterating this rule. This is finite and cofinal in \(T\). In fact every fixed finite downward cut of \(T\) lies in \(F_i\) eventually: ordinary classification of the finitely many prime factors of its shifts stabilizes. One may again select nested intersections. The two ordinary graphs restricted to \(F_i\) are identical, since their edges between shared simple labels are determined by exact divisibility. Put \(E_i=S_i\setminus F_i\), an upward-closed simple complement on the finite side. Let \(P_i\) be the ordinary terminal product of \(F_i\) and \(W_i\) its numerator from exact shift cancellation. With \(d_i=\alpha P_i-\beta W_i\), the exact full balance gives
\[
 \frac{R}{\rho(F_i)}=(1+2^{-a_i})\rho(E_i)\rho(C_i),\qquad
 \frac{d_i}{\alpha P_i}=1-\bigl((1+2^{-a_i})\rho(E_i)\rho(C_i)\bigr)^{-1}.
\]
All gains on the right are genuine gains of the corresponding disjoint full labels. Covering the finite exclusive simple forest by its bottommost upward paths gives, with absolute implied constants,
\[
 d_i\asymp \alpha P_i\left(2^{-a_i}+\sum_{x\text{ bottommost in }E_i}\frac1x
                             +\sum_{p^e\in C_i}\frac1{p^e}\right).
\]
The proof is the same log-gain estimate as above. Each bottom label is included once in the lower bound. Every exclusive simple label lies on a path starting at a bottom label, and the total log gain along that path is \(O(1/x)\). For repeated labels use \(\log(1+p^{-e})\asymp p^{-e}\). The total log ratio is at most \(\log2\), so conversion to the relative defect preserves absolute constants.

In particular bounded defects force every escaping repeated power and every finite-only simple label to have size \(\gg P_i\). At most a bounded number of bottom simple labels or repeated powers can lie within any fixed multiple of \(P_i\). The same is true of all finite-only simple labels since their upward growth is at least dyadic and the number of such bottom labels is bounded. Conversely if all escaping repeated powers are at least \(M\), their total contribution is at most \(O(P_i/\sqrt M)\) without any assumption on their count: sum \(\min(M^{-1},p^{-2})\) over their distinct prime bases and split at \(p=\sqrt M\). The exact sum is available when some escaping powers have intermediate heights.

The first-disagreement lower bound also holds from any chosen finite downward cut \(F\subset T\), once it stabilizes inside a finite witness and its ordinary child classification agrees on both sides. If \(d=\alpha P-\beta W\) is its exact target defect, every later ordinary label of \(T\) above that cut, every finite simple label outside it, and every escaping repeated label has size at least \(\beta W/d\). The same holds for \(2^{a_i}\). This follows by comparing each positive gain factor to the fixed remaining ratio \(R/\rho(F)=1+d/(\beta W)\). In particular the finite and limit numerical supports agree below that threshold, regardless of how their higher parts differ.

## Exact exclusive paths for the repeated prime 3 with no delayed ordinary attachment

Suppose \(q=3\), \(Q=1\), and the exclusive part is one path with \(U=1\). Thus every common ordinary child joins at the bottom, and all odd output above it goes to the repeated prime 3 or to the preceding exclusive vertex. At sufficiently large heights the exclusive path has at most three vertices. In all three cases it gives \(d=1\), with \(B\) respectively 1, 3, or 5.

The top is the Fermat prime \(r=2^a+1\). If it has an exclusive predecessor, that predecessor must be
\[
 x=(2^n+1)/3^j,\qquad n=a-1=2^t-1,\qquad j=v_3(2^n+1).
\]
For large \(t\), primality of \(x\) forces \(n\) prime and \(j=1\). In fact a Mersenne number \(2^t-1\), \(t\ge3\), cannot equal \(p^h\) for an odd prime \(p\) and \(h>1\). For even \(h\), \(p^h+1\equiv2\pmod8\) contradicts \(2^t\equiv0\pmod8\). For odd \(h>1\), the quotient \((p^h+1)/(p+1)\) is an odd integer greater than one, impossible when \(p^h+1=2^t\). If this Mersenne number is composite, it has an odd prime divisor \(\ell\ne3\). Then \(2^\ell+1\) has a non-3 prime factor. Its complementary divisor \((2^n+1)/(2^\ell+1)\) exceeds \(2^{n-\ell-1}>n\), while its 3-part is at most \(3^{v_3(n)}\le n\) by lifting the exponent. That gives a second non-3 factor counted with multiplicity, excluding a prime \(x\). For prime \(n>3\), lifting gives \(j=1\), and primality of \(n\) forces \(t\) prime.

The label \(x=(2^n+1)/3\) has shift of binary valuation 2 and no 3-charge, because \(n-2\equiv2\pmod3\) for odd \(t\). Thus its exclusive predecessor, if present, must be \(y=(2^{n-2}+1)/3\). This requires \(n-2\) prime by the same factor-and-quotient argument, now using \(3\nmid n-2\). The shift from \(y\) has binary valuation 2 and 3-charge \(v_3(n-4)>0\). A further exclusive predecessor would have to be the prime
\[
 (2^{n-4}+1)/3^{1+v_3(n-4)}.
\]
Here \(m=n-4\) is a large odd multiple of 3. If \(m\) has any prime divisor \(\ell\ne3\), the factor-and-quotient argument at \(\ell\) excludes primality. If \(m=3^k\) with \(k\ge3\), apply it instead at \(9\): \(2^9+1\) has the factor 19, and the quotient exceeds \(m\) while its 3-part is at most \(m\). The smaller pure powers are bounded exceptions. This rules out a fourth exclusive vertex.

With one exclusive label the affine loss is 1 and \(B=1\). With two the top multiplier is 6, giving loss 7 and \(B=3\). With three the two top multipliers are 6 and 4, giving loss 31 and \(B=5\). In each case \(d=(A+1)/2^B=1\). The three-label case has total missing charge \(J=1+v_3(n-4)\), whereas the two-label case has only the one top charge. In all cases the nested intersection cut is exactly minimal, even though the complete original finite supports need not be nested.
