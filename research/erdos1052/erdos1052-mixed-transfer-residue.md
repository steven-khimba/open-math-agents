# A shared residue bound for mixed transfers

Let \(w=p^E\) be an odd repeated origin in a unitary perfect number. Set \(N=w+1\) and \(t=v_2(N)\). Select an odd direct transfer factor \(D_0\mid N\) supported on repeated primes, allowing \(D_0=1\). At each selected simple row \(v\), choose a factor \(D_v>1\) of its transfer to repeated primes. Both self-returns and cross-transfers may occur in the same factor. Write \(M\) for the number of selected simple sites and \(r\) for the number with no selected ancestor. Define

\[
 R=\frac{N}{D_0\prod_v D_v},\qquad
 g=\gcd_{v\text{ with no selected ancestor}}D_v.
\]

Use \(g=1\) for the empty selection. Let \(\lambda\) be the least absolute value of an integer in the simultaneous classes

\[
 c\equiv N/D_0\pmod g,\qquad c\equiv 2^t\pmod{2^{t+1}}.
 \tag{1}
\]

This gives a bound in terms of actual transfer factors, without restrictions on the number, sizes or movements of the receiving primes.

## The first selected sites determine the modulus

Retain the selected simple sites and their ancestors among the simple rows. Freeze the other transfers and unretained subtree roots at their exact values. Introduce a separate variable \(X_v\) at each selected site. The retained row has polynomial \(F_v=a_v X_v\prod_w F_w-1\) with positive even \(a_v\), using \(X_v=1\) at unselected vertices. For the retained root product \(F\), write \(WF(\mathbf D)=N\) with \(D_0\mid W\). Then \(c=(W/D_0)F(\mathbf 0)\) is nonzero and has 2-adic valuation \(t\). Every nonconstant monomial contains a variable from a first selected site. Its evaluation is therefore divisible by \(g\), giving (1).

When the fixed multipliers are known, the first modulus in (1) can be replaced by

\[
 \frac{W}{D_0}\gcd_{v\text{ with no selected ancestor}}
     \left(D_v\prod_{z\preceq v}a_z\right),                 \tag{2}
\]

where \(z\preceq v\) runs along the retained simple path through \(v\), inclusive. Each term containing its first selected variable \(X_v\) includes every multiplier on that path. The congruences remain compatible with this even modulus, since \(N/D_0\) has valuation \(t\). The primitive modulus \(g\) requires no knowledge of the frozen multipliers.

