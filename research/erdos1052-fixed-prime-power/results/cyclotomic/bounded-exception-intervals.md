# Interval exclusion with a bounded number of early charged vertices and forks

Call an ordinary vertex exceptional if it has positive \(q\)-charge or at least two ordinary children. Count a vertex once if it has both properties. Fix \(q\ne3\), a target \(R_w=q^w/2^{\lfloor\log_2(q^w)\rfloor}\), and a total charge bound \(w\). Assume ordinary \(3\) is isolated in the numerical downward cut under consideration. The shape, number of leaves, and width above or below the cut are otherwise unrestricted.

The [exact replay](check_bounded_exception_intervals.py) gives the following width-free local conclusions. Its pure chain tests use the [neutral-chain interval sieve](neutral-chain-interval-exclusion.md).

| \(q,w\) | \(K,N\) | Consequence in the numerical cut |
|:---|:---|:---|
| \(53,78\) | \(18,26\) | At least five exceptional vertices. |
| \(17,31\) | \(13,20\) | At least two exceptional vertices, or the sole one is charged leaf \(67\). |
| \(53,82\) | \(22,30\) | At least two exceptional vertices, or the sole one is one of \(1483,3391,13567,430783,1438207\), all positively charged. |

The cut includes labels at most \(2^B\), where
\[
 B=K+\lceil\log_2(2w+K+4)\rceil+2.
\]
For \(q=53,w=78\), this is \(2^{28}\). For \(q=17,w=31\), it is \(2^{22}\). For \(q=53,w=82\), it is \(2^{32}\).

These conclusions hold for the rational-gain limit and for normalized finite packets of gain \(R_w/(1+2^{-a})\) when \(a\ge K\) and ordinary \(3\) is isolated in the cut. For a finite binary packet at \(a=2^t m\), with \(m\) odd and \(t\ge K\), they also hold after deleting the unique binary seed root that supplies \(3\). Thus they give the same lower count of early exceptional vertices in the original binary packet. In the label alternatives, the classification concerns the part after deletion. The \(q=17\) and \(53\) rows at \(t\ge K\) have no repeated prime \(q\) in the binary seed, since \(v_2(\operatorname{ord}_{17}(2))=3\) and \(v_2(\operatorname{ord}_{53}(2))=2\).

## Reducing to finitely many exceptional subtrees

To test a bound \(r\) on the number of exceptional vertices in the cut, take
\[
 H=2^{2-K},\qquad P=r2^K+1.
\]
Remove each exceptional vertex above \(P\) and all vertices on its upward supplier path in the cut. The remaining cut is downward closed. The number of removed paths is at most \(r\), and their gain product is at most \(1/(1-H/2)\). Indeed a path starting at \(p>P\) has gain at most \((p+1)/(p-1)\) by the comparison with repeated doubling minus one, and summing the increments \(2/(p-1)\) gives at most \(H/2\). Repeated counting at merges only increases this bound.

Every remaining exceptional label is at most \(P\). The maximal exceptional vertices under ancestry have disjoint full descendant subtrees. An exceptional vertex in one of these subtrees may itself have exceptional descendants, so the count must include the whole subtree. The exact subtree at a proposed top \(p\) can be reconstructed by factoring the shifts \(u+1\) recursively. The ordinary prime \(3\) cannot be a child, ordinary children must be included to the first power, and the child subtrees must be disjoint. The recursion records the subtree span \(S_p\), charge \(J_p\), neutral Mersenne exponents, ordinary labels, and exception count. The search permits any collection of these profiles with disjoint label sets, total exception count at most \(r\), and total charge at most \(w\).

Above each of these maximal exceptional vertices, the remaining component has a finite pure unary continuation. If the total dyadic increment of that continuation is \(d\) at its endpoint \(u\), its reciprocal gain including the initial subtree equals \(u/(2^{S_p+d}q^{J_p})\). Its value times \(2^{S_p}q^{J_p}\) therefore lies in \([p-1,p]\). The same odd-ceiling test as for a Mersenne leaf refines this interval, using that every odd ceiling along the pure continuation denotes an actual ordinary prime \(1\bmod3\) other than \(q\); ceilings after termination only double and are even. This gives an interval for each candidate component without any bound on its continuation length.

Every other component is a pure neutral chain. The search multiplies its allowed interval choices with the selected special component intervals and with the fixed \(3/4\) at the isolated \(3\). A neutral Mersenne exponent already used in a special subtree is unavailable. The search does not enforce every possible collision between different unary continuations, which only enlarges the surviving interval union.

