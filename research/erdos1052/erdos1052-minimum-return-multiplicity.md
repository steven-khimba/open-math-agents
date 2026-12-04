# Minimum return multiplicity versus the outside deficit

Let \(p^e\) be an odd prime-power row in a unitary perfect number. Its simple descendants are the odd simple rows reached by following a first outgoing payment from \(p^e\) and then only simple rows. Select \(e-b\) returned valuation units from those descendants, counting multiplicity. Suppose
\[
 1\le b\le e/2,
\]
and every row contributing a positive selected amount contributes at least \(b\) units. Then the only possibility is \(b=1,e=2,p=3\), with the selected cycle \(3^2\to5\to3\). In particular, apart from this cycle a repeated row needs at least two valuations from outside its simple descendants. The assertion allows arbitrarily many simple roots, branches and unselected payments.

## Exact constant term

Retain the selected rows and their simple ancestors. Selected roots are distinct primes. Their trees are disjoint, since each simple row has only one incoming valuation. Other odd payments, including unselected returns, are folded into even multipliers. For each retained vertex with full value \(x_v\), write
\[
 x_v+1=m_v p^{h_v}\prod_{w\text{ retained child}}x_w,
 \qquad m_v\ge2\text{ even},\qquad h_v=0\text{ or }h_v\ge b.
\]
Define recursively \(F_v(Y)=m_vY^{h_v}\prod_w F_w(Y)-1\), so \(F_v(p)=x_v\). Every retained subtree has positive total degree, because each retained vertex is a selected row or has a selected descendant. Its leading coefficient is the product of its multipliers. Its constant coefficient is odd and has absolute value at most its leading coefficient minus one. At a marked row the constant is \(-1\); at an unmarked row there is at least one retained child, and the bound follows from
\[
 |F_v(0)|\le m_v\prod_w|F_w(0)|+1
 \le m_v\bigl(\prod_w\operatorname{lc}(F_w)-1\bigr)+1
 \le \operatorname{lc}(F_v)-1.
\]

Let \(F\) be the product of the root polynomials, \(A\) its leading coefficient, \(C_0=F(0)\), \(R=F(p)\) the root product, and \(X=p^b\). Then \(\deg F=e-b\), \(C_0\) is odd, and \(|C_0|<A\). Let \(W=(p^e+1)/(2R)\), a positive integer since the roots are odd. Cancellation gives retained abundance \(Ap^{e-b}/R\). In combination with the row \(p^e\) this is strictly less than 2 (the binary row, which has abundance greater than 1, has not been included). Therefore
\[
 \frac{Ap^{e-b}}R(1+p^{-e})<2,\qquad AW<X.
\]
All positive-degree terms of \(F\) have degree at least \(b\), since the recursion makes each such degree a sum containing at least one positive \(h_v\). Hence \(2WC_0\equiv 1\pmod X\). The even integer \(2WC_0\) has absolute value less than \(2X\), so \(2WC_0=1+X\) or \(1-X\). Thus \(W|C_0|\ge(X-1)/2\), independently of the parity of \(W\).

## A gap for a branch or two roots

If there are at least two retained roots, then \(A-|C_0|\ge\sqrt A\). Indeed for root leading coefficients \(A_j\), the product bound \(|C_0|\le\prod_j(A_j-1)\) gives a defect of at least \(A/\min_j A_j\ge\sqrt A\).

For one tree with a branch, consider its branch nearest to the root. If there is a mark at or above this branch, take the highest such mark. Its constant is \(-1\), so the unmarked unary prefixes, whose multipliers have product \(M\), give \(|C_0|<2M\). Since that marked subtree contains a branch and at least two other retained vertices, \(A\ge8M\), and again the defect exceeds \(\sqrt A\). If there is no such mark, the branch with its unary prefixes gives
\[
 C_0=M\prod_j C_j-B,\qquad A=M\prod_j A_j,\qquad 0\le B<M,
\]
where \(C_j,A_j\) are the child constants and leading coefficients. For \(S=\prod_j A_j\), group the children into two nonempty groups with products \(x,y\ge2\). Since \(\prod_j(A_j-1)\le(x-1)(y-1)\),
\[
 S-\prod_j(A_j-1)-1\ge x+y-2\ge\sqrt{xy}=\sqrt S.
\]
Therefore \(A-|C_0|\ge M\sqrt S\ge\sqrt A\) also in this case.

