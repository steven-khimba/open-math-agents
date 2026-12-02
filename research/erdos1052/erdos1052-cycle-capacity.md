# Cycle capacity and residue bounds

## Deletion uses the capacity that can still return to one prime

In a component of repeated origins, let \(I\) be the external odd input product, \(F=\log I\), and \(k\ge1\) the number of physical rows supplying internal valuation. Give a transfer of \(h\) copies of \(p\) the weight \(h\log p\), and let \(L_q=e_q\log q\) at a chosen repeated prime \(q\). For a remaining set \(A\) of supplier rows, use their transfers as directed capacities on the repeated origins. Split \(q\) into an outgoing and an incoming vertex, with no edge from the incoming vertex back to the outgoing one. Let \(\kappa_q(A)\) be the capacity of a maximum flow from the outgoing to the incoming copy. A direct self edge connects these two copies.

With total deleted transfer weight \(W\), treat deleted edges as external input at their destinations and external output at their origins. Decompose the resulting conserving graph into paths from outside input to outside output and simple directed cycles. The paths carry at most \(F+W\) into \(q\), since each visits it at most once. The cycles through \(q\) give a feasible flow from the outgoing to the incoming copy, so

\[
 L_q\le F+W+\kappa_q(A).                                    \tag{1}
\]

Run the [smallest-supplier deletion](erdos1052-compressed-suppliers.md#deleting-suppliers-from-a-strongly-connected-component). While \(L_q>F+W\), there is a remaining cycle through \(q\), and the row deletion step satisfies \(W_{\rm next}\le 2W+F+\log(6k)\). Write \(K=F+\log(6k)\). After \(d\) steps, \(F+W\le2^dK\). If the procedure instead stops earlier, \(L_q\le2^dK\) already. Consequently, for every integer \(0\le d\le k\),

\[
 L_q\le 2^dK+\max_{|A|\le k-d}\kappa_q(A).                  \tag{2}
\]

The maximum can be bounded by taking a cut between the two copies of \(q\) and summing the largest \(k-d\) individual row contributions across that cut. If \(g_q\) is the shortest directed cycle through \(q\) in the original component, any remaining such cycle requires at least \(g_q\) distinct physical suppliers, one at each origin along it. Taking \(d=k-g_q+1\) yields

\[
 L_q\le 2^{k-g_q+1}(F+\log(6k)).                            \tag{3}
\]

This gives an exponent \(k-m+1\) for a pure cycle of length \(m\), improving the exponent \(k\) even with arbitrary branching among the simple suppliers.

For a pure cycle, index the edges by \(i\). Let \(S_i(j)\) be the sum of the \(j\) largest supplier weights on edge \(i\), taking \(S_i(0)=0\). The maximum in (2) is exactly the maximum of \(\min_i S_i(j_i)\) over allocations \(\sum_i j_i\le k-d\), because each path returning to a split vertex must go all the way around the cycle. In particular choose any positive integers \(s_i\) no larger than their respective supplier counts. With \(d=k-\sum_i s_i+1\), some edge has at most \(s_i-1\) rows remaining. For the largest source log size \(L\) this gives

\[
 L\le \max_i S_i(s_i-1)+2^{k-\sum_i s_i+1}K.                \tag{4}
\]

Thus a cycle of large size can survive early deletions only if the rows left on every edge can still carry substantial weight. Formula (4) retains the distribution of the supplier weights.

## A product residue test for pure cycles

Suppose the component has a pure directed cycle and no self-returns or other internal edges. Make each repeated origin the root of its physical group forest. Keep all simple rows, and select any nonempty amount of internal transfer on each edge. Each group polynomial \(F_i(X_i)\) has only the variable for its own receiving prime \(q_i\), and \(F_i(q_i)=w_i=p_i^{e_i}\). Write \(c_i=F_i(0)\) and \(\rho_i=|c_i|/w_i\).

Let \(T\) and \(U\) be the selected and omitted internal products. For group \(i\), let \(g_i\) be the gcd of the path products to first selected sites using all numerical multipliers, and let \(m_i\) be the same gcd using only the selected factors. Put \(G=\prod_i g_i\), \(M=\prod_i m_i\), and \(\Delta=UT/M\). Then \(m_i\mid g_i\) and \(m_i\) divides the selected transfer in group \(i\). Exact balance, and the fact that the targets in the cycle are distinct, give

\[
 D=\prod_i w_i-\prod_i(w_i-c_i)\equiv IUT\pmod G.
\]

The first product is odd and the second is even. Thus \(D/M\) is a nonzero odd integer congruent to \(I\Delta\pmod{G/M}\). Let \(\lambda\) be the least absolute value in that class with odd parity. Factoring out \(\prod_i w_i\) gives the bound without enumerating faces,

\[
 \frac{\lambda}{I\Delta}\le \prod_i(1+\rho_i)-1,
 \qquad \sum_i\rho_i\ge \log\left(1+\frac{\lambda}{I\Delta}\right). \tag{5}
\]

When every edge's transfer is selected and there is no outgoing transfer outside the component, each \(g_i\) uses only a power of two and a power of its receiving prime. Then \(G/M\) is exactly \(2^{\Gamma}\), where \(\Gamma\) sums the least dyadic cost of a path to a first mark in each group. Even if the selected-only modulus has no large signed residue, the extra dyadic class can force \(\lambda>1\).

Let \(L_i^{\downarrow}\) be the leading product below the first selected sites, including those sites, and \(r_i\) their count. The [single-face bound](erdos1052-simultaneous-transfer-residues.md#a-bound-from-the-trees-removed-by-a-face) gives \(\rho_i\le A_i2^{r_i}e^{-\Phi_i}/L_i^{\downarrow}\), where \(A_i<2\) is the group abundance. At least one group satisfies

\[
 \frac{L_i^{\downarrow}e^{\Phi_i}}{2^{r_i}}
 \le \frac{2m}{\log(1+\lambda/(I\Delta))}.                  \tag{6}
\]

Write \(T_i\) for the full edge transfer and now select all of it. The product \(L_i^{\downarrow}\) contains all of \(T_i\) and at least \(2^{r_i}\) from the dyadic multipliers. Furthermore \(G/M\) divides \(2^CO\). Indeed, for each prime, the difference between the minimum full path valuation and the minimum selected path valuation is at most the total frozen valuation in that group. Since \(G/M\) is even, \(\lambda\le G/(2M)\le 2^CO/2<I\). Use \(\log(1+x)\ge x/2\) for \(0\le x\le1\) in (6). The resulting group satisfies \(T_i\le 4mI\Delta/\lambda\). Around a pure cycle the sum of all losses between source size and outgoing edge weight is \(F=\log I\). Following the cycle from the endpoint of any edge of weight \(\log T_i\) therefore gives \(L\le\log T_i+F\). Together,

\[
 L\le 2\log I+\log\Delta+\log(4m)-\log\lambda.            \tag{7}
\]

The path modulus is large when early suppliers account for much of the transfer. Bound (7) uses the logarithm of the uncovered factor \(\Delta\) once, whereas applying the one-supplier cut to a single first site per group can charge it twice. Bounds (2)–(4) also use transfers split among many rows. Neither set of bounds forces \(I\) or the binary exponent to be uniformly bounded.

The [exact replay](erdos1052-cycle-capacity.py) verifies the two local cycles with origins \(5^2,7^2\) and \(3^9,19^4\). It checks the capacity formula against enumeration and the pure-cycle residue calculation. In the first cycle the selected-only bound is tight. In the second the dyadic class increases the least representative from one to seven. These examples have external input and are local arithmetic components, with no claim of a unitary perfect completion.
