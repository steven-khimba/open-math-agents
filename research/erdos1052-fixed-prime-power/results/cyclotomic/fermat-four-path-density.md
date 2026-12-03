# A density restriction for four high Fermat descents

At a pure uncharged step on a high descending path for a fixed \(3\)-power core, write \(p+1=2^g p'\), where \(p,p'\) are ordinary primes and the path vertices are \(1\pmod3\). Then \(g\) is odd. If both vertices exceed 23, a continuing pure high vertex has neither residue 0 nor residue \(-1\) modulo any prime in
\[
  \mathcal P=\{5,7,11,13,17,19,23\}.
\]
The first residue is excluded by primality. The second would make that small prime divide \(p+1\), whereas the only odd factor at a pure high step is the high successor \(p'\). Thus the primes in \(\mathcal P\) need not be fixed in the core. For finite-prefix applications, use the restriction \(-1\) only where the following pure high step exists. Unrestricted final endpoint data can be treated as one extra exceptional step.

## Weighted bound for pure gap words

A valid state is the tuple of the current residues in \(1,\ldots,p-2\) for each \(p\in\mathcal P\). There are \(N=7{,}952{,}175\) states. For a positive odd gap \(g\), the current tuple \((r_p)\) maps to \((2^{-g}(r_p+1)\bmod p)\), when the resulting tuple is valid. Give such a transition weight \(u^g\), where \(u=16/19\). Let \(A\) be the nonnegative operator whose application to a vector sums these weighted transitions.

The [replay](check_fermat_four_path_density.cpp) bounds \(A\) on nonnegative vectors by an explicit positively homogeneous, monotone operator \(B\). It keeps gaps through 61 and replaces each coefficient by a rational upper bound of denominator \(S=10^9\). Starting at \(w_0=S\), it sets \(w_{g+1}=\lceil 16w_g/19\rceil\), so \(w_g/S\ge u^g\). The weight of all omitted odd gaps is at most \(\lceil361w_{63}/105\rceil/S\), since their exact weight sum is \(u^{63}/(1-u^2)\). The replay multiplies this bound by the largest coordinate of the input vector, regardless of which large gaps are possible. It uses integer ceilings and wide accumulators throughout.

Run the replay with
\[
\texttt{c++ -O3 -std=c++17 check\_fermat\_four\_path\_density.cpp -o /tmp/four-path}
\]
and then run the compiled program. It checks all \(N\) states and \(91{,}593{,}600\) stored transitions. The exact output gives \(m=76\), \(b_m=976{,}198{,}722/10^9\) and \(\sum_{j=0}^{m-1}b_j=253{,}399{,}513{,}918/10^9\) as upper bounds for the contraction and block sum.

For a vector of ones, the replay computes upper bounds \(b_j\) on the largest coordinate of \(B^j\mathbf1\). It certifies a strict contraction \(b_m<1\). By monotonicity and homogeneity,
\[
 A^{km+j}\mathbf1\le B^{km+j}\mathbf1\le b_m^k B^j\mathbf1.
\]
Thus at each start state the total weight of all finite valid walks, including the empty walk, is at most \(\sum_{j=0}^{m-1}b_j/(1-b_m)\). Summing over the \(N\) possible start residues gives a fixed bound \(K\).

A signed \(n\)-bit prefix of \(-p\) reads successive pure gaps as positions of its 1 bits, beginning at bit zero. When an indefinitely pure high descent supplies the prefix, its last visible gap word has total length at most \(n-1\). Every such word contributes weight at least \(u^{n-1}\), hence the number of possible prefixes is at most \(K(19/16)^{n-1}\). Counting words from more than one start state only enlarges the bound.

## Consequence for side products

Suppose four of the ordinary children of a charged Fermat root give indefinitely pure high descents in the \(2\)-adic limit. Let \(D\) be the odd product of all other children, and let \(J\) be the root's 3-charge. The signed child residues \(x_i=-p_i\) satisfy \(3^J D\prod_i x_i=1\) in the limit. The possible fourfold prefix products occupy at most a fraction
\[
 K^4\left(\frac{130321}{131072}\right)^{n-1}
\]
of the odd residues modulo \(2^n\), since \((19/16)^4/2=130321/131072<1\). Inverting the prefixes and multiplying by \(3^{-J}\) preserves this bound for \(D\). Therefore the odd \(D\) compatible with four such paths form a set of upper natural density zero. The same argument applies when a fixed number of steps on each path have bounded odd attachments, since those steps and the adjacent endpoints contribute a finite weight multiplier as in the [three-path count](fermat-two-children.md).

This bound applies to the distribution of admissible side products. An individual prescribed side product can lie in the exceptional set.
