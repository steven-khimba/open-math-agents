# An indirect-layer tradeoff with moving receiver support

Let \(n\) be unitary perfect, \(a=v_2(n)\), \(D\) the binary transfer to repeated odd primes, and \(C_{\rm bin}=a-\lfloor\log_2D\rfloor\) the dyadic cost of its simple forest. Consider \(L\ge1\) pairwise disjoint collections of binary simple root trees, such as raw cyclotomic layers or their coprime halves. Assume every collection makes an indirect payment to a repeated odd prime. Direct payments may occur as well.

In each collection select a simple row \(x_j\) with a repeated payment and no proper simple descendant with a repeated payment. Such a row exists by finiteness. Let \(M_j>1\) be its exact odd payment to repeated bases, including every repeated factor of \(x_j+1\), and let \(c_j\) be the total dyadic cost of its entire simple descendant subtree including \(x_j\). Write \(C_*=\sum_j c_j\le C_{\rm bin}\). These selected subtrees are disjoint, and the product of their payments divides the binary transfer. Choose any odd integer \(D_*\mid D\) divisible by \(\prod_j M_j\) and let \(S=\operatorname{supp}D_*\). One can always use \(D_*=D\). If the selected packets are entirely within a chosen set of receiver groups, use the exact binary transfer to that set for \(D_*\).

## The packet occupancy bound

The subtree at \(x_j\) has no repeated output except for \(M_j\). Cancellation gives \(x_jA_j=2^{c_j}M_j\), where \(A_j>1\) is its abundance. By integrality,
\[
 x_j+1\le 2^{c_j}M_j.
\]
At a fixed \(M\) the quotients \((x_j+1)/M\) over all rows with \(M_j=M\) are distinct positive even integers. If there are \(n_M\) such rows, their increasing quotients are at least \(2,4,\dots,2n_M\). Thus
\[
 2^{C_*}\ge 2^L\prod_M n_M!.
\]

For each \(q\in S\) choose a weight \(z_q\in(0,1)\). Write \(w(M)=\prod_{q\in S} z_q^{v_q(M)}\), and set
\[
 Z=\sum_{1<M\mid D_*}w(M)
 \le \prod_{q\in S}(1-z_q)^{-1}-1.
\]
The term corresponding to the actual multiplicities \(n_M\) in the multinomial expansion yields
\[
 Z^L\ge\frac{L!}{\prod_M n_M!}\prod_M w(M)^{n_M}.
\]
As \(\prod_j M_j\mid D_*\), the last product is at least \(\prod_{q\in S}z_q^{v_q(D_*)}\). Combining with the dyadic cost bound gives
\[
 2^{C_*}\prod_{q\in S}z_q^{-v_q(D_*)}\ge \frac{2^L L!}{Z^L}.
\]
The same argument permits an even smaller \(Z\) from any proven common restriction on admissible packet products.

Taking \(z_q=q^{-t}\), \(t>0\), gives \(2^{C_*}D_*^t\ge2^LL!/Z^L\). If \(R=\min S\), \(s=|S|\), and \(R^t\ge2s\), then \(Z\le4s/R^t\). Indeed \(-\log(1-R^{-t})\le2R^{-t}\), so the logarithm of the full product is at most \(2s/R^t\le1\) and \(e^y-1\le2y\) on this interval. If \(H_*=\log_2 D_*\), the elementary lower bound \(\log(L!)\ge L\log L-L\) therefore gives
\[
 C_*+t(H_*-L\log_2 R)
 \ge L\log_2(L/s)-(1+\log_2\mathrm e)L.
\]
This allows \(s\) and \(R\) to grow. There is a compulsory excess in transfer mass or dyadic cost when the selected layer count greatly exceeds the receiving support size.

## A valuation-count tradeoff

Alternatively put \(s=|S|\) and choose \(z_q=1/(2s)\) for every \(q\). Bernoulli's inequality gives \((1-1/(2s))^s\ge1/2\), so \(Z\le1\). If \(U=\Omega(D_*)-L\), the budget gives
\[
 C_*+U\log_2(2s)
 \ge \log_2(L!)-L\log_2s
 \ge L\log_2(L/s)-(\log_2\mathrm e)L.
\]
Thus a substantial excess of charged layers over receiving primes must be paid by repeated valuation units beyond one per layer or by the binary simple cost.

## Adding the cost of residual source components

Fix \(0<t<1\). With \(H=\log_2D\), exact accounting gives
\[
 C_*+tH_*
 \le C_{\rm bin}+tH_*
 <a+1-(1-t)H_*-(H-H_*).
\]
In particular, with \(D_*=D\),
\[
 a+1 > L+\log_2(L!)-L\log_2 Z+(1-t)\log_2D .
\]
This inequality leaves room to charge independently justified residual input bounds. For each source strongly connected component \(Q\) of the repeated-donor graph, let \(D_Q\) be its binary input and \(O_Q\) the repeated output it sends outside \(Q\). All outside input to \(Q\) is binary, and different source components have disjoint assigned binary valuation units. The [ranked return budget for that cut](erdos1052-local-global-split-budget.md#the-price-of-each-repeated-donor-cut) gives
\[
 \log_2 D_Q >
   \log_2 O_Q+|Q|-1+\sum_{p\in Q}\log_2 R_p,
\]
where \(R_p=1\) with no simple self-return, \(R_p=2\) for the exceptional \(3^2\) group with outside valuation one, and \(R_p=(e_p-1)/(b_p-1)\) otherwise. One may substitute the sum of these lower bounds for \(\log_2D\) in the preceding inequality. Alternatively use the stronger topology-adjusted group factors from the cut lemma. No cycle cover, bound on incoming support, or allocation of distinct receiving primes to distinct layers is required.
