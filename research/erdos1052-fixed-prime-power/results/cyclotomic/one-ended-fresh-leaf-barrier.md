# A real-limit fresh-leaf barrier on one-ended prime components

Let an infinite ordinary supplier component be exhausted by the finite descendant subtrees of a single upward spine \(p_0<p_1<\cdots\). At a spine step there may be arbitrarily many ordinary side subtrees, each finite. All ordinary primes are distinct, ordinary suppliers are unique, and the total repeated-prime charge is finite. Assume the infinite component gain is rational. This holds, for example, for a rational-gain limit forest with this sole infinite component and finitely many other finite components.

Discard an initial segment so all charge occurs in the exhausted portion. Let \(B_n\) be the complete dyadic span below \(p_n\), and let \(J\) be the stable charge below \(p_n\). Ordinary cancellation gives the finite gain \(2^{B_n}q^J/p_n\). Thus \(p_n/2^{B_n}\) decreases to a positive rational value \(A/D\), where \(\gcd(A,D)=1\). Put \(M=D_{\rm odd}\). A pending leaf at \(p_n\) is a leaf of a side subtree that attaches strictly above \(p_n\), and \(L_n\) is the smallest such leaf label, or \(\infty\) if there is none. For large \(n\) all pending leaves are neutral Mersenne primes.

The conclusions are as follows.

1. If \(L_n\ge128M^2p_n\) at a sufficiently late endpoint, its next step is pure unary and its multiplier is at most \(4M\). A bounded integer deficit at such an endpoint determines the actual next gap exactly.
2. If \(M>1\), put \(G=\operatorname{ord}_M(2)\). Suppose there is a prime \(s\mid M\) with \(v_s(2^G-1)=v_s(M)\), as happens when the largest prime divisor of \(M\) is non-Wieferich to base 2. At every sufficiently late endpoint,
   \[
   L_n\le 128M^2\,2^{(s-1)G}p_n .\tag{1}
   \]
   This is independent of the number and spans of side subtrees. In particular a pending side leaf must already exist at a bounded multiplicative distance above the current spine prime.
3. For any \(M\), if the currently attaching side subtree contains the smallest pending leaf, that leaf is less than \(128M^2p_n\). Hence a one-ended component with rational gain cannot have single Mersenne leaves joining in increasing exponent order with \(k_{j+1}\ge(2+\varepsilon)k_j\) and total spine shift span before the \(j\)-th join \(o(k_j)\).

## Exact positive defect and the fresh-leaf bound

Write \(D=2^rM\). For \(B_n>r\) take the positive integer defect
\[
 \delta_n=M p_n-A2^{B_n-r}.
\]
It is odd and coprime to \(M\). Write \(\rho_n\) and \(\rho\) for the gain below \(p_n\) and the limiting gain of the component. Then \(\delta_n=M p_n(1-\rho_n/\rho)\).

The later spine gains, excluding \(p_n\), have product at most \(p_n/(p_n-1)\). Indeed \(p_{n+j}\ge1+2^j(p_n-1)\), and the gains for this smallest possible doubling path telescope. All later side subtree gains together have logarithm at most \(8/L_n\): cover them by upward paths from the distinct Mersenne leaves and use geometric doubling of a label minus one. Explicitly if \(L_n=2^k-1\), the reciprocal sum of the paths is at most \(\sum_{j\ge k}2/(2^j-2)<8/L_n\). Hence
\[
 0<\delta_n\le M(1+8p_n/L_n).\tag{2}
\]
All terms involving \(1/L_n\) mean zero when there is no future side subtree.

At the next step let \(C\) be the product of attached side root labels and let \(S\) be the dyadic span of their subtrees. Use \(C=1,S=0\) for no attachment, and put \(b=v_2(p_{n+1}+1)\). Thus
\[
 p_{n+1}=2^b C p_n-1,\qquad B_{n+1}=B_n+b+S,
\]
so the exact defect recursion is
\[
 \delta_{n+1}+M
 =2^bC\left[\delta_n-A2^{B_n-r}(2^S/C-1)\right].\tag{3}
\]
The bracket uses the gain of the attached neutral side subtrees. By the same path-cover bound, this gain differs from 1 by at most \(16/L_n\) for large \(L_n\).

