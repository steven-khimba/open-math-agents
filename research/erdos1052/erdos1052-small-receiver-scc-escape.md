# Small-receiver escape from a strongly connected component

Use the compressed repeated-donor graph of a unitary perfect number. Let \(Q\) be a strongly connected component with \(r\) repeated donors. A group contains its repeated prime power and all its simple descendants up to the first later repeated row. Write \(K_p\) for the group's dyadic cost, \(k_p=v_2(p^{e_p}+1)\), \(H_p\) for valuations of \(p\) returned by its own simple rows, \(m_p\) for the number of these marked rows, \(b_p=e_p-H_p\), and \(B_p=b_p\log_2p\). For any subset \(S\subseteq Q\), let \(J_S\) be the log bitmass of payments to \(S\) from outside \(Q\), including the binary group. Let \(w^0_{p,z},w^1_{p,z}\) be the bitmasses of direct and simple-mediated payments from \(p\) to \(z\ne p\) within \(Q\). Every group's total cross-output bitmass, including payments beyond \(Q\), is strictly less than \(B_p\): by exact group cancellation its difference from \(B_p\) is \(K_p-\log_2\mathcal A_p>0\).

## The cycle test

Fix a receiver \(q\in Q\) and a threshold \(T>0\). Select directed edges for which \(w^1_{p,z}>T\) and let \(S\) be the set of vertices from which \(q\) is reachable through selected edges, including \(q\). If the selected graph on \(S\) has a directed cycle, then a simple-mediated cycle with all edge masses exceeding \(T\) reaches \(q\) through such edges. Each such edge from \(p\) contains a physical packet exceeding \(T/(K_p-k_p)\) bits, since the total number of its simple suppliers is at most \(K_p-k_p\).

Otherwise the selected graph on \(S\) is a DAG and \(q\) has no selected edge back into \(S\). All selected edges into \(S\) originate in \(S\) by definition. At each vertex call the sum of exterior input, direct internal input, and unselected indirect internal input its injection. The full outside-self input is its injection plus its selected incoming edge mass. Its selected outgoing edge mass is at most its full outside-self input by group cancellation. Sum this inequality over \(S\setminus\{q\}\). The selected internal edges of that set cancel and there is no selected input from \(q\), so the total selected mass arriving at \(q\) is at most the sum of the injections on \(S\setminus\{q\}\). Adding the injection at \(q\) yields
\[
 B_q\le J_S+\sum_{\substack{p\in Q,\,z\in S\\p\ne z}}w^0_{p,z}
           +\sum_{\substack{p\in Q,\,z\in S\\p\ne z,\,w^1_{p,z}\le T}}w^1_{p,z}
 \le J_S+W^0(Q,S)+r(r-1)T.
\]

## Direct receipts from one exponent share its valuation budget

If an odd prime \(z\) divides \(p^e+1\), put \(d=\operatorname{ord}_z(p)\) and \(\lambda_z=v_2(z-1)\). Then \(d\) is even, \(e/(d/2)\) is an odd integer, and \(\lambda_z>v_2(e)\). Odd-prime LTE yields
\[
 v_z(p^e+1)=v_z(p^{d/2}+1)+v_z(e),
\]
since \(z\nmid d/2\). Thus the direct payment to \(z\) is at most
\((z-1)\log_2p/2+1+v_z(e)\log_2z\) bits. Crucially, for any set of receivers the sum of the last terms is at most \(\log_2 e\), or the log of the part of \(e\) supported on precisely those receivers. Apply this bound separately for each donor, keeping only receivers with \(\lambda_z>v_2(e)\). In particular if the bases in \(Q\) are at most \(P\),
\[
 W^0(Q,Q)\le
 \tfrac12 r(r-1)(P-1)\log_2P+r(r-1)+\sum_{p\in Q}\log_2e_p.
\]
The individual phase-qualified bound usually has fewer terms. The same calculation for the binary row bounds the direct binary payment to \(Q\) by \(\tfrac12 r(P-1)+r+\log_2a\) bits. It can replace \(\log_2 a\) by the log of the \(Q\)-supported part of \(a\), which is zero for a power of two.

## Spending the remaining mark budget at a small recipient