Let \(A\) be the coefficient of the product of all selected variables, equal to \(\prod_v a_v\) over the retained rows. If \(B\) is the abundance of those rows, telescoping gives \((W/D_0)A=RB\). Let \(P\) be the product of the multipliers \(a_v\) at and below the first selected sites among the retained rows. The [first-return coefficient estimate](erdos1052-first-return-frontier.md#a-gap-at-every-low-deficit-selection) uses a factor \(2/A_v\) at each first selected vertex, since its zero value is \(-1\). Their full subtrees are disjoint, so keeping their leading coefficients gives the factor \(2^r/P\). For the leading coefficients \(A_j\) of the private subtrees used in the branching estimate, this proves

\[
 \frac{P}{2^r}\lambda\exp\left(\frac12\sum_j A_j^{-1}\right)
 \le RB.                                                    \tag{3}
\]

In particular \(P\ge2^M\). A transfer frozen into a multiplier below the first sites also divides \(P\). For an empty selection take \(P=B=1\), and (3) follows from \(R=N/D_0\ge 2^t\). If every \(D_v\) is a power \(q^{h_v}\) of one other prime, \(g\) uses the least \(h_v\) at a **first** selected site. A smaller \(h_v\) below that frontier does not lower the modulus in the [single-receiver residue test](erdos1052-cross-transfer-residue.md).

## A common budget across a component

In a strongly connected component of repeated origins, let \(I,O,C\) be the external odd input product, external odd output product and total dyadic cost. Select any collection of internal factors using the rule above, and let \(U\) be the product of all the omitted internal factors, including omitted direct factors. Use \(i\) to index the origins, and let \(B_{\rm omit}\) be the abundance of the simple rows omitted from the retained forests. Then

\[
 \left(\prod_i\frac{P_i\lambda_i}{2^{r_i}}\right)
       \exp\left(\frac12\sum_{i,j}A_{ij}^{-1}\right)
 \le \frac{2^C O U}{B_{\rm omit}} < 2 I U.                 \tag{4}
\]

To see this, write \(w_i\) for the repeated prime powers. Valuation balance gives \(\prod_i R_i=I U\prod_i(1+1/w_i)\). Multiply by \(\prod_i B_i\) from (3). The repeated powers and retained simple rows account for all of the component's abundance except \(B_{\rm omit}\), so the right side is \(I U A_C/B_{\rm omit}=2^C O U/B_{\rm omit}\). The last inequality uses \(A_C<2\). With every internal factor selected, \(U=1\). More generally, an omitted factor frozen at a retained row below a first site contributes both to \(U\) and to \(P_i\), so it cancels from the bound. For instance, if we select only the self-returns, internal cross-transfers at the same rows are charged on both sides. A lower bound using only the number of marked sites discards this factor and the modular distances.

For a full selection write \(G=2^C O-I\) and \(N_{\rm ret}=\prod_i R_iB_i\). This is an integer because each factor equals \((W_i/D_{i0})A_i\). The retained origins and simple rows have abundance \(N_{\rm ret}/I\), so \(I+1\le N_{\rm ret}\le I+G\). Each retained row has size at least \(I/G\). If \(\prod_i\lambda_i\ge I\), then (4) and \(G<I\) force \(\sum_i(M_i-r_i)=0\): all selected sites are first sites. More generally, \(k\) nested sites force \(\prod_i\lambda_i\le 2^{-k}(I+G)\exp(-\tfrac12\sum_{i,j}A_{ij}^{-1})\).

## A cut below large self-returns

At an origin \(p_i^{E_i}\), fix a threshold \(u_i\ge1\). Start at every simple row sending at least \(u_i\) copies of \(p_i\) back to this origin. If there are any, select **all** the internal factors at those rows and their simple descendants. Then \(p_i^{u_i}\mid g_i\), even when transfers below these sites chiefly supply other primes. Since a direct internal factor \(D_{i0}\) is prime to \(p_i\), (1) forces \(D_{i0}c_i\equiv1\pmod{p_i^{u_i}}\). The integer \(D_{i0}c_i\) is even. Therefore

\[
 \lambda_i\ge\max\left(2^{t_i},\frac{p_i^{u_i}-1}{D_{i0}}\right).
 \tag{5}
\]

Use (5) for any origins with a nonempty threshold cut and (1) for the other origins. The omitted factors \(U\) include the internal transfers outside those descendant subtrees. Thus a large own-prime return near the top of a group carrying most of its internal supply forces either large external input or substantial internal transfer outside the cut. For fixed source and receiving bases, the [direct valuation bound](erdos1052-cycle-chains.md#bounded-exceptions-and-sublinear-exceptions) gives \(D_{i0}\ll E_i\). Indeed, each permitted receiving valuation is a fixed offset plus \(v_q(E_i)\), and the product of the \(q^{v_q(E_i)}\) over distinct q divides \(E_i\).

A cut may have first sites with disjoint prime supports, giving \(g=1\). Other cuts can have large omitted transfer \(U\). These cases still prevent a uniform bound on the component or on \(v_2(n)\).

The [exact replay](erdos1052-cross-transfer-residue.py) tests (2)–(5) on a local cyclic component with origins \(3^{10}\) and \(11^4\), self-returns at both origins, internal supply in both directions and outgoing factor 25. This component has a nontrivial external input and is a local example.
