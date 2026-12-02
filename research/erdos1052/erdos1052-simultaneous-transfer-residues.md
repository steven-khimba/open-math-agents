# Simultaneous residues for different receiving primes

Let \(N=p^E+1\) at an odd repeated origin, and select odd transfer factors at simple sites as in the [mixed transfer bound](erdos1052-mixed-transfer-residue.md). Fix an odd selected direct factor \(D_0\) of \(N\). Retain the selected simple sites and their ancestors. For each retained row let \(h_{v,q}\) be its selected exponent at receiving prime \(q\), and write its recurrence as

\[
 F_v=a_v\prod_q X_q^{h_{v,q}}\prod_{w\text{ child}}F_w-1,
 \qquad b_v=a_v\prod_q q^{h_{v,q}}.
\]

The coefficients \(a_v\) include all frozen factors and are even. For the retained root product \(F\), write \(WF(\mathbf q)=N\) with \(D_0\mid W\). Put \(W'=W/D_0\), \(L=\prod_v b_v\), and \(T=\prod_{v,q} q^{h_{v,q}}\). In the notation of the mixed bound, \(W'L=RBT\), where \(R=N/(D_0T)\) and \(B\) is the abundance of the retained simple rows.

## The product modulus and its ancestry refinement

Take a nonempty subset \(S\) of the selected receiving primes. For each nonempty \(J\subseteq S\), set the variables for \(J\) to zero and all others to their actual primes. Let \(c_J\) be \(W'\) times this evaluation. The signed sum

\[
 c_S^*=\sum_{\varnothing\ne J\subseteq S}(-1)^{|J|+1}c_J
 \tag{1}
\]

retains precisely the monomials missing at least one target in \(S\). Each \(c_J\) is \(W'\) times an odd integer, so \(v_2(|c_S^*|)=v_2(N)\) and \(c_S^*\ne0\).

For each \(q\in S\), take a site \(v_q\) with \(h_{v_q,q}>0\). Let \(P(\{v_q\})\) be the product of \(b_z\) over the union of their ancestor paths in the retained simple forest, including the sites. Define

\[
 G_S=\gcd_{(v_q:q\in S)} P(\{v_q\}).
\]

A term in the uncollected expansion is specified by an ancestor-closed set of rows whose multipliers are used. Its signed value at the actual primes is the product of their \(b_v\), with sign given by the subtrees terminated at \(-1\). A term seeing every target in \(S\) includes all the paths for some choice \((v_q)\). Conversely, a union of those paths is itself an allowable set of multipliers. Thus \(G_S\) is the gcd of the uncollected terms seeing every target in \(S\), and

\[
 c_S^*\equiv N/D_0\pmod{W'G_S}.                           \tag{2}
\]

If \(u_q\) is the smallest positive \(q\)-exponent at a first \(q\)-supplying site, then \(\prod_{q\in S} q^{u_q}\mid G_S\). A term seeing \(q\) has to pass through one such first site. This does not require the branches for different targets to overlap. The full gcd can be larger: reaching some other target may require additional \(q\)-contributions on the way, and fixed multipliers on those paths also count.

For computing \(G_S\) it suffices to take first sites for each individual target. Replacing a site by its first ancestor carrying that target shrinks the union of paths and gives a divisor of the former product. The gcd over first-site choices therefore equals the gcd over all choices.

## A bound from the trees removed by a face

For each nonempty \(J\subseteq S\), let \(\mathcal F_J\) consist of the first sites with any target in \(J\), and put \(r_J=|\mathcal F_J|\). Let \(L_J\) be the product of the \(b_v\) in the original retained forest at and below \(\mathcal F_J\). Its factors include transfers to other targets in those subtrees. Let \(\Phi_J=\tfrac12\sum_j A_{J,j}^{-1}\) be the private-subtree penalty after retaining only the \(J\)-sites and their ancestors.

The coefficient estimate gives

\[
 |c_J|\le W'L\frac{2^{r_J}}{L_J}e^{-\Phi_J}.
 \tag{3}
\]

Indeed, first freeze the targets outside \(J\) and fold any subtree containing no \(J\)-site at its actual root. Write \(W_J\) for the updated outside cofactor, \(A'_J\) for the new leading coefficient and \(P'_J\) for the product of new fixed multipliers at and below \(\mathcal F_J\). The [zero-evaluation argument with the full multiplier product](erdos1052-mixed-transfer-residue.md#the-first-selected-sites-determine-the-modulus) bounds the actual signed value by \((W_J/D_0)(A'_J/P'_J)2^{r_J}e^{-\Phi_J}\). In \(A'_J/P'_J\) all multipliers at and below the first sites cancel, including subtrees newly folded there. Every newly folded subtree outside those first-site subtrees contributes its actual root, which is at most the product of its original \(b_v\) by the successor recurrence. The same holds for roots moved into \(W_J\). Hence \(W_JA'_J/P'_J\le WL/L_J\), giving (3).

Let \(\lambda_S\) be the least absolute value in (2) with the required 2-adic class \(c\equiv 2^{v_2(N)}\pmod{2^{v_2(N)+1}}\). Combining (1) and (3),

\[
 \lambda_S\le RB\,\Omega_S,\qquad
 \Omega_S=\sum_{\varnothing\ne J\subseteq S}
               \frac{2^{r_J}T}{L_J}e^{-\Phi_J}.             \tag{4}
\]

One may bound each exponential by one for exact rational arithmetic. If \(T_J^{\rm out}\) is the selected transfer product outside the first \(J\)-subtrees and \(C_J^{\rm down}\) is their retained dyadic cost, then \(T/L_J\le 2^{-C_J^{\rm down}}T_J^{\rm out}\). Transfers to any target inside those subtrees are absorbed by the face bound. Every subset \(S\) uses the same direct factor \(D_0\) and the same original forest. In particular removing a low-transfer target from \(S\) does not restore its direct transfer to the source denominator.

## Changing the target set

The [exact-support theorem](erdos1052-exact-target-support.md) makes these comparisons unconditional whenever all required targets are reachable after pruning. The following gcd and size bounds determine the budget for such a comparison.

For \(q\notin S\), the difference \(c_{S\cup\{q\}}^*-c_S^*\) consists of the terms seeing all targets in \(S\) but missing \(q\), times \(W'\). Compute \(G_{S\mid q}\) by the same path-union rule, excluding all paths through a \(q\)-supplying site. If no such choice exists, the difference vanishes. Otherwise it is a multiple of \(W'G_{S\mid q}\), which is a multiple of \(W'G_S\). Consequently

\[
 c_{S\cup\{q\}}^*\ne c_S^*
 \quad\Longrightarrow\quad
 W'G_{S\mid q}\le RB(\Omega_{S\cup\{q\}}+\Omega_S).
\]

Using \(W'L=RBT\), the necessary inequality is equivalently \(G_{S\mid q}\le (L/T)(\Omega_{S\cup\{q\}}+\Omega_S)\), entirely in terms of the forest multipliers. If an odd number of terms seeing \(S\) and missing \(q\) attain the least 2-adic valuation, their signed sum has that valuation and the inequality is necessary. After division by the least power of two, the signs of those terms agree modulo two.

More generally, if the full selected target set is \(V\) and \(RB(\Omega_S+\Omega_V)<W'G_S\) for every nonempty proper \(S\subset V\), all nonempty signed boundaries are equal. Their complements, the sums of evaluated terms containing every target of \(S\), are then also equal for all such \(S\). Inclusion–exclusion shows that the evaluated sum of terms with each nonempty proper target support is zero. The same parity test on any proper support can rule out that case.

## The singleton-to-pair difference cannot cancel along an available path

At two evaluations, fix the targets outside a chosen set of variables to the same values, either zero or their actual primes. Change the chosen variables from zero to their actual primes. A row is reachable if its path from the root, including the row, has no site carrying a marker fixed at zero. At each reachable row \(v\), let \(Q_v\) be the product of its actual chosen prime powers. If at least one reachable row has \(Q_v>1\), then the increase in the absolute value of the forest product is at least

\[
 \prod_{v\text{ reachable},,Q_v>1}Q_v.                     \tag{6}
\]

If no such row exists, the evaluations are identical.

For the proof, every row gives an odd integer at both evaluations. A row at which a fixed zero is encountered has value \(-1\) independent of any chosen marker below it. At a reachable row with \(Q_v>1\), the old value is \(-1\). The new absolute value minus one is at least \(a'_v Q_v\prod_w |F_w^{\rm new}|-2\), where \(a'_v\ge2\) includes the nonzero fixed markers. This is at least \(Q_v\prod_w |F_w^{\rm new}|\). At a reachable row with \(Q_v=1\), let \(P_0,P_1\) be the old and new products of child absolute values. By induction the child absolute values are nondecreasing. If any increases, \(P_1-P_0\ge2\) since both products are odd. The parent absolute-value increase is at least \(a'_v(P_1-P_0)-2\ge P_1-P_0\). Expanding the product shows \(P_1-P_0\) is at least the product of the positive child increases, since every unchanged absolute value is at least one. Induction gives (6) at each changed root and then for their product. Where no chosen marker is reachable the actual signed value is unchanged.

For distinct targets \(q,r\), let \(Q_{q\mid r}\) be the total selected \(q\)-product at sites with no \(r\)-marker on or above them. In (1), the difference \(c_{\{q,r\}}^*-c_{\{q\}}^*\) is \(c_{\{r\}}-c_{\{q,r\}}\), the ordinary face values with \(r\) zero and \(q\) switched. It vanishes **exactly** when \(Q_{q\mid r}=1\). Otherwise it has absolute value at least \(W'Q_{q\mid r}\), as well as being a nonzero multiple of \(W'G_{\{q\}\mid r}\). In particular the two face bounds alone must satisfy

\[
 W'\max(Q_{q\mid r},G_{\{q\}\mid r})
 \le RB\left(\frac{2^{r_{\{r\}}}T}{L_{\{r\}}}e^{-\Phi_{\{r\}}}
            +\frac{2^{r_{\{q,r\}}}T}{L_{\{q,r\}}}e^{-\Phi_{\{q,r\}}}\right). \tag{7}
\]

Thus mutual vanishing for the pair \(q,r\) is equivalent to identical first-site sets for the two targets. More generally, all nonempty signed boundaries are equal **if and only if** every first marked site carries all selected targets. To prove necessity it suffices to check singleton-to-pair differences: if some first site carries \(q\) but misses \(r\), its path contains no \(r\), hence that difference is nonzero. For sufficiency, any nonconstant raw term passes through a first marked site and therefore contains all the targets. The former full-lattice equality test can thus be replaced by pairwise tests, and exact cancellation cannot mask a first site with only a proper subset of the targets.

In fact, the inclusion-minimal nonempty supports with nonzero **evaluated** term sum are exactly the inclusion-minimal target sets at first marked sites. Every nonconstant term contains such a target set. For a minimal set \(A\) at a first site, set all other targets to zero. All nonconstant surviving terms have support exactly \(A\), by minimality. Switching the \(A\)-markers on reaches that first site, so (6) makes their evaluated sum nonzero. In particular, if every support of size less than \(k\) has zero evaluated sum, each first marked site must supply at least \(k\) distinct targets.

## Non-cancellation for two targets

The same induction gives a relative bound. If a switch reaches any chosen marker, let \(K\ge2\) be the smallest reachable \(Q_v-1\). Then

\[
 |F^{\rm new}|-1\ge K(|F^{\rm old}|+1).                    \tag{8}
\]

At a switched row the old magnitude is one and the new magnitude minus one is at least \(2Q_v-2\ge2K\). The product of child magnitudes preserves the inequality if any one child satisfies it and the others have nondecreasing magnitudes at least one. At an unchanged row with a switched descendant, this gives \(P_1\ge KP_0+K+1\). With its fixed multiplier \(a'_v\ge2\),

\[
 |F_v^{\rm new}|-1\ge a'_vP_1-2
 \ge K(a'_vP_0+2)\ge K(|F_v^{\rm old}|+1).
\]

The product across roots preserves it by the same child-product argument.

Fix a target support \(A\) and set every target outside it to zero. Suppose every target of \(A\) is reachable with all of \(A\) on. For each \(q\in A\) let \(K_q\) be the least reachable \(q^{h_{v,q}}-1\), and order these as \(K_{(1)}\le\cdots\le K_{(s)}\), where \(s=|A|\). If

\[
 \sum_{i=1}^{s}\frac{2^{i-1}}{K_{(i)}}\le1,                \tag{9}
\]

then the sum of terms with exact target support \(A\) is nonzero. To see this, write \(F_B\) for the value with exactly the targets of \(B\subseteq A\) on. For a nonempty omitted set \(J\subseteq A\), choose \(q\in J\) attaining its largest \(K_q\). Monotonicity and (8) give \(|F_{A\setminus J}|\le |F_{A\setminus\{q\}}|<|F_A|/K_q\). Grouping omitted sets by their largest index in the ordering bounds the sum of the magnitudes of all proper-face terms by a quantity strictly below \(|F_A|\) under (9). The inclusion–exclusion sum that isolates exact support \(A\) therefore cannot cancel. For two distinct odd primes the two denominators are at least 2 and 4, respectively, and (9) holds. This covers all reachable two-target supports without an abundance condition on the pruned tree.

For higher supports there is also a sufficient test by leading-term dominance. Set the forbidden targets to zero, replace each resulting cut subtree by \(-1\), and keep the remaining numerical multipliers \(b_v\). Write \(L_v=b_v\prod_w L_w\) for the leading product and define positive surrogate values \(y_v=b_v\prod_w y_w-1\) on the remaining tree. For the sum \(D_v\) of the absolute raw term values, \(D_v=b_v\prod_w D_w+1\), so induction gives \(D_v\le L_v^2/(y_v+1)+1\le L_v^2/y_v\). This uses \(L_v\ge y_v+1\). Hence if the product over surviving roots of \(L_v/y_v\) is below two, the all-row term strictly dominates every other term combined. If every allowed target is reachable, the exact sum for their full support is nonzero. The original abundance bound supplies this condition when the forbidden subtrees are entire roots. Removing a subtree below a surviving row can increase the surrogate abundance.

## Consequence for a set of repeated origins

Use the [shared input ledger](erdos1052-mixed-transfer-residue.md#a-common-budget-across-a-component) with external input \(I\), external output \(O\), omitted internal transfer product \(U\), and total dyadic cost \(C\). Choose a target subset independently at each participating origin. Then

\[
 \prod_i \frac{\lambda_{S_i}}{\Omega_{S_i}}
 \le \frac{2^C O U}{B_{\rm omit}} < 2 I U.                 \tag{5}
\]

An origin where no face inequality is used contributes a factor one, since \(R_iB_i=(W_i/D_{i0})A_i\ge1\). Use the same selected factors and direct factors here as in the input ledger. Multiplying (4) and taking the product of the \(R_iB_i\) gives (5). With all internal factors selected, including the direct factors, \(U=1\) even for components with self-returns.

At an origin with \(Q_{q\mid r}>1\), one can instead use (7) as its lower bound for \(R_iB_i\). If the numerator of that bound is at least \(H^\beta\) and the parenthesised face factor at most \(H^\epsilon\), where \(H=2^CO\) and \(0\le\epsilon<\beta\), such an origin uses a factor of at least \(H^{\beta-\epsilon}\) of the budget. With full internal selection there are therefore at most \(1/(\beta-\epsilon)\) such origins. Their receiving primes may vary.

There is a separate size bound when the first sites must co-supply many targets. For a component in which each origin has at least one selected simple site, retain only the first selected sites and their ancestors, as well as the origins. Let \(U_1\) be the product of all internal transfer factors omitted by this smaller cut, and write \(D_v\) for the selected factor at each retained first site. The cancelled abundance has denominator dividing \(I U_1\). The [integer supplier cut](erdos1052-compressed-suppliers.md#the-integer-budget-between-components), covering the retained rows by paths from the first sites, gives

\[
 \sum_{v\text{ first}}\frac1{D_v}\ \,\ge\,\ \frac1{I U_1+1},
\]

since the path charge \(2/(x_v+1)\) is at most \(1/D_v\). If only nonempty supports of size \(k\) or larger survive, every \(D_v\) contains at least \(k\) targets. If the smallest possible product of such target powers at any of the first sites is \(Y\), then \(Y\le r_1(I U_1+1)\), where \(r_1\) is the number of first sites. This charges the arithmetic size of co-supply to external input or to the internal transfer below the cut.

When the origin prime itself is among the targets, \(G_S\) can force a lower bound from its own prime phase. For \(u=v_p(G_S)\le E\), the even integer \(D_0c_S^*\) is \(1\bmod p^u\), so \(\lambda_S\ge(p^u-1)/D_0\). This can use a large own-prime return on a path required to reach another target even if other own-prime returns lie elsewhere. A uniform bound still needs control of the face terms in (4). In particular if two targets lie in disjoint branches, omitting either target leaves the entire other branch in its face. The size estimate cannot generally replace the sum of those two contributions by their product.

The [exact replay](erdos1052-cross-transfer-residue.py) includes the disjoint roots \(13,37\) of \(31^2+1\), which supply 7 and 19. Their first-site gcd is one. The joint signed value is \(-102\), congruent to \(962\) modulo \(1064\), which includes the product \(7\cdot19\). In the nested \(3^{10}\) example, reaching 11 requires taking three copies of 3 along the same path. The joint modulus contains \(3^3\), even though the first site supplying 3 contributes only one copy.