Every retained row is at least \(2X-1\), since each lies on a path towards a row paying at least \(b\) valuations into \(p\), and simple successors decrease. Let \(N\) be the retained row count and \(\mathcal A\) their combined abundance. Exact cancellation gives
\[
 WA=\frac X2(1+p^{-e})\mathcal A,\qquad
 \mathcal A\le\exp\left(\frac{N}{2X-1}\right).
\]
For \(X\ge5\), \(N\le\lfloor\log_2(X-1)\rfloor\le\sqrt X\). From \(e^y\le1+2y\) on \([0,1]\),
\[
 WA\le\frac X2+\frac{X+X^{-1}}{2X-1}\sqrt X+\frac1{2X}.
\]
The coefficient \((X+X^{-1})/(2X-1)\) decreases with \(X\). If \(X\ge11\), it is at most \(122/231<0.53\), and the additional \((1/2+1/(2X))/\sqrt X\) is at most \(6/(11\sqrt{11})<0.17\), so subtracting \(W|C_0|\ge(X-1)/2\) gives \(WA-W|C_0|<\sqrt{X/2}\). For \(X=5,7,9\), use \(N\le2,2,3\) respectively and instead evaluate \((X/2)(1+X^{-2})(2X/(2X-1))^N\), giving upper bounds \(260/81,\ 700/169,\ (9/2)(1+1/81)(18/17)^3\) on \(WA\). In each case subtracting \((X-1)/2\) again gives less than \(\sqrt{X/2}\). If \(X=3\), \(AW<X\) forces \(A=2,W=1\), and the defect is one. Hence a branch or two roots is impossible because the upper bound on the defect is \(\sqrt{X/2}/W\le\sqrt{X/(2W)}<\sqrt A\).

## The remaining chain

A single unary path has negative constant. The first marked vertex from the root must be terminal: for a prefix of unmarked multipliers with product \(M\), a nonterminal mark would give \(|C_0|<2M\), whereas \(A\ge4M\) and \(A\le(X-1)/W=2|C_0|\). Thus \(F(Y)=AY^{e-b}-(X-1)/(2W)\). Evaluation gives \((2WA-X)p^{e-b}=X=p^b\). Because \(e-b\ge b\), divisibility forces \(e=2b\) and \(2WA=X+1\). Both \(X-1\) and \(X+1\) are divisible by \(2W\), so \(W=1\).

Then \(A-|C_0|=1\) forces all unary multipliers to be two, by the recurrence sending the deficit to \(m\) times the previous deficit minus one. Hence \(p^b+1=2A\) is a power of two. If \(b\) is even this is impossible modulo 8, and if \(b>1\) is odd then \((p^b+1)/(p+1)\) is a nontrivial odd factor. Thus \(b=1,e=2\). The [square repayment classification](erdos1052-square-repayment.md) leaves only \(3^2\to5\to3\).

## Ranked consequence

Outside the exceptional row, order the \(m\ge1\) positive full simple return amounts as \(h_1\le\cdots\le h_m\). Put \(b_j=b+\sum_{i\le j}h_i\), and retain only the last \(m-j\) amounts. If \(b_j\le e/2\) and \(j<m\), the theorem forces \(h_{j+1}<b_j\). If \(b_j>e/2\), the same strict inequality follows from \(h_{j+1}\le e-b_j<b_j\). Hence \(b_{j+1}-1\le2(b_j-1)\) throughout. The final value \(b_m=e\) gives
\[
 2^m(b-1)\ge e-1.
\]
In the full retained return forest \(A\ge2^N\ge2^m\) and \(AW<p^b\), so also
\[
 p^b>W\,\frac{e-1}{b-1}.
\]
An omitted or repeated primitive root then gives \(W\ge2e+1\), regardless of internal topology and vertex congruences.