## Uniform tail and gain band

The original numerical cut has at most \(B+w\) terminals, by taking a distinct descendant leaf for each terminal. Its omitted reciprocal sum is at most
\[
 U=[2(B+2w)+4]2^{-B}\le H/4.
\]
Indeed the paths from old terminals and the at most \(w\) omitted charged leaves contribute at most \(2(B+2w)2^{-B}\). Omitted neutral Mersenne paths sum to at most \(4\cdot2^{-B}\). The displayed \(B\) gives the inequality as in the neutral-chain test. Removing the remaining neutral components with least leaf exponent at least \(K\) costs a mantissa product of at least \(1-H\).

Set \(t_0=1/R_w\). For the rational forest, the product tested on the finite interval grid is therefore between \(t_0\) and \(t_0/(1-2H)\): the sum of the three allowed losses is at most \(H+H/2+H/4\). A finite normalization adds at most \(2^{-a}\le H/4\), so the same band remains valid. If isolation is obtained by first deleting the binary supplier of \(3\), then its label is at least \(2^{t+1}+1\), where \(t=v_2(a)\), and \(2^{-a}+1/(2^{t+1}+1)\le H/4\) for \(t\ge K\). This allows both finite normalizing factors in the same band. Deleting that supplier keeps the binary packet downward closed because it is a seed root.

Consequently any actual cut with at most \(r\) exceptional vertices yields one of the tested products in \([t_0,t_0/(1-2H)]\). The no-special-component case is checked separately by the neutral sieve. A survivor with one special root under \(r=1\) leaves no room for any other exceptional vertex, including one above \(P\).

The [replay output](bounded-exception-intervals.out) checks nested and disjoint profiles, including all 83 possible exceptional roots in the largest \(q=53,w=78\) test. It verifies the complete exclusion for \(r=4\), and the listed surviving roots in the two \(r=1\) tests. These are local restrictions. They leave the cases with more early exceptional vertices open.

## Two genuinely charged vertices in the \(53,78\) lane

For the \(q=53,w=78\) row, the same replay forces **at least two positively charged vertices** at labels at most \(2^{28}\), allowing every uncharged fork. This holds in the isolated-3 rational forest and in the finite binary packet at \(v_2(a)\ge18\) after deleting the supplier of \(3\).

Suppose instead there is at most one charged vertex below \(2^{28}\). Apart from isolated \(3\), the only possible neutral leaves below that cutoff have Mersenne exponents in \(\{3,5,7,13,17,19\}\), and there is at most one charged leaf. The Mersenne candidates here follow by trial division on the prime exponents through \(28\). For any finite cut, the number of forks is at most the number of leaves minus the number of terminals. This follows by summing \(c_v-1\) over nonleaf vertices of child count \(c_v\).

Each terminal subtree in the first cut has span at most \(28\) because its label is at most \(2^{28}\) and its gain is less than \(2\). If there are five neutral leaves, their exponents sum to at least \(45>28\), so there are at least two terminals apart from isolated \(3\). If there are six, the sum is \(64>56\), so there are at least three. In all cases there are at most four forks, allowing the additional charged leaf. Thus the original cut has at most five exceptional vertices in total.

At the smaller numerical cutoff \(P=4\cdot2^{18}+1=2^{20}+1\), every terminal subtree has span at most \(20\). Its full gain is less than \(7/4\), since \(R_{78}<7/4\), and \((2^{20}+1)(7/4)<2^{21}\). For four, five, or six neutral leaves, the respective exponent sums are at least \(28,45,64\), requiring at least two, three, or four terminals other than isolated \(3\). This allows at most three forks even with one charged leaf, and hence at most four exceptional vertices lie below \(P\).

Remove all exceptional vertices above \(P\) and their upward paths as in the main proof. There are at most five such paths, costing at most \(5H/8\) in the gain budget because \(2/(P-1)=H/8\) at \(K=18\). The actual tail budget at the original cutoff \(B=28\) is \(U=372\cdot2^{-28}<H/8\). The finite normalization and deletion of the supplier of \(3\), if needed, cost at most \(3H/16\) when \(v_2(a)\ge18\). The total including the high neutral leaves is at most
\[
  H+5H/8+H/8+3H/16<2H.
\]
Thus the same exact \(r=4\) interval exclusion applies to the remaining cut, which has at most four exceptional vertices. This contradiction proves the two-charge bound.
