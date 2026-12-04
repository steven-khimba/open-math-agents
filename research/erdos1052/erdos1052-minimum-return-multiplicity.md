# Minimum return multiplicity versus the outside deficit

Let \(p^e\) be an odd prime-power row in a unitary perfect number. Its simple descendants are the odd simple rows reached by following a first outgoing payment from \(p^e\) and then only simple rows. Select \(e-b\) returned valuation units from those descendants, counting multiplicity. Suppose
\[
 1\le b\le e/2,\qquad e\ \text{even},
\]
and every row contributing a positive selected amount contributes at least \(b\) units. Then the only possibility is \(b=1,e=2,p=3\), with the selected cycle \(3^2\to5\to3\). In particular, apart from this cycle a repeated row of even exponent needs at least two valuations from outside its simple descendants. The assertion allows arbitrarily many simple roots, branches and unselected payments.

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

Let \(F\) be the product of the root polynomials, \(A\) its leading coefficient, \(C_0=F(0)\), \(R=F(p)\) the root product, and \(X=p^b\). Then \(\deg F=e-b\), \(C_0\) is odd, and \(|C_0|<A\). Let \(W=(p^e+1)/(2R)\), a positive odd integer since \(e\) is even. Cancellation gives retained abundance \(Ap^{e-b}/R\). In combination with the row \(p^e\) this is strictly less than 2 (the binary row, which has abundance greater than 1, has not been included). Therefore
\[
 \frac{Ap^{e-b}}R(1+p^{-e})<2,\qquad AW<X.
\]
All positive-degree terms of \(F\) have degree at least \(b\), since the recursion makes each such degree a sum containing at least one positive \(h_v\). Hence \(2WC_0\equiv 1\pmod X\). The even integer \(2WC_0\) has absolute value less than \(2X\), so \(2WC_0=1+X\) or \(1-X\). The constant is odd, so parity fixes
\[
 2W C_0=1+X \quad(X\equiv1\bmod4),\qquad
 2W C_0=1-X \quad(X\equiv3\bmod4).
\]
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
For \(X\ge5\), use \(N\le\lfloor\log_2(X-1)\rfloor\le\sqrt X\), \(p^{-e}\le X^{-2}\), and \(e^y\le1+2y\) on \([0,1]\). This gives
\[
 WA\le\frac X2+\frac{X+X^{-1}}{2X-1}\sqrt X+\frac1{2X}.
\]
The ratio multiplying \(\sqrt X\) is decreasing. For \(X\equiv1\bmod4\) it is at most \(26/45<1/\sqrt2\); subtracting \(W|C_0|=(X+1)/2\) gives \(WA-W|C_0|<\sqrt{X/2}\). For \(X\equiv3\bmod4\) and \(X\ge11\), the ratio is at most \(122/231<0.53\), and the additional \((1/2+1/(2X))/\sqrt X\) is less than \(0.17\), giving the same strict bound. At \(X=7\), \(N\le2\) gives \(WA\le700/169\), so the defect after multiplying by \(W\) is at most \(193/169<\sqrt{7/2}\). At \(X=3\), \(AW<X\) forces \(A=2,W=1\) and the defect is one. In all cases a branch or two roots would give \(W(A-|C_0|)\ge W\sqrt A>\sqrt{X/2}\), a contradiction.

## The remaining chain

A single unary path has negative constant. The first marked vertex from the root must be terminal: for a prefix of unmarked multipliers with product \(M\), a nonterminal mark would give \(|C_0|<2M\), whereas \(A\ge4M\) and \(A\le(X-1)/W=2|C_0|\). Thus \(F(Y)=AY^{e-b}-(X-1)/(2W)\). Evaluation gives \((2WA-X)p^{e-b}=X=p^b\). Because \(e-b\ge b\), divisibility forces \(e=2b\) and \(2WA=X+1\). Since \(W\mid X-1\), the odd \(W\) equals one.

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
An omitted or repeated primitive factor of order \(2e\) then gives \(W\ge2e+1\), regardless of internal topology and vertex congruences.