Take \(K_M=128M^2\) and suppose \(L_n\ge K_Mp_n\). Then \(\delta_n\le M\) by (2) and integrality. The bracket in (3) is at least \(1-16M/K_M\), since \(A2^{B_n-r}< M p_n\). On the other hand, \(L_{n+1}\ge L_n\) and \(p_{n+1}<2^bCp_n\), so (2) bounds the left side of (3) above by \(2M+(8M/K_M)2^bC\). It follows that
\[
 2^b C(1-24M/K_M)\le2M,\qquad 2^b C\le4M.
\]
Any attaching side subtree has a root at least as large as one of its leaves, so an attachment would give \(C\ge L_n>4M\). Thus the edge is pure. Another use of (2) gives \(\delta_{n+1}\le M+32M^2/K_M<M+1\), so \(\delta_{n+1}\le M\) even when the next endpoint does not itself meet the fresh-leaf threshold. This proves the first assertion and the leaf-size statement in the third. For its stated geometric example, the spine log size before the \(j\)-th join is at most a fixed constant plus \(\sum_{i<j}k_i+o(k_j)\), which is at most \(k_j/(1+\varepsilon)+o(k_j)\). The attaching leaf eventually exceeds the permitted constant multiple.

## Binary periodicity and a fixed divisor

When the fresh-leaf threshold holds, the pure next edge has
\[
 \delta_{n+1}=2^b\delta_n-M,\qquad 1\le\delta_n,\delta_{n+1}\le M.
\]
This determines \(b\) uniquely as the first positive integer with \(2^b\delta_n>M\). For \(M>1\) the fraction \(x=\delta_n/M\) is in \((0,1)\), reduced, with odd numerator. The deterministic gaps give the positions of successive ones of its binary expansion: this is the doubling map modulo 1, advanced to its next crossed integer. The expansion has exact bit period \(G\). The digit immediately before the present phase is 1, because doubling a reduced residue and subtracting the odd modulus is the only way to produce an odd numerator. Thus each full bit period from an endpoint ends at a mark and is a complete gap block of span \(G\).

The repeated gap block acts on the actual prime by \(p\mapsto2^G p-C_0\), where \(C_0=(2^G-1)x\) is an integer. When \(v_s(2^G-1)=v_s(M)\), this block acts modulo \(s\) as the nonzero translation by \(-C_0\). Starting above \(s\), one of the first \(s-1\) repeated block endpoints is a proper multiple of \(s\). The fixed-divisor hypothesis holds at the largest non-Wieferich prime divisor \(s\) of \(M\) when that prime is largest among *all* prime divisors: orders at smaller prime powers are prime to \(s\), and lifting the base-2 order at \(s\) gives precisely \(v_s(M)\) in \(2^G-1\).

If \(L_n>K_M2^{(s-1)G}p_n\), induction follows the deterministic pure gaps over those block spans. At each intermediate endpoint its label is less than the initial \(p_n\) times 2 to its cumulative bit span, and the pending side set has not changed. Hence the fresh-leaf threshold continues to hold until the forbidden endpoint. This proves (1).

A weaker bound is available without a fixed divisor. One may use the starting prime \(p_n>M\) itself, iterate until \(2^{jG}\equiv1\pmod{p_n}\), and apply the affine block formula over \(j=\operatorname{ord}_{p_n}(2^G)\) blocks. The corresponding upper ratio is \(K_M2^{jG}\). If \(M=1\), a sparse endpoint always has \(\delta_n=1\), forcing unit gaps; use \(G=1\) and the same prime-period argument.

## The power-5 denominator for the Wall core

For the core \(5^4\), suppose escaping exponents satisfy \(a\equiv2\pmod4\), so the binary seed consumes at least one unit of 5-charge. The stabilized charge \(J_{\rm total}\) is at most 3. It is at least 1 because the core seed forces \(313\to157\to79\), with \(79+1=16\cdot5\). If the unique infinite component is as above and the finite complementary terminal product \(P_F\) is either 1 or 313, then the limiting ordinary gain \(625/313\) gives
\[
 \lambda=\frac{2^{B_F}\,313}{P_F\,5^{4-J_{\rm total}}}.
\]
Here \(B_F\) is the dyadic span of the finite complementary forest. In both cases \(M=5^f\) for \(f=4-J_{\rm total}\in\{1,2,3\}\). The theorem thus applies regardless of how many side leaves attach to the infinite component.

A shorter fixed-period obstruction is available in this 5-power case. After all charges and the at most one ordinary supplier of 3, pure gaps are odd and their endpoints avoid residues 0 and 4 modulo 5. For \(f\ge2\), 2 generates the units modulo \(M\), and \([5M/8,3M/4)\) contains a unit. The periodic binary orbit therefore includes the cyclic pattern 101, giving an even gap 2. A full bit period starting at a mark realizes every cyclic gap, so it is already impossible to follow its full span \(G=4\cdot5^{f-1}\). Consequently one may use the pointwise ratio \(K_M2^G\) instead of (1). For \(f=1\), the cyclic gaps are 1 and 3. Starting from residue 1, 2 or 3 modulo 5, a repeated alternating sequence of those gaps has a forbidden residue by its next step after bit span 8 at the latest. Indeed residue 3 cannot take a gap 1, residue 2 must take gap 1 to reach 3, and residue 1 stays at 1 on gap 1 but moves to 2 on gap 3. This gives the pointwise ratio \(128\cdot25\cdot2^8\). These estimates do not require a fixed number of leaves, but they do use the specified one-ended structure and complementary denominator.