If \(W\) has any odd prime factor, every such prime has order with dyadic valuation \(v_2(e)+1\). Thus \(W\ge 2^{v_2(e)+1}+1\) in that case. If \(e\) is even then \(W\) is odd, so this applies whenever \(W>1\). For any donor exponent an omitted or repeated primitive root supplies the stronger factor \(W\ge2e+1\). In particular
\[
  p^b(b-1)>(2e+1)(e-1)
\]
whenever a primitive root is missing from the retained roots or occurs more than once in \(p^e+1\).

## Near-minimum funding forces leaf marks

Let \(B=b\log_2p,\ E=e\log_2p\), and let \(L\) be the number of retained leaves, \(m\) the number of marked vertices and \(N\) the total number of retained vertices. Put \(U=\log_2A-N\ge0\), the multiplier mass above the base dyadic cost. Assume the retained forest is nonempty. Every retained leaf is marked. Partition the forest into \(L\) disjoint directed paths by choosing one continuing child at each nonleaf. Every path ends at a marked leaf, so if \(r_i\) is its number of marks then \(r_i\ge1\) and \(\sum_i r_i=m\).

The support-gap and path-prefix results in the [support-gap bound](erdos1052-return-support-gap.md) give
\[
 E\le B+(B+L+2)\left[\prod_i(r_i+1)-1\right].
\]
Indeed \(\log_2(1+2^{L+1})\le L+2\), and the ancestor-closed polynomial subsets have at most \(\prod_i(r_i+1)\) distinct exponent sums. For \(r\ge1\), \((r+1)/2^r\le(3/4)^{r-1}\), since the ratio of successive terms is \((r+2)/(2r+2)\le3/4\). It follows that
\[
 E\le(B+L+2)2^m(3/4)^{m-L}
 <(2B+2)2^m(3/4)^{m-L},
\]
using \(L\le N\le\log_2A<B\). On the other hand \(AW<p^b\) gives \(B> N+U+\log_2W\). Combining,
\[
 B-\log_2 E+\log_2(2B+2)>
 \log_2W+(N-m)+U+\log_2(4/3)(m-L).
\]

In particular, when \(B\le\log_2 E+O(\log\log E)\) along a family with \(E\to\infty\), all the terms on the right are \(O(\log\log E)\), even if \(p\) varies. Also \(m>\log_2 E-\log_2(2B+2)\), so \(L\ge\log_2 E-O(\log\log E)\). Thus almost every retained vertex is a marked leaf. The remaining nonleaf topology and excess multiplier mass have only \(O(\log\log E)\) size in this range.

## Repayment growth near the minimum budget

With the ordered prefix deficits \(b_j\) above, define
\[
 \Delta_j=\log_2\frac{2(b_{j-1}-1)}{b_j-1}\ge0 .
\]
Their sum telescopes to \(m-\log_2((e-1)/(b-1))\). Since \((e-1)/(b-1)\ge e/b=E/B\), exact budget accounting gives
\[
 \log_2 W+(N-m)+U+\sum_{j=1}^m\Delta_j
 < B-\log_2 E+\log_2 B .
\]
Thus under \(B\le\log_2E+O(\log\log E)\), for every fixed \(0<\epsilon<1\) only \(O_\epsilon(\log\log E)\) marks can satisfy \(h_j\le(1-\epsilon)(b_{j-1}-1)\), since each such mark costs at least \(\log_2(2/(2-\epsilon))\). Most repayment valuations nearly double the preceding deficit. If instead \(B\le\log_2 E-\log_2\log_2 E+O(1)\), the previous leaf and multiplier bounds and this growth-loss bound all have bounded right-hand sides. In this range the number of retained nonleaves is bounded, and all but boundedly many marks must lie on leaves and nearly double the preceding deficit.
