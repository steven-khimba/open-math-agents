# Prefix cost for moving pure roots at algebraic limits

Fix \(h\ge2\) infinite pure paths starting at fixed odd integers. A pure update is \(q\mapsto2^u q-1\) with positive integer \(u\). Write \(\alpha_i>0\) for their normalised limits, and assume each \(\alpha_i\) is algebraic and irrational. For prime paths, irrationality is already supplied by the [one-path obstruction](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance).

Consider a sequence of finite pure paths from the same starting vertices. The \(i\)-th root is \(p_i\) at cost \(S_i\), and its finite path agrees with the fixed infinite path through cost \(I_i\le S_i\). The agreement costs, and hence the root costs, tend to infinity on each path. The finite roots need not themselves be truncations of the fixed infinite paths. Write
\[
 P_i=p_i/2^{S_i},\qquad T=\sum_{i=1}^{h}S_i.
\]
Suppose the finite root products have a fixed positive exact defect,
\[
 \prod_{i=1}^{h}P_i=\kappa+c\,2^{-T},
 \qquad \kappa=\prod_{i=1}^{h}\alpha_i,\qquad c>0\text{ fixed}.
 \tag{1}
\]
For example, if \(D_0\prod_i p_i=2^a+1\) with \(D_0\) fixed, then \(a-T\) eventually stabilises. Indeed \(2^{a-T}\to D_0\kappa>0\), and the powers of two are discrete away from zero. This gives (1) with \(c=1/D_0\). Bounded variable \(D_0\) can first be made constant by taking a subsequence.

## The prefix bound

Let \(M\) be the second-smallest of the \(h\) agreement costs. In particular for two paths \(M=\max(I_1,I_2)\). Then
\[
 M\le \max_{\substack{I\subseteq\{1,\ldots,h\}\\ |I|\ge2}}
              \frac{\sum_{i\in I}S_i}{|I|+1}+o(T).
 \tag{2}
\]
For two paths this is \(\max(I_1,I_2)\le(S_1+S_2)/3+o(S_1+S_2)\). If their costs are balanced, each can retain at most two thirds of its root cost in the fixed limiting prefix, up to a lower order term. More generally, if all \(S_i\sim T/h\), (2) bounds the second-smallest agreement cost by \(T/(h+1)+o(T)\). Hence agreement extending beyond the fraction \(h/(h+1)\) of root cost on every path but one cannot persist at algebraic limits. There is also the elementary prefix estimate followed by Ridout's bound
\[
 M\le(1+o(1))\min_i S_i,
 \tag{3}
\]
under the same algebraic assumptions. This is stronger when the root costs are very unequal.