Use the [Hall capacity lower bound](erdos1052-away-dyadic-ledger-obstruction.md#an-exact-tariff-that-detects-the-missing-arithmetic) \(h\) on unmarked simple rows in \(Q\). Its candidate donors are those whose marked simple rows make no payment to other groups in \(Q\); its candidate recipients use direct divisibility or any relaxation thereof; the capacities are the valuations \(b_z-i_z\), where \(i_z\) comes from outside \(Q\). Thus \(h\) counts only unmarked rows and
\[
 m_q\le U:=K_Q-\sum_{p\in Q}k_p-h-\sum_{p\ne q}m_p.
\]
Outside the exceptional row \(3^2\) with \(b_3=1\), the phase-free rank bound, including the trivial no-return case \(b_q=e_q\), gives \((e_q-1)/2^U\le b_q-1\). Therefore either there is a heavy simple-mediated cycle reaching \(q\), or
\[
 e_q-1
 \le 2^U\left(\frac{J_S+W^0(Q,S)+r(r-1)T}{\log_2q}-1\right).
\]
When \(Q\) is a source SCC, \(J_S\) is binary alone. For example, suppose \(P,r\) are bounded, \(U\le(1-\delta)\log_2e_q\) for fixed \(0<\delta<1\), \(e_q\to\infty\), and \(\log a+\sum_p\log e_p=o(e_q^\delta)\). Then either the binary indirect transfer to \(Q\) has \(\gg e_q^\delta\) bits, or a simple-mediated cycle and path to \(q\) have minimum edge mass \(\gg e_q^\delta\). Indeed choose \(T=c e_q^\delta\) with a sufficiently small fixed \(c>0\); the rank lower bound gives \(B_q\gg e_q^\delta\), and the direct and light terms are too small unless the claimed binary indirect mass is present. If exponents have bounded parts supported on the eligible receivers, the growth hypothesis involving their logarithms can instead use those smaller parts.

## Downstream receivers and moving support

The cycle test itself applies to any set \(Q\) of repeated groups. In the Hall budget sum the tariffs over the nontrivial strongly connected components of the induced graph on \(Q\), with exterior capacities computed separately for each component. The compulsory unmarked rows belong to different donor groups, so the tariffs add. In particular one may take \(Q\) to be the predecessor closure of \(q\) in the repeated-donor condensation graph. All exterior input then comes from the binary group, even when \(q\) is downstream.

Alternatively take \(Q=\{p:p\le P\}\). For each heavy predecessor set \(S\) of \(q\), exterior input is the sum of direct binary, indirect binary, and repeated transfers from \(p>P\). The direct binary part and the internal direct part have the phase-qualified LTE bounds above, uniformly over \(S\subseteq Q\). Put \(X=(e_q-1)2^{-U}\log_2q\). If the two direct bounds total at most \(X/4\), choose \(T=X/(4r^2)\). The rank bound gives \(B_q>X\). Unless a heavy indirect cycle reaches \(q\), the cycle test forces the sum of the binary indirect transfer and the actual transfer from exterior bases \(p>P\) into \(S\) to exceed \(X/2\). This measures exterior escape by weight rather than by mere presence of a moving base.

## An independently useful exterior-input bound

For any nonempty union of repeated groups, let \(I,O\) be its exact odd exterior input and output and \(K\) its total dyadic cost. Its actual abundance is \(2^K O/I\in(1,2)\). In lowest terms its numerator is strictly less than \(2I\), and the number of actual prime-power rows is at most \(K\). Sort row values as \(x_1,\dots,x_n\) in increasing order. The remaining target before \(x_j\) is an exact fraction \(N_j/M_j>1\) with \(N_j<2I\prod_{i<j}x_i\). Put \(k=n-j+1\). Since every remaining factor is at most \(1+1/x_j\), its target's \(k\)-th root is at most \(1+1/x_j\). Conversely, integrating the derivative of \(t^{1/k}\) over \([1,N_j/M_j]\) gives \((N_j/M_j)^{1/k}-1\ge (N_j-M_j)/(kN_j)\ge1/(kN_j)\). Hence
\[
 x_j\le kN_j<2KI\prod_{i<j}x_i.
\]
Induction yields \(\log_2x_n\le2^{K-1}\log_2(2KI)<(I/O)\log_2(2KI)\). For a source SCC, \(I\) is binary input. On a bounded base set \(Q\subseteq[3,P]\), the binary order valuations above show \(I\le C_P a_Q I_{\rm ind}\), where \(a_Q=\prod_{q\in Q}q^{v_q(a)}\), \(I_{\rm ind}\) is the binary indirect input to \(Q\), and \(C_P\) is effective, independent of \(a\). Thus every receiver \(q\) therein satisfies
\[
 (e_q\log_2q)\,O<C_P a_Q I_{\rm ind}\log_2(2KI).
\]
In particular a source SCC with bounded bases, bounded \(a_Q\), and a growing receiver exponent requires unbounded indirect binary input, even if the global binary transfer is dominant and paid directly elsewhere. These tests are conditional escape statements; they do not control the remaining SCCs with large feedback, large permitted mark budgets, or moving eligible receiver bases.
