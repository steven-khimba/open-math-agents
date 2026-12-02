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

For \(q\notin S\), the difference \(c_{S\cup\{q\}}^*-c_S^*\) consists of the terms seeing all targets in \(S\) but missing \(q\), times \(W'\). Compute \(G_{S\mid q}\) by the same path-union rule, excluding all paths through a \(q\)-supplying site. If no such choice exists, the difference vanishes. Otherwise it is a multiple of \(W'G_{S\mid q}\), which is a multiple of \(W'G_S\). Consequently

\[
 c_{S\cup\{q\}}^*\ne c_S^*
 \quad\Longrightarrow\quad
 W'G_{S\mid q}\le RB(\Omega_{S\cup\{q\}}+\Omega_S).
\]

Using \(W'L=RBT\), the necessary inequality is equivalently \(G_{S\mid q}\le (L/T)(\Omega_{S\cup\{q\}}+\Omega_S)\), entirely in terms of the forest multipliers. If the terms seeing \(S\) and missing \(q\) have a unique least 2-adic valuation, their signed sum is nonzero and the inequality is necessary.

More generally, if the full selected target set is \(V\) and \(RB(\Omega_S+\Omega_V)<W'G_S\) for every nonempty proper \(S\subset V\), all nonempty signed boundaries are equal. Their complements, the sums of evaluated terms containing every target of \(S\), are then also equal for all such \(S\). Inclusion–exclusion shows that the evaluated sum of terms with each nonempty proper target support is zero. A support with a unique least-valuation term rules out that case.

## Consequence for a set of repeated origins

Use the [shared input ledger](erdos1052-mixed-transfer-residue.md#a-common-budget-across-a-component) with external input \(I\), external output \(O\), omitted internal transfer product \(U\), and total dyadic cost \(C\). Choose a target subset independently at each participating origin. Then

\[
 \prod_i \frac{\lambda_{S_i}}{\Omega_{S_i}}
 \le \frac{2^C O U}{B_{\rm omit}} < 2 I U.                 \tag{5}
\]

An origin where no face inequality is used contributes a factor one, since \(R_iB_i=(W_i/D_{i0})A_i\ge1\). Use the same selected factors and direct factors here as in the input ledger. Multiplying (4) and taking the product of the \(R_iB_i\) gives (5). With all internal factors selected, including the direct factors, \(U=1\) even for components with self-returns.

When the origin prime itself is among the targets, \(G_S\) can force a lower bound from its own prime phase. For \(u=v_p(G_S)\le E\), the even integer \(D_0c_S^*\) is \(1\bmod p^u\), so \(\lambda_S\ge(p^u-1)/D_0\). This can use a large own-prime return on a path required to reach another target even if other own-prime returns lie elsewhere. A uniform bound still needs control of the face terms in (4). In particular if two targets lie in disjoint branches, omitting either target leaves the entire other branch in its face. The size estimate cannot generally replace the sum of those two contributions by their product.

The [exact replay](erdos1052-cross-transfer-residue.py) includes the disjoint roots \(13,37\) of \(31^2+1\), which supply 7 and 19. Their first-site gcd is one. The joint signed value is \(-102\), congruent to \(962\) modulo \(1064\), which includes the product \(7\cdot19\). In the nested \(3^{10}\) example, reaching 11 requires taking three copies of 3 along the same path. The joint modulus contains \(3^3\), even though the first site supplying 3 contributes only one copy.
