# Fixed-support bounds for consecutive supplier deletions

Use the path deletion in the [exact dyadic gap calculation](erdos1052-dyadic-gap.md#removing-a-whole-path). The origin set stays the same, the removed transfer is \(B>1\), and the odd input product changes from \(P\) to \(P'=PB\). Let \(\delta,\delta'\) be the exact positive gaps before and after the deletion, and let \(S\) be the affine offset for the removed path. The path identity and its gcd bound are
\[
 CB\delta=SP+S\delta+C\delta',\qquad
 B\gcd(P,B)\le4DS(P+D),\qquad D=\max(\delta,\delta').
\tag{1}
\]

## A growth bound even for incomparable transfer budgets

Suppose \(P\) and all the successive transfers \(B\) are supported on the same set of at most \(s\ge1\) primes. For a step indexed by \(i\), set
\[
 u_{i,q}=v_q(P_i)\log q,\qquad b_{i,q}=v_q(B_i)\log q,\qquad
 U_i=\sum_q u_{i,q},\qquad G_i=\sum_q\min(u_{i,q},b_{i,q}).
\]
Then \(u_{i+1,q}=u_{i,q}+b_{i,q}\), and (1) gives
\[
 U_{i+1}\le2U_i-G_i+C_i,\qquad
 C_i=\log\!\bigl(4D_iS_i(1+D_i/P_i)\bigr).
\tag{2}
\]
Here \(G_i\) is the old and new log valuation that overlaps at the same receiving primes. The coordinatewise monotonicity requires that the origin set stay fixed throughout the run.

First suppose all \(C_i\le C_*\), as when the exact gaps and offsets are bounded throughout the run. Set \(V_i=U_i+C_*\), so \(V_{i+1}\le 2V_i-G_i\). Fix \(\varepsilon=2^{-s-3}/s\). In a step with \(V_{i+1}\ge(2-\varepsilon)V_i\), one has \(G_i\le\varepsilon V_i\). Also \(\sum_q b_{i,q}=V_{i+1}-V_i\ge(1-\varepsilon)V_i\), so there is a prime \(q\) with
\[
 b_{i,q}\ge (1-\varepsilon)V_i/s>\varepsilon V_i.
\]
This prime must have \(u_{i,q}\le\varepsilon V_i\) before the step, by the overlap bound. For any of the next \(s\) steps, with index \(j\le i+s\), monotonicity gives
\[
 u_{j,q}\ge b_{i,q}\ge\frac{1-\varepsilon}{s2^s}V_j>\varepsilon V_j.
\]
Thus no prime can serve as the chosen prime for two such steps within a block of \(s+1\) steps. At least one step in each block has growth factor less than \(2-\varepsilon\). Summing the blocks by multiplication gives, after \(k\) deletions,
\[
 V_k\ll_s V_0\left[2(1-\varepsilon/2)^{1/(s+1)}\right]^k.
\]
The base is strictly less than two even if no two budgets \(P_i,B_i\) are comparable by divisibility. For a single prime, the comparable-budget estimate in the gap calculation gives the sharper factor \(3/2\) on the log budget when the gaps and offsets are bounded.

The argument also works with additive errors growing slowly relative to \(U_i\). Suppose \(C_i\le\gamma U_i\) throughout the run, where \(\gamma=\varepsilon/[8(s+1)]\). Now \(U_{i+1}\le(2+\gamma)U_i\), and any step with \(U_{i+1}\ge(2-\varepsilon)U_i\) has \(G_i\le(\varepsilon+\gamma)U_i\). The chosen prime has \(b_{i,q}\ge(1-\varepsilon)U_i/s\), and in the next \(s\) steps its accumulated relative mass is at least \((1-\varepsilon)/(s(2+\gamma)^s)>\varepsilon+\gamma\). Hence each block of \(s+1\) has total growth at most \((2+\gamma)^s(2-\varepsilon)<2^{s+1}\). This version covers runs in which \(D_i,S_i=P_i^{o(1)}\) uniformly as the input products tend to infinity.

## Bounded runs with fixed prime factors in the gap identity

Fix a finite set of primes \(\mathcal Q\) and an upper bound \(m\) on the number of removed rows per step. Suppose that \(P,B,\delta,\delta'\) and every path multiplier \(C_j\) are supported on \(\mathcal Q\). This includes bounded exact gaps by adding the prime factors of the possible gap values to \(\mathcal Q\). The multipliers include unselected successor factors, such as simple children outside the retained forest.

The expression for the offset is a sum \(S=\sum_{a=1}^{\ell}\sigma_a\) of \(\ell\le m\) positive monomials in the \(C_j\). Expand (1) using these monomials and divide by \(CB\delta\):
\[
 \sum_{a=1}^{\ell}\frac{\sigma_aP}{CB\delta}
 +\sum_{a=1}^{\ell}\frac{\sigma_a}{CB}
 +\frac{\delta'}{B\delta}=1.
\tag{3}
\]
The terms are positive \(\mathcal Q\)-units, meaning rational numbers whose numerators and denominators have all prime factors in \(\mathcal Q\). Each proper nonempty subsum is positive and less than one. The [Evertse–Schlickewei–Schmidt unit-equation theorem](https://annals.math.princeton.edu/2002/155-3/p04) therefore gives only finitely many ordered tuples of terms in (3), uniformly for the at most \(2m+1\) terms.

Taking the ratio of the two terms with any one \(\sigma_a\) gives \(P/\delta\), so this ratio belongs to a fixed finite set. Along a consecutive run, \(\delta'/P'\) is strictly smaller than \(\delta/P\), since the removed rows have abundance strictly greater than one. Thus \(P/\delta\) strictly increases, and the number of consecutive deletions under these conditions is uniformly bounded in terms of \(\mathcal Q\) and \(m\). The gaps themselves may grow when their prime support is fixed.

If the repeated support is fixed and the exact gaps are bounded, the same condition bounds \(P\) at every such step. Therefore a bounded-length removed path at arbitrarily large \(P\) with bounded exact gaps must contain a multiplier with an odd factor outside any prescribed fixed finite support. For a simple leaf this requires unselected simple children whose prime bases escape every fixed finite set. An actual terminal, with no simple children in the original group, cannot support such a step at arbitrarily large input weight.
Across a consecutive run with bounded gaps and bounded path length, this also counts distinct omitted children. Fix any finite set containing the repeated support, 2 and the possible prime factors of the gaps. Once \(P\) exceeds the bound for that set and path length, each step needs an unselected simple child outside the set in one of its multipliers. The same simple prime cannot serve twice. Its incoming column has a unique supplier, and the supplier is a row removed in that step. The removed rows are disjoint between successive deletions.
