# Minimum return multiplicity versus the outside deficit

Let \(p^e\) be an odd prime-power row in a unitary perfect number. Its simple descendants are the odd simple rows reached by following a first outgoing payment from \(p^e\) and then only simple rows. Select \(e-b\) returned valuation units from those descendants, counting multiplicity. Suppose
\[
 1\le b\le e/2,\qquad v_2(b)<v_2(e),
\]
and every row contributing a positive selected amount contributes at least \(b\) units. Then the only possibility is \(b=1,e=2,p=3\), with the selected cycle \(3^2\to5\to3\). In particular, apart from this cycle a repeated row of even exponent needs at least two valuations from outside its simple descendants. The assertion allows arbitrarily many simple roots, branches and unselected payments.

## The full odd successor must be used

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
All positive-degree terms of \(F\) have degree at least \(b\), since the recursion makes each such degree a sum containing at least one positive \(h_v\). Hence \(2WC_0\equiv 1\pmod X\). The even integer \(2WC_0\) has absolute value less than \(2X\), so \(2WC_0=1+X\) or \(1-X\). Thus \(W\mid p^b+1\) or \(W\mid p^b-1\). An odd prime dividing \(p^e+1\) has base-\(p\) order of dyadic valuation \(v_2(e)+1\). For a prime dividing \(p^b+1\) that value is \(v_2(b)+1\), and for a prime dividing \(p^b-1\) it is at most \(v_2(b)\). The strict phase assumption therefore forces \(W=1\). In particular every prime factor of the odd successor is a distinct simple retained root, with at least one selected return in its tree. Parity fixes
\[
 C_0=(X+1)/2\quad(X\equiv1\bmod4),
 \qquad C_0=(1-X)/2\quad(X\equiv3\bmod4).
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

On the other hand every retained row is at least \(2X-1\), since each lies on a path towards a row paying at least \(b\) valuations into \(p\), and simple successors decrease. With \(N\) retained rows we have \(N\le\lfloor\log_2(X-1)\rfloor\), since \(2^N\le A<X\). Their combined abundance is at most \((2X/(2X-1))^N\), and exact cancellation with \(W=1\) gives
\[
 A=\tfrac X2(1+p^{-e})\,\frac{Ap^{e-b}}R
 \le \tfrac X2(1+X^{-2})\exp(N/(2X-1)).
\]
For every integer \(X\ge5\), \(\lfloor\log_2(X-1)\rfloor\le\sqrt X\); this follows from \(k^2\le 2^k+1\) for integers \(k\ge2\). Since \(\sqrt X/(2X-1)<1\) and \(e^t\le1+2t\) on \([0,1]\),
\[
 A\le \tfrac X2+\frac{X+X^{-1}}{2X-1}\sqrt X+\frac1{2X}.
\]
Also \(A>X/2\) by the exact equality and retained abundance greater than one. If \(X\equiv1\pmod4\), the ratio multiplying \(\sqrt X\) is less than \(3/5\), so \(A-|C_0|<\sqrt{X/2}\). If \(X\equiv3\pmod4\) and \(X\ge11\), the ratio is decreasing and at most \(122/231<0.53\); the additional \((1/2+1/(2X))/\sqrt X\) is at most \((6/11)/\sqrt{11}<0.17\). Thus the defect is less than \(0.70\sqrt X<\sqrt{X/2}\). At \(X=7\), the direct bound \(A\le(7/2)(1+1/49)(14/13)^2=700/169<5\) and evenness give \(A=4\) and defect one. At \(X=3\), \(A<X\) forces \(A=2\) and defect one. Consequently a branch or two roots is impossible in every case.

## The remaining chain

There is one unary path, so its constant is negative: a mark resets the constant to \(-1\) and unmarked unary ancestors preserve negativity. Hence \(X\equiv3\pmod4\) and \(|C_0|=(X-1)/2\). The first mark from the root must be terminal. Otherwise its unmarked prefix, with multiplier product \(M\), gives \(|C_0|<2M\), while that marked vertex and its child give \(A\ge4M\), contradicting \(2M\le A/2\le(X-1)/2\). Thus \(F(Y)=AY^{e-b}-(X-1)/2\). The exact equality \(2F(p)=p^e+1\) becomes
\[
 (2A-X)p^{e-b}=X=p^b,
\]
forcing \(e=2b\) and \(A=(X+1)/2\). Then \(A-|C_0|=1\), so every path multiplier is 2: the endpoint defect is its multiplier minus one, and unwinding a unary edge with multiplier \(m\) maps the defect to \(m\) times the previous defect minus one. It follows that \(X+1\) is a power of two. Since \(X\equiv3\pmod4\), \(b\) is odd, and \(p^b+1\) has the nontrivial odd factor \((p^b+1)/(p+1)\) if \(b>1\). Therefore \(b=1,e=2\) and \(p=2^J-1\). The path contains the prime chain \(1+2^i(p-1)\), \(0\le i\le J-1\), which is `vertex (J-1) i` in the checked Lean theorem [`OMA.Erdos1052PureHalf.no_prime_chain`](erdos1052-pure-half-chain.lean). It excludes \(J\ge3\), leaving \(3^2\to5\to3\).

## Repayment scales at a power-of-two exponent

Let \(e\) be a power of two and omit the exceptional row \(3^2\to5\). Let \(h_1\le\cdots\le h_m\) be the total repayment valuations per simple row, with actual outside deficit \(b=e-\sum_i h_i\). For any integer \(1\le B\le e/2\), retain only payments with \(h_i\ge B\). The new deficit is \(b'=b+\sum_{h_i<B}h_i\). If it were at most \(B\), then \(e\ge2b'\), \(v_2(b')<v_2(e)\), and every selected return would be at least \(b'\). The theorem excludes this. Consequently
\[
 b+\sum_{h_i<B}h_i>B\qquad (1\le B\le e/2).
\]
In particular, put \(b_j=b+\sum_{i\le j}h_i\). Whenever \(b_j\le e/2\), the next selected valuation must satisfy \(h_{j+1}<b_j\), by taking \(B=b_j\). Hence \(b_{j+1}-1\le2(b_j-1)\) until the first prefix exceeding \(e/2\). This yields the uniform lower bound \(2^m(b-1)>e/2-1\).