## A deadline for finitely many pending side subtrees

At an endpoint \(p_n\) after all charges, select any finite collection \(\mathcal U\) of neutral side subtrees that attach strictly after \(p_n\). Let \(S_{\mathcal U}\) be their total dyadic span, \(P_{\mathcal U}\) their terminal product, and \(L_{\neg\mathcal U}(n)\) the smallest pending leaf outside those subtrees, or infinity if none. The definition permits selecting some siblings at a future merge without selecting its other siblings. Write the original mantissa with odd numerator and denominator as \(\lambda=A2^{-r}/M\), now allowing \(r\in\mathbb Z\); the exponent change merely moves any dyadic part of the numerator into \(r\). Define the tilted rational target
\[
 \lambda_{\mathcal U}
 =\lambda\frac{2^{S_{\mathcal U}}}{P_{\mathcal U}}
 =\frac{A_{\mathcal U}2^{-r_{\mathcal U}}}{M_{\mathcal U}}.
\]
Take \(A_{\mathcal U},M_{\mathcal U}\) coprime odd positive integers. Then \(A_{\mathcal U}\mid A\), \(M_{\mathcal U}\le M P_{\mathcal U}\), and \(r_{\mathcal U}=r-S_{\mathcal U}\).

There is a positive integer \(T_{\mathcal U}\) satisfying
\[
 T_{\mathcal U}\le M_{\mathcal U}\bigl(2\max(A_{\mathcal U},M_{\mathcal U})+1\bigr)
\]
with the following property. If
\[
 L_{\neg\mathcal U}(n)>128M_{\mathcal U}2^{T_{\mathcal U}}p_n,
\]
then some selected subtree attaches at a step whose preceding endpoint \(p_m\) satisfies
\[
 B_m-B_n\le T_{\mathcal U},\qquad p_m\le2^{T_{\mathcal U}}p_n.
\]
This is a deadline on the cumulative spend before the attachment. The shift at the attaching step may itself be large. The result holds for all sufficiently late starting endpoints with \(B_n>r\) and \(p_n\) large enough for the path-cover constants. Those lower requirements on the starting endpoint are independent of \(\mathcal U\). If the collection is empty, the same statement is read as exclusion of the displayed fresh-leaf gap, giving the no-Wieferich pointwise bound from the [exact quotient orbit](exact-seed-denominator-walk.md#extension-to-any-fixed-positive-rational-coefficient).

To prove the deadline, use the rational target gain \(\rho'=\rho P_{\mathcal U}/2^{S_{\mathcal U}}\), where \(\rho\) is the original limit gain. Before the first selected attachment, the actual gain below \(p_m\) stays strictly below \(\rho'\). The omitted factors of \(\rho'\) are all the subsequent spine gains, even at and after selected attachments, together with the gains of all still pending, unselected side subtrees. In particular removing a selected side gain does not remove any spine factor. Real spine labels still grow at least as fast as the pure doubling path. The path-cover proof of (2) therefore applies up to, but excluding, the first selected attachment, with \(M_{\mathcal U}\) and with the smallest unselected pending leaf at the current endpoint. Each step that stays before the first selected attachment obeys (3) with the tilted rational parameters and its actual side product, consisting entirely of unselected side roots. Even the weaker threshold \(L\ge128M_{\mathcal U}p_m\) at the preceding endpoint gives \(\delta_m\le M_{\mathcal U}\) by (2). The comparison of (2) and (3) then gives \(2^bC\le4M_{\mathcal U}\), so an attachment before the first selected one is impossible: its unselected side root product would be at least \(L\). Thus the step is pure. Write \(b_0\) for the next predicted gap, the least positive \(b_0\) with \(2^{b_0}\delta_m>M_{\mathcal U}\). If the actual gap is \(b=b_0+j\) with \(j\ge1\), put \(\delta_0=2^{b_0}\delta_m-M_{\mathcal U}\in[1,M_{\mathcal U}]\). The exact pure recursion gives
\[
 \delta_{m+1}-M_{\mathcal U}
 =2^j\delta_0+(2^j-2)M_{\mathcal U}\ge2^j.
\]
But (2) makes this difference at most \(8M_{\mathcal U}2^b p_m/L\), which is at most \(2^j/16\) if \(L\ge128M_{\mathcal U}2^{b_0}p_m\). Shorter gaps than \(b_0\) violate positivity. Under this threshold the actual gap therefore equals the prediction, even when the candidate actual gap might have overshot the remaining time window.

For clarity, the synthetic orbit yields the stated bound on \(T_{\mathcal U}\) uniformly even when the chosen collection varies with the starting endpoint. For coprime positive \(a,m\) with \(m>1\) odd, use \(u_z=\lceil a2^z/m\rceil\) for \(z\ge1\). At the first integer \(z\ge1\) with \(a2^z/m>1\), the real quotient is at most \(\max(2,2a/m)\). If its ceiling is even, the correction \(m u_z-a2^z\) is an even integer at least 2. At the first doubling crossing of that correction over \(m\), the ceiling becomes odd, and the total doubling multiplier is less than \(m\). Thus the first odd ceiling greater than 1 is at most \(2\max(a,m)+1\). For \(m=1\) use \(u_z=a2^z+1\), whose first value is at most \(2a+1\).

Choose a prime divisor \(s\) of this first odd value. At exponent increments \(G=\operatorname{ord}_m(2)\) (use \(G=1\) when \(m=1\)), the quotient obeys a fixed affine permutation modulo \(s\). The value is divisible by \(s\) again at increments of a period \(T\le sG\). At any already odd quotient greater than 1, the next strictly later divisible value lies within \(T\) bits and is composite. A pure step with bounded integer defects starts at an odd quotient and moves to its next odd quotient, without skipping any of them, as proved in the [exact denominator walk](exact-seed-denominator-walk.md#extension-to-any-fixed-positive-rational-coefficient). Taking \(a=A_{\mathcal U}\) and \(m=M_{\mathcal U}\) gives \(T=T_{\mathcal U}\) with the asserted size bound. At the actual starting index \(B_n-r_{\mathcal U}\ge1\), freshness identifies the spine prime as one of these odd quotients, so there is no need to wait for the synthetically chosen initial phase.

Finally, while following pure steps of cumulative span \(h\le T_{\mathcal U}\), the label is at most \(2^h p_n\) and the minimum unselected leaf has not fallen. Every predicted outgoing gap \(b_0\) up to the forbidden exponent has \(h+b_0\le T_{\mathcal U}\), so the deadline hypothesis supplies precisely the strengthened threshold for that prediction. The exact gaps therefore persist until a selected attachment or the forbidden exponent. The latter is impossible by primality, proving the deadline. In particular, if \(\mathcal U\) consists of one pending single-leaf side subtree with label \(\ell\), the exponent deadline is \(O_{A,M}(\ell^2)\) because \(P_{\mathcal U}=\ell\). A very distant next unselected leaf cannot indefinitely postpone that selected attachment.

### Uniform synthetic divisors for high selected subtrees

When every selected subtree has a large enough least leaf, the exponent deadline has a sharper dependence on the selected collection. The neutral path-cover estimate gives \(\rho(\mathcal U)\to1\) uniformly in the number and spans of the selected subtrees as the least selected leaf tends to infinity. Choose a fixed binary exponent \(s\ge1\) such that \(\lceil A2^s/M\rceil\) is odd and exceeds 1 if \(M>1\). Such an \(s\) exists by the quotient-crossing proof above. If \(M=1\), take any fixed \(s\ge1\) and use the odd value \(A2^s+1\). At synthetic exponent \(z_*=S_{\mathcal U}+s\), the real quotient for the tilted target is exactly
\[
 \frac{A_{\mathcal U}2^{z_*}}{M_{\mathcal U}}
 =\frac{A2^s}{M}\rho(\mathcal U).
\]
For every nonempty selected collection with sufficiently high leaves, its ceiling is the fixed chosen odd value: when \(M>1\) the original quotient is nonintegral with a fixed positive margin, and when \(M=1\) the factor \(\rho(\mathcal U)>1\) creates the extra unit. Hence a fixed prime divisor of that chosen value works for all such collections. Actual starting exponents are at least \(z_*\) once \(B_n-r\ge s\), a condition independent of \(\mathcal U\). The deadline can therefore use
\[
 T_{\mathcal U}\ll_{A,M}\operatorname{ord}_{M_{\mathcal U}}(2),
\]
with order 1 for modulus 1.

For selected singleton Mersenne leaves with distinct exponents \(k_i\), their terminal primes are coprime to \(M\) when the selected leaves are sufficiently high. Since \(M_{\mathcal U}\mid MP_{\mathcal U}\), its order divides the least common multiple of the order for \(M\) and the \(k_i\). Thus \(T_{\mathcal U}\ll_{A,M}\operatorname{lcm}_i k_i\). In particular one selected Mersenne leaf of exponent \(k\) has an exponent deadline \(O_{A,M}(k)\), with the fresh-leaf threshold at most \(p_n\) times a fixed power of its label. This improvement places no cap on other pending leaves or their subtrees.

### The attaching shift and the next pending leaf

Under the deadline hypothesis, its first selected attachment has no unselected siblings. More precisely, if \(C_A\) is the product of the selected side roots that actually attach there, its shift \(b\) satisfies \(2^b C_A\le4M_{\mathcal U}\).

To check the comparison at the attaching step, split its attached side products and spans into \((C_A,S_A)\) for the selected part and \((C_0,S_0)\) for the unselected part. Write \(p,p'\) for the adjacent spine primes and \(B,B'\) for their spans. Just after the step, remove the consumed selected gains from the finite prefix product, as well as removing all selected gains from the target. The adjusted prefix gain is \(2^{B'-S_A}q^J C_A/p'\), so its positive integer defect relative to the tilted target is
\[
 \delta'=M_{\mathcal U}p'
       -A_{\mathcal U} C_A 2^{B'-S_A-r_{\mathcal U}}.
\]
The remaining spine and unselected side gains give the same upper bound (2) for \(\delta'\). Its exact recursion across this attaching step is
\[
 \delta'+M_{\mathcal U}
 =2^b C_A C_0\left[\delta
 -A_{\mathcal U}2^{B-r_{\mathcal U}}(2^{S_0}/C_0-1)\right].
\]
The bracket only charges unselected side gains. At the endpoint before attachment the unselected leaf threshold is at least \(128M_{\mathcal U}p\). Comparing the real upper bound with this recursion therefore gives
\[
 2^b C_A C_0\le \frac{2M_{\mathcal U}}{1-24M_{\mathcal U}p/L}
 \le4M_{\mathcal U}.
\]
An unselected sibling would have label at least \(L\), which is already larger than \(4M_{\mathcal U}\), so \(C_0=1\). If the selected collection is one singleton leaf \(\ell\), this bounds the actual attaching shift by \(2^b\le4M\), independently of \(\ell\).

Let \(C_\lambda\) be the constant in the original [pointwise fresh-leaf bound](exact-seed-denominator-walk.md#extension-to-any-fixed-positive-rational-coefficient) for the rational value \(\lambda\), with no denominator restriction. If \(\mathcal U\) consists of any one pending subtree, it follows that
\[
 L_{\neg\mathcal U}(n)
 \le \max(128,4C_\lambda) M_{\mathcal U}2^{T_{\mathcal U}}p_n .
\]
Otherwise the selected subtree would be forced to attach under the deadline, with no other simultaneous attachment and resulting prime \(p'\le4M_{\mathcal U}2^{T_{\mathcal U}}p_n\). From \(p'\), the original pointwise bound requires another, still pending leaf of size at most \(C_\lambda p'\), a contradiction. For a selected sufficiently high Mersenne singleton \(\ell=2^k-1\), this forces another pending leaf of size at most \(p_n\ell^{O_{A,M}(1)}\). Thus a single postponed leaf of much smaller scale cannot by itself account for the original pointwise bound.

The same bound has a finite-set version. Let \(m=|\mathcal U|>0\), and choose an exponent \(H\) that bounds the synthetic periods for every nonempty subset of \(\mathcal U\). One can always use \(H=M_{\mathcal U}(2\max(A,M_{\mathcal U})+1)\), since the reduced odd denominator of a subset divides \(M_{\mathcal U}\) and its odd numerator divides \(A\). For high selected subtrees the uniform synthetic divisor instead permits \(H\ll_{A,M}\operatorname{ord}_{M_{\mathcal U}}(2)\), since the order for each subset divides the order for the full selected set. With \(Q=4M_{\mathcal U}2^H\), one has
\[
 L_{\neg\mathcal U}(n)\le\max(32,C_\lambda)Q^m p_n.
\]
Indeed, if this fails, apply the deadline repeatedly to the remaining selected subtrees. Each stage consumes at least one, uses at most a factor \(Q\) of spine growth, and attaches no unselected subtree. The threshold \(128M_{\mathcal U}2^H=32Q\) needed at a stage remains available after at most \(m-1\) preceding stages. When all the selected subtrees have attached, the original pointwise bound contradicts the assumed size of the first remaining leaf.
