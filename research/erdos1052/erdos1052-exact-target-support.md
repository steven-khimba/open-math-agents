# Non-cancellation of exact receiving-prime supports

Consider a finite forest with row recurrence

\[
 F_v=a_v\prod_q X_q^{h_{v,q}}\prod_{w\text{ child}}F_w-1,
\]

where \(a_v\) is a nonzero signed even integer, the labels \(q\) are distinct odd primes, and \(h_{v,q}\ge0\). Evaluate an active variable at its actual prime. The support of an uncollected term consists of the labels it uses, regardless of the prime factors frozen into its coefficient. For a set \(A\) of labels, let \(E_A\) be the signed evaluated sum of all terms with support exactly \(A\).

**Then \(E_A\ne0\) if and only if a raw term with support exactly \(A\) exists.** Equivalently, set every label outside \(A\) to zero. Each label of \(A\) must have a marked site whose path from the root, including the site itself, has no mark outside \(A\). This holds for both disjoint and nested supplier branches. In the nonzero case the sign of \(E_A\) is the sign of the ordinary evaluation with exactly \(A\) active.

Indeed, after setting the outside labels to zero, replace the first blocked sites and their subtrees by \(-1\). This prunes the forest and can change the signs of its multipliers. Each remaining term has support contained in \(A\). The union of one available ancestor path per label of \(A\) gives a term with support \(A\) precisely when all the labels are reachable. The empty support already has a nonzero odd value, so assume \(A\ne\varnothing\).

## Growth across several switched subtrees

Work in the pruned forest. Compare the evaluation with every label in \(A\) active to that with the labels of a proper subset \(B\subset A\) active. Let \(J=A\setminus B\). Mark a row as switched if it carries a label in \(J\), and let \(\mathcal F\) be the first switched sites on their paths. At each \(v\in\mathcal F\), let \(D_v\) be the product of the actual selected factors of **all** labels at and below \(v\) in the pruned forest. At all rows evaluation gives odd integers. Induction in the all-active evaluation gives an absolute value at least the product of selected factors in the subtree and, at its root, at least twice that product minus one. This follows from \(|bP-1|\ge |b|\,|P|-1\) and the even multiplier.

For \(v\in\mathcal F\), the old value is \(-1\). Thus, writing \(n,o\) for the new and old magnitudes at that site,

\[
 n-1\ge (D_v-1)(o+1).
\]

This inequality propagates upwards with the **product** of the changed children's factors. In fact if \(n_i\ge K_i(o_i+1)+1\) at the changed children, and the unchanged children retain their nonzero magnitudes, their new and old product magnitudes satisfy \(P_1\ge K(P_0+1)+1\) with \(K=\prod_i K_i\). Expand the product of the lower bounds, using both the term with all \(K_i(o_i+1)\) and the term with all ones. Multiplying by the unchanged factors can only increase the extra \(K+1\). At an unchanged parent of absolute multiplier \(a\ge2\),

\[
 |F^{\rm new}_v|-1\ge aP_1-2\ge K(aP_0+2)\ge K(|F^{\rm old}_v|+1).
\]

The product across roots satisfies the same bound. Hence, denoting the forest evaluations by \(F(A)\) and \(F(B)\),

\[
 |F(A)|-1\ge\left(\prod_{v\in\mathcal F}(D_v-1)\right)(|F(B)|+1). \tag{1}
\]

For each \(q\in A\) define \(\Pi_q=\prod_{v:h_{v,q}>0}(q^{h_{v,q}}-1)\) over reachable sites. All factors of each missing label lie at or below \(\mathcal F\). Using \(\prod_j d_j-1\ge\prod_j(d_j-1)\) for integers \(d_j\ge2\), the product in (1) is at least \(\prod_{q\in J}\Pi_q\). Therefore the sum of magnitudes of all proper-face terms in the inclusion–exclusion formula for \(E_A\) is less than

\[
 |F(A)|\sum_{\varnothing\ne J\subseteq A}\prod_{q\in J}\Pi_q^{-1}
 = |F(A)|\left(\prod_{q\in A}(1+\Pi_q^{-1})-1\right).     \tag{2}
\]

This estimate uses all marked sites rather than just the smallest first-site factor. In particular it works when no ordering of individual switches can reach the labels one by one.

## Forcing the sites with a unique occurrence