Indeed, agreement through cost \(I_i\) gives \(P_i-\alpha_i=O(2^{-I_i})\), since any continuation subtracts at most \(2^{-I_i}\). All but at most one errors are therefore \(O(2^{-M})\). Equation (1) and the positive lower bounds on the other coordinates give the same estimate for the remaining error, as \(M\le T\). The errors may have opposite signs. The estimate for the shortest denominator gives (3) by [Ridout's theorem](https://doi.org/10.1112/S0025579300001182), in its usual form for dyadic rational approximants to algebraic irrationals. Each root numerator \(p_i\) is odd, so the reduced denominator is genuinely \(2^{S_i}\).

## Subspace descent

Suppose (2) fails by at least \(\eta T\) along an infinite subsequence, for fixed \(\eta>0\). Consider any rational affine space \(V\) of dimension \(d\) that contains infinitely many of its endpoint vectors \((P_i)\), starting with \(V=\mathbb R^h\). The limit vector \(\alpha=(\alpha_i)\) lies in \(V\). The derivative of the product \(f(P)=\prod_i P_i\) at \(\alpha\) is nonzero on the tangent space of \(V\). Otherwise the derivative of \(\log f\) is zero there as well, and for all positive \(P\in V\) the tangent inequality gives
\[
 \log f(P)-\log f(\alpha)\le\sum_i(P_i-\alpha_i)/\alpha_i=0,
\]
contradicting (1).

If \(d\ge2\), choose a set \(I\) of \(d\) coordinate indices whose projection parametrises \(V\) affinely over \(\mathbb Q\). This is possible by selecting independent coordinate projections on its direction space. The derivative in these coordinates is an algebraic linear form \(\sum_{i\in I}\gamma_i(P_i-\alpha_i)\), with some \(\gamma_{i_0}\ne0\). On the integer vector
\[
 X_i=p_i2^{T-S_i}\ (i\in I),\qquad Z=2^T,
\]
use the following real linear forms:
\[
 Z,\qquad
 \sum_{i\in I}\gamma_i(X_i-\alpha_i Z),\qquad
 X_i-\alpha_i Z\quad (i\in I\setminus\{i_0\}).
\]
These \(d+1\) forms are independent since \(\gamma_{i_0}\ne0\). At the prime 2 use the independent coordinate forms \(X_i,Z\). By Taylor expansion on \(V\), the real product-derivative form divided by \(Z\) is \(O(2^{-T}+2^{-2M})\). The other \(d-1\) real difference forms divided by \(Z\) are \(O(2^{-M})\). Therefore the product of the absolute values of all the forms over the two places is
\[
 O\!\left(2^{\sum_{i\in I} S_i-(d+1)M}
       +2^{\sum_{i\in I}S_i-T-(d-1)M}\right).
 \tag{4}
\]
For the 2-adic calculation, \(|p_i|_2=1\), so the coordinate forms contribute exactly \(2^{-(d+1)T+\sum_{i\in I}S_i}\). To use primitive integer vectors, divide the vector by \(2^{T-\max_{i\in I}S_i}\). The last coordinate remains a power of two and an index attaining the maximum has odd coordinate, so this removes the entire common divisor. Homogeneity and the product formula for powers of two preserve (4). The primitive height is \(\asymp 2^{\max_{i\in I}S_i}\), since all the \(P_i\) stay bounded above and below by positive constants.

By the assumed failure of (2), the first term in (4) decays exponentially in \(T\). The second does as well, since \(\sum_{i\in I}S_i\le T\), \(d\ge2\), and \(M\ge\eta T\). The [\(p\)-adic Subspace Theorem](https://doi.org/10.1007/BF01220404) therefore puts the primitive endpoint vectors in finitely many proper rational linear subspaces. Pass to one that contains infinitely many. Intersecting its homogenised coordinates with \(Z=1\) and lifting back to \(V\) gives a proper rational affine space containing those endpoints. In detail the rational relation has the form \(a_0+\sum_{i\in I}a_iP_i=0\), with at least one \(a_i\ne0\), because vectors with \(Z\ne0\) cannot satisfy a nontrivial relation on \(Z\) alone. The projection was an affine parametrisation, so this decreases the dimension.

Iteration reaches dimension at most one. A rational affine point cannot have the irrational limit coordinates \(\alpha_i\). On a rational affine line, the derivative of the product along the line is nonzero at \(\alpha\), by the same tangent inequality. The one-variable mean value theorem and (1) give \(P_i-\alpha_i=O(2^{-T})\) for every coordinate. Along a further subsequence some fixed index has the shortest denominator, \(S_i\le T/h\). This gives an irrational algebraic coordinate dyadic approximations with error \(O(2^{-hS_i})\), contrary to Ridout. This contradiction proves (2).

Both prefix bounds also hold with the fixed defect in (1) replaced by a positive defect at most \(2^{-T+o(T)}\). In the proof of (2) this replaces \(M\) in the error bounds by \(M-o(T)\) and the term \(2^{-T}\) in (4) by \(2^{-T+o(T)}\), which preserve the exponential savings. For (3), a defect of that size is already negligible compared with the shortest dyadic denominator since \(\min_i S_i\le T/h\). Positivity is used when restricting the derivative to smaller affine spaces. The argument does not force the limits to be algebraic. Nor does convergence of moving root mantissas with unbounded odd coefficients by itself give a rational limiting product. Even the mantissas of \(3^e\), normalised by \(2^{\lfloor e\log_2 3\rfloor}\), are dense in \([1,2]\) by irrational rotation.
