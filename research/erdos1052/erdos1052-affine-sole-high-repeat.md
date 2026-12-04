# A sole repeated high row requires exponent at least eight

Use the [normalised odd-index budget](erdos1052-odd-index-normalised-budget.md) and [affine return bridge](erdos1052-affine-return-bridge.md). Consider a non-descent \(\gamma=1\) affine return with fixed \(\eta>0\) and \(Q\le g^{2-\eta}\), for sufficiently large \(g\). Write \(p=I\), so \(p\) is the high prime that receives the single low-to-high valuation, and
\[
 p-1=T(D-1),\qquad T=2^d\ge2.
\]
Assume there are at least two high seed valuation units, and that \(p\) is the only repeated high base, with row \(p^e\). Then \(e\ge8\) and either \(e\equiv0\pmod8\) or \(e\equiv1\pmod4\). The hypothesis about seed units holds in the full high cut for \(a=2u\ell^j\) with \(u\) odd, by the two nontrivial new signed seed factors. It is not assumed to be automatic for a single-sign cut.

## Roots and low exits

Each simple high row has unique incoming valuation. Since the only low-to-high payment goes to \(p\), the simple high rows form disjoint trees rooted at simple binary seed primes or simple odd prime divisors of \(p^e+1\). Following simple suppliers upwards strictly increases the primes, so it ends at one of these two origins. Every simple high row costs exactly one dyadic unit, and its odd successor is nontrivial because its prime is \(1\bmod 4g\). A tree must therefore have a row paying \(p\) or a row making a low payment. There is only one possible low-paying row (the bridge), so at most one tree can make a low payment.

Call the second group of trees the \(p\)-forest. If its roots have product \(R\), then \(p^e+1=2R\) when \(p\) is not the bridge, and \(p^e+1=2DR\) when it is. This uses the fact that every high successor factor of \(p^e\) is simple: it cannot equal \(p\), and there is no other repeated high base. Its multiplicity is therefore exactly one. The total funding of \(p\) outside the \(p\)-forest is at least two units, since at most one high seed unit can lie in a binary-rooted tree that exits low instead of paying \(p\), and there is also the low return. If the bridge is \(p\) or belongs to the \(p\)-forest, every binary-rooted tree must pay \(p\), giving at least three outside units.

In fact if \(p\) is the bridge, every exponent gives descent. Write the full root product of its simple forest as \(F(p)\), where the integer polynomial \(F(Y)\) is built by composing \(2Y^h\prod F_{\rm child}(Y)-1\) at each row, and multiplying the root polynomials. Here \(h\) is the number of copies of \(p\) paid by the row. There is no low payment in this forest, so every multiplier is accounted for. Then \(F(1)=1\), also when the forest is empty. Reducing \(p^e+1=2DF(p)\) modulo \(p-1\) gives \(p-1\mid2(D-1)\). Thus \(T\mid2\), giving \(T=2\) and the [virtual simple-row descent](erdos1052-affine-bridge-polynomial.md) to exponent \(\kappa\). Hence below the bridge is not \(p\).

## Exponents two and three

If \(e=2\), the [square repayment lemma](erdos1052-square-repayment.md) forbids any simple descendant repayment, since \(p\equiv1\pmod4\). Thus the \(p\)-forest has only one root \(q=(p^2+1)/2\) and one low-paying event, with value \(D\). The tree is a unary chain, since every terminal needs a payment. Consequently \(q-1=2^k(D-1)\) for some \(k\ge1\), whereas \(q-1=(p-1)(p+1)/2\). Cancellation gives \(T(p+1)=2^{k+1}\), impossible for \(p\equiv1\pmod4\).

If \(e=3\) and the bridge lies outside the \(p\)-forest, at most one repayment unit lies in that forest, and every root tree requires one. If the bridge lies inside it, there are at least three outside units, so its unique low exit is the only event in the forest. In both cases the nonempty forest has exactly one root, yet \((p^3+1)/2=(p+1)(p^2-p+1)/2\) is composite.