If a label occurs at exactly one reachable row, every term with full support \(A\) must use that row's multiplier and all multipliers on its ancestor path. Force the union of these paths for every label with a unique occurrence. Their contribution is a nonzero signed product \(P\). Any selected label on these paths is now satisfied. Freeze those labels at their actual values everywhere else, and let \(A'\) be the labels still required. The children just outside the forced paths and the untouched roots form a residual forest. Forcing a multiplier means choosing its product term in the recurrence, so the exact-support sum of the original forest is \(P\) times the exact-\(A'\) sum in the residual forest.

If \(A'=\varnothing\), this residual sum is an ordinary evaluation, which is odd and nonzero. Otherwise each remaining label has at least two reachable occurrences. It had at least two to start with, and none lies on the forced paths, since any label on those paths was already satisfied. Removing the forced rows splits the remaining rows into subtrees without removing any of those occurrences or blocking their paths. Thus \(\Pi_q\ge(q-1)^2\) in the residual forest. The product in (2) satisfies

\[
 \prod_{q\in A'}(1+\Pi_q^{-1})
 \le\exp\left(\sum_{q\in A'}\frac1{(q-1)^2}\right)
 <e^{1/2}<2.
\]

Here \(\sum_{j\ge1}1/(2j)^2<1/2\), since \(\sum_{j\ge2}j^{-2}<\sum_{j\ge2}(j(j-1))^{-1}=1\). The bound is uniform in the number and sizes of the target primes. Equation (2) proves non-cancellation and gives \(|E_A|\ge(2-e^{1/2})|P F_{\rm res}(A')|\), with \(F_{\rm res}\) the residual forest. It also gives the sign of \(P F_{\rm res}(A')\). Forcing a multiplier replaces a row value \(x-1\) by \(x\), where \(|x|\ge2\), so the signs of the rows and their parent products agree with those of the ordinary full evaluation, by induction. These conclusions also hold when the forced paths already satisfy all labels.

## Using the result in the component budget

For the [simultaneous signed residues](erdos1052-simultaneous-transfer-residues.md#changing-the-target-set), the adjacent difference \(c^*_{S\cup\{q\}}-c^*_S\) sees all of \(S\) and omits \(q\). Treat \(q\) as forbidden and freeze the other labels outside \(S\) at their actual values. The theorem shows that the difference is nonzero exactly when each target in \(S\) has an available path avoiding \(q\). Thus the restricted gcd bound in that note applies to every adjacent comparison with such paths, at any target count. The lower bound from the forced and residual forest can be used alongside the gcd lower bound.

At each origin this produces a lower bound on its share \(R_iB_i\) of the [shared input ledger](erdos1052-simultaneous-transfer-residues.md#consequence-for-a-set-of-repeated-origins). The argument removes exact cancellation as an escape for an adjacent comparison. It still allows a comparison to have no available path, or to have face bounds large enough to pay for its nonzero difference. Those alternatives still need uniform control to bound \(v_2(n)\).

One can charge a proper support directly. Let \(V\) be the entire selected target set at the origin and \(A\subsetneq V\) a nonempty reachable support. Compute \(G_A^{\rm cut}\) by the path-union gcd in the simultaneous residue note, using only paths that avoid markers outside \(A\). Then \(W' E_A\) is a nonzero multiple of \(W'G_A^{\rm cut}\). Its inclusion–exclusion formula uses only the ordinary faces with zero sets \(V\setminus B\) for \(B\subseteq A\). Applying their bounds gives

\[
 \frac{W'G_A^{\rm cut}}
 {\displaystyle\sum_{B\subseteq A}
  \frac{2^{r_{V\setminus B}}T}{L_{V\setminus B}}e^{-\Phi_{V\setminus B}}}
 \le RB.
\]

These lower bounds may be used one per origin in the same component budget, even when source and receiving bases vary.

## A component polynomial with a zero residue class

One can avoid an unknown least residue by making the repeated origins themselves roots of a single forest. Retain all the simple rows in their groups. At every physical row, including those roots, mark any selected internal factors and freeze all other repeated output. The same row recurrence applies, with the original even factor at the repeated root. Let \(T\) and \(U\) partition all internal transfers with multiplicity, including direct factors and self-returns. Let \(O\) be the entire outgoing product to outside repeated bases, \(I\) the entire incoming product from outside the component, including the binary origin, and \(C\) the total dyadic cost of the retained physical rows. Exact column balance and the leading product give

\[
 F(\mathbf q)=\prod_i p_i^{E_i}=IUT,\qquad
 L=2^C O U T.
\]

For a nonempty selected target subset \(S\), compute \(M_S\) by the path-union gcd, using the full selected factor at each included row and discarding the frozen factors. If a row co-supplies several targets, a term using that row contains all of them. Every term containing \(S\) is divisible by \(M_S\), and \(M_S\mid T\). The signed boundary \(c_S^*\) is therefore zero modulo \(M_S\). It is odd by inclusion–exclusion of odd face values, so it is a nonzero multiple of \(M_S\). Equations (3)–(4) of the simultaneous residue note now give

\[
 M_S\le |c_S^*|\le 2^COU\sum_{\varnothing\ne J\subseteq S}
                         \frac{2^{r_J}T}{L_J}e^{-\Phi_J}.
\]

In particular there is no least-residue parameter in this component inequality. A large path modulus must be paid for by external or omitted input or by the terms left outside a target's first-site subtrees. Separate target branches can make those terms large, so the disappearance of the residue parameter alone does not give a uniform bound.

The [exact replay](erdos1052-cross-transfer-residue.py) checks the general result against raw term expansion, including the forced-path reduction and the subtree growth product.