## Exponent four

Write
\[
 G=(p^4-1)/(p-1)=p^3+p^2+p+1,
 \qquad \mathcal P=(G-4)/4=(p-1)(p^2+2p+3)/4,
 \qquad r=v_2(p-1).
\]
Since \(p\equiv1\pmod4\), we have \(v_2(G)=2\), \(v_2(\mathcal P)=r-1\), and \(r\ge d+1\). A payment event is either one returned copy of \(p\) or the unique payment \(D\) to the low rows. There are at most two events in the \(p\)-forest: if the bridge is outside it, at most two \(p\)-events; if inside it, the \(D\)-event and at most one \(p\)-event.

All rows in this forest are ancestors of events. Composing the row equations therefore gives the following exhaustive forms for its root product \(R\). Here \(A,C\ge2\) are powers of two. In the serial case \(B\ge2\) is a power of two, and in the incomparable case \(B\ge1\) is a power of two, with \(B=1\) exactly when the two events lie in separate trees:
\[
\begin{array}{ll}
\text{one event, or two at the same row:}&R=1+A(U-1),\\
\text{two serial events, downstream }U\text{ and upstream }V:&R=1+B\bigl(V[1+A(U-1)]-1\bigr),\\
\text{two incomparable events:}&R=1+B\bigl((1+A(U-1))(1+C(V-1))-1\bigr).
\end{array}
\]
At the same row \(U\) denotes the product of the event values. These formulas follow by iterating the uncharged unary identity \(x-1=2(y-1)\), and using the single product at a branching node if the incomparable events share a root. In all cases \(G=2(R-1)/(p-1)\).

### No low event

For one or two co-located \(p\)-events, the first form would make \(G\) or \(G/(p+1)=p^2+1\) a power of two, which is impossible.

For two serial \(p\)-events, \(G=2B(1+Ap)\). Its valuation forces \(B=2\), and reducing modulo \(p\) gives \(1\equiv4\), impossible at a high prime.

For two incomparable \(p\)-events, \(G=2B[A+C+AC(p-1)]\). Equal valuations of \(A,C\) force the right side to have valuation at least three. Unequal valuations force \(B=1\) and \(\min(A,C)=2\). One root is then \(q=2p-1\). Since \(q\mid p^4+1\), reduction of \(16(p^4+1)\) modulo \(q\) gives \(q\mid17\), which would give \(p=9\).

### A low event

For only the \(D\)-event, the equation \(TG=2A\) makes \(G\) a power of two. If a \(p\)-event is at the same row, we get \(TG=2A(T+p)\), so \(A=2T\) and \(G=4(T+p)\), impossible by size.

For a downstream \(D\)-event and upstream \(p\)-event, \(TG=2B(T+Ap)\). If \(v_2(A)=d\), the right side has valuation at least \(d+3\), too large. If \(v_2(A)>d\), then \(B=2\); if \(v_2(A)<d\), then \(B=2^{d+1-v_2(A)}\le T\). In either remaining case \(2B<p\), since \(T=(p-1)/(D-1)\) and \(D\) grows. But reducing modulo \(p\) requires \(2B\equiv1\), impossible for this positive even integer.

For a downstream \(p\)-event and upstream \(D\)-event, \(TG=2B(1+ATD)\), so \(B=2T\) and \(\mathcal P=ATD=A(p+T-1)\). Its valuation then gives \(A=2^{r-d-1}\le(p-1)/(2T)\), which is too small: \(A(p+T-1)\le p(p-1)/T<\mathcal P\).

For incomparable \(p,D\) events, \(TG=2B[AT+C+AC(p-1)]\). If \(v_2(C)=d+v_2(A)\), the right side has valuation at least \(d+3\). If \(v_2(C)>d+v_2(A)\), we get \(A=2,B=1\), giving the impossible root \(2p-1\mid p^4+1\). Otherwise the valuation forces \(2BC=4T\). Dividing gives \(\mathcal P=AT/C+A(p-1)\). The first term is a power of two of strictly smaller valuation than the second, so it equals \(2^{r-1}\). Hence \(A=(C/T)2^{r-1}\le2^r\le p-1\). This would give \(\mathcal P\le (p-1)^2+(p-1)/2\), less than its actual value for every \(p\ge5\). This closes all exponent-four cases.

## Additional constraints for larger exponents

If the bridge is outside the \(p\)-forest, let \(F(X)\) again be its integer root product polynomial. Then \(F(1)=1\), all nonconstant coefficients are even, and \(2F(X)-X^e-1\) vanishes at both 1 and \(p\). Hence \(p-1\mid2F'(1)-e\), which implies \(4\mid e\). In particular this location allows neither \(e=5,6,7\) nor any larger exponent outside the multiples of four.

If the bridge lies in the \(p\)-forest, give its unique \(D\)-payment the variable \(Y\), and use \(X\) for the returned prime. The root product polynomial \(F(X,Y)\) is linear in \(Y\), and \(2T F(X,1+(X-1)/T)-T X^e-T\) has integer coefficients and roots 1 and \(p\). Hence
\[
 p-1\mid2T F_X(1,1)+2F_Y(1,1)-eT.
\]
Here \(F_Y(1,1)=2^k\), where \(k\) is the number of simple rows from the bridge to its forest root, inclusive. Therefore \(k+1\ge d\).


## Odd exponents and the fifth power

Suppose \(e\) is odd. The bridge cannot lie outside the \(p\)-forest by the preceding derivative obstruction, and cannot be \(p\) itself outside descent. In the remaining case \(r=v_2(p-1)\ge d+1\). Since \(F_X(1,1)\) is even and \(e\) odd, the derivative congruence forces \(k+1=d\). If every \(p\)-event is removed from the bridge tree's formula while retaining its path, its root has value at least
\[
 1+2^k(D-1)=(p+1)/2.
\]
To see the bound directly, discard all side branches by replacing their values by one and all factors \(p^h\) by one. The bridge terminal then gives \(2D-1\), and the unary path gives \(1+2^k(D-1)\). Any actual \(p\)-event in that tree, including below the bridge or in a side branch, makes the inequality strict, since all multipliers and values are positive and an actual simple child exceeds one.

Every other root has a \(p\)-event and is greater than \(p+1\). But the odd integer \((p+1)/2>1\) divides \((p^e+1)/2\), which is the product of the distinct simple roots. Its prime factors must therefore all occur at the bridge root. It follows that the bridge root equals \((p+1)/2\) and is prime, with no \(p\)-event in its tree. The other roots have product
\[
 U_e(p),\qquad U_e(X)=(X^e+1)/(X+1).
\]
Their full integer polynomial \(F_0(X)\) has \(F_0(1)=1\), even nonconstant coefficients, and agrees with \(U_e(X)\) at \(X=p\). Since \(U_e(1)=1\), differentiation of the divisible difference gives \(p-1\mid F_0'(1)-U_e'(1)\). Here \(U_e'(1)=(e-1)/2\) and \(F_0'(1)\) is even. Hence \(e\equiv1\pmod4\), excluding every exponent \(3\pmod4\) in this location as well.

At \(e=5\), there are at most two \(p\)-events in the remaining forest, because at least three input units are outside the \(p\)-forest. Now
\[
 (U_5(p)-1)/(p-1)=p(p^2+1)
\]
has dyadic valuation one. The same one-event, co-located, serial and incomparable forms as before apply to the remaining root product. One event or two at the same row would make this quotient a power of two or a power of two times \(p+1\), respectively. Neither is possible. Two serial events give \(B(1+Ap)\); valuation forces \(B=2\), contradicting reduction modulo \(p\). Two incomparable events give \(B[A+C+AC(p-1)]\). Equal valuations for \(A,C\) are impossible; unequal valuations force \(B=1\) and \(\min(A,C)=2\). The corresponding prime root \(q=2p-1\) divides \(p^5+1\), hence it divides \(32(p^5+1)\equiv33\pmod q\). This is impossible for a sufficiently large high prime \(p\). Thus the sole repeated high row cannot have exponent five either.


## A baseline bound for even exponents

For even \(e\), put \(n=2^{v_2(e)}\). The roots dividing \(R_0=(p^n+1)/2\) are distinct simple primes, since \(p\) is not the bridge and is the only repeated high base. Take their full simple trees. If they return \(H\) units to \(p\) and contain the low event exactly when \(\varepsilon=1\), cancellation of their abundance gives
\[
 \mathcal A_0=\frac{A p^H D^\varepsilon}{R_0}<2,
\]
where \(A=2^N\) and \(N\ge1\) counts those rows. This already implies \(H\le n-1\). In fact \(H\le n-2\), as follows.

If \(H=n-1\) and \(\varepsilon=0\), the strict abundance bound implies \(A<p+p^{1-n}\), so \(A\le p-1\) because \(A\) is even. The [even one-external-unit forest argument](erdos1052-minimum-return-multiplicity.md) applies directly to this forest at virtual exponent \(n\). It needs only \(A<p\), exact root product \((p^n+1)/2\), and the fold/abundance identities for the actual simple rows. Thus it gives the exceptional base \(p=3\), impossible in the high cut.

If \(H=n-1\) and \(\varepsilon=1\), then exactly
\[
 \mathcal A_0=\frac{2A}{T}\cdot\frac{1+(T-1)/p}{1+p^{-n}}.
\]
The second factor lies strictly between 1 and 2, using \(2\le T<p\). Since \(1<\mathcal A_0<2\) and \(2A/T\) is a power of two, we must have \(A=T/2\), so \(N=d-1\). But the derivative argument for this baseline forest, with exponent \(n\) in place of \(e\), gives
\[
 p-1\mid 2T F_X(1,1)+2F_Y(1,1)-nT.
\]
Here \(n\) is even and \(p-1\) is divisible by \(2^{d+1}\). Therefore \(2F_Y(1,1)=2^{k+1}\) is divisible by \(2^{d+1}\), where \(k\) counts the simple rows from the low-paying vertex to its root, inclusive. This would give \(k\ge d\), although \(k\le N=d-1\). The same derivative argument also strengthens the earlier \(k+1\ge d\) to \(k\ge d\) whenever the full exponent is even.

For \(e\equiv2\pmod4\) we have \(n=2\), so the baseline forest makes no \(p\)-payment. Every terminal needs an event, so the baseline forest must contain the sole low event and be one unary tree. Thus \(R_0-1=2^k(D-1)\), giving \((p+1)/2=2^k/T\), impossible because \(p\equiv1\pmod4\) and \((p+1)/2>1\) is odd. Together with the odd-exponent restriction and the small cases already proved, the first possible exponent is eight.

When \(v_2(e)=2\), the bound allows at most two \(p\)-events in the baseline forest. If the low event is outside this forest, the exponent-four no-low-event calculation above excludes it. If the low event is inside, the exponent-four low-event calculation above excludes zero or one \(p\)-event. We now exclude its remaining three-event case.

## The baseline of a fourth-power phase with three events

Suppose the baseline forest at \(n=4\) has exactly two \(p\)-events and one \(D\)-event. It still has root product \((p^4+1)/2\). Its low-paying vertex has inclusive depth \(k\ge d\) by the derivative argument. Its tree cannot have only the \(D\)-event: in that case it is unary and its \(d\)-th row counted upwards from the low-paying vertex would be the simple prime \(1+2^d(D-1)=p\), impossible. More generally the chain of subtrees whose only event is \(D\) has length \(r_D<d\), possibly zero.

Substitute \(D=(X+T-1)/T\) in the root product polynomial, and write
\[
 F^*(X)=a_3(X^3+cX^2+d_1X+d_0),\qquad a_3=A/T.
\]
All three normalized lower coefficients are \(O(T)\) with absolute constants. To verify uniformity in the tree width, expand the product recursively, either keeping a vertex's multiplier times its child factors or choosing its \(-1\). The latter choices form an antichain of deleted subtrees. After division by \(a_3\), each deletion contributes the reciprocal of the subtree's leading coefficient. A deleted subtree has at least one event, and disjoint deleted subtrees have distinct events. If it contains \(D\), assign it to \(D\); otherwise assign it to one of its \(p\)-events. The assigned subtrees for a fixed event lie on a single ancestor chain, with leading coefficients growing by at least two at each step. The sum of reciprocal weights is at most 1 for a \(p\)-label and at most \(T\) for \(D\). If \(D\) has not been deleted the surviving polynomial also carries a factor \(X+T-1\), of coefficient sum \(T\). These bounds give normalized coefficient sum at most \(8T\).

For each individual \(p\)-event, let \(r_i\) be the number of subtrees whose only event is that event (zero if there is none). A degree-one deletion has precisely one event. The contribution from all deletions of that type, together with the term with no deletions, therefore gives
\[
 c=U-1-B,\qquad U=T/2^{r_D},\qquad
 B=(1-2^{-r_1})+(1-2^{-r_2}).
\]
Indeed a singleton path of length \(r_i\) has reciprocal weights \(2^{-1},\ldots,2^{-r_i}\); for the \(D\)-singleton these weights are multiplied by \(T\). Here \(U\) is an even power of two in \([2,T]\).

The equation \(2F^*(p)=p^4+1\) and the uniform coefficient bounds imply \(2a_3=p(1+O(T/p))\), and then
\[
 K:=p-2a_3=c+O(T^2/p)=c+o(1).
\]
The error tends to zero since \(p-1=T(D-1)\), \(D>g\) and \(p\le g^{2-\eta}\). Also \(a_3\) is a power of two and tends to infinity, so \(K\) is an odd integer.

If exactly one \(r_i\) is positive, \(1/2\le B<1\), and \(c\) is at distance at least \(1/2\) from the odd integers. If both lengths vanish, then \(c=U-1\) is odd, so \(K=c\). In this case \(d_1\le0\): a degree-two deletion contributes negatively to the linear coefficient; two separate singleton deletions are impossible because only \(D\) is a singleton, and a singleton deletion removes \(D\) itself, leaving no constant term from \(X+T-1\). With \(2a_3=p-c\), the full equation becomes
\[
 0=(d_1-c^2)p^2+(d_0-cd_1)p-cd_0-1.
\]
The quadratic coefficient is at most \(-1\), whereas the other terms are \(O(T^2p)\) and \(T^2/p=o(1)\). This is impossible.

If both lengths are positive, then \(c=U-3+2^{-r_1}+2^{-r_2}\). Its only possible nearby odd integer is \(K=U-3\), and \(2^{-r_1}+2^{-r_2}=O(T^2/p)\). The two singleton chains are disjoint, so \(2^{r_1+r_2}\le A\ll Tp\). Consequently their reciprocal sum is \(\gg1/\sqrt{Tp}\), giving \(p\ll T^5\) and hence \(T\gg g^{1/4}\). In particular \(T>4\) for large \(g\). Now \(K=U-3\) gives \(p-1=2a_3+U-4\). Both \(T\) and \(2a_3\) are powers of two, and \(2a_3\asymp p\gg T\), so \(T\mid2a_3\). As \(T\mid p-1\), we get \(U\equiv4\pmod T\), forcing \(U=4\). But then \(p-1=2a_3\) is a power of two, contradicting \(g\mid p-1\). This excludes the last three-event case and hence every exponent with \(v_2(e)=2\).
