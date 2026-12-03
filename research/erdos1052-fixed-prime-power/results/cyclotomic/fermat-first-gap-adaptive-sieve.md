# An adaptive sieve for the first nonunit Fermat gap

Fix a core \(3^e\) and a pure Fermat sequence with \(E=2^t\to\infty\). Write \(D=\sqrt{E/\log E}\), using natural logarithms. Suppose all Fermat root logarithms are at most \(K=(\alpha+o(1))\sqrt{E\log E}\). The theorem controls the first nonunit gap in neutral pure chains, while allowing all later gaps and all fork shapes.

For any integer \(G\ge5\), put
\[
 P_G=\prod_{\substack{p\le G\\p\equiv1\ (4)}}p
      \prod_{\substack{p\le\sqrt G\\p\equiv3\ (4)}}p,
 \qquad \gamma_G=1/\varphi(P_G),
\]
with products over primes. Let \(M_G\) be the total base-2 logarithmic mass of entirely neutral pure root chains in which the first nonunit gap exceeds \(G\). Then
\[
 \liminf_{E\to\infty} M_G/E\ge \max\{0,2-(3-\gamma_G)\alpha^2\}. \tag{1}
\]
At the smallest possible cutoff \(\alpha_0=\sqrt{2/3}\), this is \(2\gamma_G/3\) for every fixed \(G\). The same chains carry internal dyadic valuation at least \((\gamma_G/3-o(1))E\). These conclusions imply that the largest first nonunit gap tends to infinity on any sequence at the smallest cutoff. There is also such a diverging gap within the first six steps from a leaf, with the respective mass and internal valuation constants halved for each fixed \(G\).

## The actual-prime obstruction

Discard components that spend positive charge or meet a prime at most 5. There are \(O_e(1)\) and their root mass is \(o(E)\). All the remaining fork-free components are pure neutral chains. The [modulo 5 argument](fermat-irregular-mass-limit.md) gives leaf exponent \(k\equiv1\pmod4\) and every gap \(1\bmod4\). After \(u\) initial unit steps from the Mersenne prime \(2^k-1\), the vertex is \(1+2^{u+1}(2^{k-1}-1)\). If the next gap \(g>1\) is the first nonunit one, its parent is
\[
 p=2^g\bigl(1+2^{u+1}(2^{k-1}-1)\bigr)-1.
\]
If \(d=\gcd(g,k-1)>1\), then \(p\equiv0\pmod{2^d-1}\), by substituting both \(2^g\equiv1\) and \(2^{k-1}\equiv1\). This is a proper divisor since \(d\le g\) and \(p>2^g-1\). Primality therefore requires
\[
 \boxed{\gcd(g,k-1)=1.}
\]
This condition uses the actual first nonunit parent and does not impose a numerical cap on any gap.

Each \(g\equiv1\pmod4\) with \(5\le g\le G\) has a prime divisor in \(P_G\). If all its prime factors are \(3\bmod4\), their number counted with multiplicity is even, and its smallest prime factor is at most \(\sqrt G\). Moreover the stated prime list is minimal for this hitting property. Each prime \(p\equiv1\bmod4\) appears alone at \(g=p\), and each listed prime \(p\equiv3\bmod4\) appears alone as a prime factor at \(g=p^2\). In particular a prime leaf exponent \(k\equiv1\pmod{4P_G}\) forces the first nonunit gap to be greater than \(G\), whenever there is such a gap.

An all-unit chain has length at least \(t+1\) and at most \(2\cdot2^{v_2(k-1)}-3\), by the [Mersenne unit-run bound](fermat-unit-root-mass.md). Its leaf thus satisfies \(k\equiv1\pmod{2^b}\) eventually for every fixed \(b\). By the prime number theorem in arithmetic progressions with fixed \(2^b\), and then increasing \(b\), the count of such leaves up to \(K+1\) is \(o(D)\). The all-unit roots have negligible mass at this scale.

## Counting and dyadic budget

Prime exponents \(k\equiv1\pmod{4P_G}\) constitute a fraction \(\gamma_G\) of the prime class \(1\bmod4\), by the prime number theorem in arithmetic progressions with fixed modulus. The number \(A_0\) of retained pure chains with no first nonunit gap above \(G\) is therefore at most \(((1-\gamma_G)\alpha+o(1))D\). Let \(A_1\) count the other retained pure chains, and let \(H\) count the retained fork components. Every retained pure chain takes one distinct prime leaf exponent and every retained fork takes at least two. All these exponents are at most \(K+1\), since the dyadic span of a component is less than 1 above its root logarithm. Thus \(A_0+A_1+2H\le(2\alpha+o(1))D\). If \(mE\) is the mass in \(A_1\), use \(A_1K\ge mE\) and the Fermat seed mass \(E+o(1)\) to get
\[
 1\le m+K(A_0+H)/E+o(1)
 \le m/2+\alpha^2(3-\gamma_G)/2+o(1).
\]
This proves (1), with the implicit error for each fixed \(G\). It gives the stronger cutoff \(\alpha\ge\sqrt{2/(3-\gamma_G)}\) if components with a first gap above \(G\) carry negligible mass, even when later gaps are arbitrary.

At \(\alpha_0\), the [component rigidity](fermat-irregular-mass-limit.md) exhausts all prime leaf exponents \(1\bmod4\) up to \(K\), except \(o(D)\) omissions. Their root logarithms differ from \(K\) by a total \(o(E)\). The leaves in the specified class thus contribute the indicated log mass and also the internal valuation obtained by summing \(K-k\) over that class. On the cutoff scale the prime exponents of the class have constant density \(\gamma_G\) relative to \(1\bmod4\), so the latter sum is \((\gamma_G\alpha_0^2/2+o(1))E\). Requiring instead \(k\equiv5\pmod8\) together with \(k\equiv1\pmod{P_G}\) halves this class and fixes \(v_2(k-1)=2\). The initial unit run then has at most five steps, proving the assertion about location of the first nonunit gap.

## An arbitrary position version

For completeness, write the labels after a prefix word as \(p_i\), its cumulative dyadic sums as \(S_i\), and the sequence obtained by applying the same gaps to the formal initial value 1 as \(c_i\). The affine recurrence gives
\[
 p_i-c_i=2^{S_i}(2^k-2).
\]
Any odd integer divisor \(m>1\) of \(c_i\) for which \(\operatorname{ord}_m(2)\mid k-1\) divides \(p_i\), and is proper because \(p_i>c_i\). Primality excludes such an event at every position. The first nonunit gap gives \(c_i=2^g-1\), recovering the adaptive gcd test. This formulation can also screen an arbitrary finite collection of initial words without presupposing which position is the first nonunit one.

## A growing gap under a quantitative cutoff

The count also gives a finite lower bound in terms of actual primes. Put
\[
 S(K)=\pi(K+1)+\pi(K+1;4,1)-2\log_2(2^E+1)/K.
\]
Take \(Y=5\) in the preceding discarding argument. Among retained pure leaf exponents, the number of omitted primes \(k\le K+1\) with \(k\equiv1\pmod4\) is at most \(S(K)+O_e(1)\). Indeed, writing \(A,H\) for pure and fork counts, \(A+2H\le\pi(K+1)\) and \(A+H\ge\log_2(2^E+1)/K-O_e(1)\). Subtraction gives the claim. As soon as \(t\ge5\), a realized leaf with \(k\equiv5\pmod8\) cannot belong to an all-unit chain: the maximal initial unit run is five, whereas a Fermat root needs at least \(t+1\) terminal unit steps. Consequently the number of retained pure chains with first nonunit gap greater than \(G\) within six steps from their leaf is at least
\[
 \pi(K+1;8P_G,b_G)-S(K)-O_e(1),
 \qquad b_G\equiv5\pmod8,\quad b_G\equiv1\pmod{P_G}.
\]
This finite inequality also holds for a varying \(G\).

For example, assume the sharper cutoff
\[
 K\le\left(\sqrt{2/3}+O\left(\frac{\log\log E}{\log E}\right)\right)\sqrt{E\log E}.
\]
The prime number theorem in the two fixed residue classes in \(S(K)\), with its usual fixed-modulus error term, gives \(S(K)\ll D\log\log E/\log E\). To see the scale, the two counts add to \(3K/(2\log K)+O(K/(\log K)^2)\), and the main term equals \(2\log_2(2^E+1)/K\) to that error at the stated cutoff. The prime number theorem in class \(1\bmod4\) also gives \(\log P_G=(1/2+o(1))G\); the class \(3\bmod4\) contribution only extends up to \(\sqrt G\). For each fixed \(0<\eta<2\), choose \(G=\lfloor(2-\eta)\log\log E\rfloor\). The modulus \(8P_G\) is polylogarithmic in \(K\), and Siegel–Walfisz gives
\[
 \pi(K+1;8P_G,b_G)\gg D/(\log E)^{1-\eta/2+o(1)}.
\]
This is larger than the omission bound. Thus the largest first nonunit gap occurring within six steps from a leaf is at least \((2-o(1))\log\log E\) under this quantitative cutoff.

## A weighted sieve over all unary gaps

There is a separate internal-cost bound using the [small-gap residue screens](fermat-small-gap-leaf-classes.md) with arbitrary positive gap sizes. Remove the maximal terminal run of unit gaps, of length at least \(t+1\). Call the sum of all earlier gaps the prefix span. For a modulus product \(Q\) in one of the screens, let \(L\) be the least common multiple of 4 and the orders of 2 modulo its prime factors. Earlier reverse steps again go from \(x\) to \(2^{-b}(x+1)\) with admissible residues only. Every positive \(b\equiv1\pmod4\) has an equivalent representative in \([1,L)\), with the same transition and no larger cost. Consequently the minimum path weight from the possible starts of the final unit block to the leaf gives a lower bound for its prefix span even when the actual gaps are unrestricted. A second weighting \(b-1\) bounds the sum of nonunit gap excesses, with unit steps contributing zero.

The [weighted shortest-path replay](check_fermat_weighted_unary_budget.py) takes the maximum of the lower bounds over the seven screens. It suffices to search paths of cost at most 64 and return the lower bound 65 on states not reached. For each reduced prime leaf exponent class \(k\equiv1\pmod4\) modulo 13860, denote the computed lower bounds by \(c_k\) and \(d_k\). The exact results are
\[
 \begin{split}
 \sum c_k&=59928,\qquad \max c_k=60,\\
 \#\{c_k\le21\}&=6,\qquad \#\{c_k\le34\}=107,\\
 \sum d_k&=42396,\qquad \max d_k=48.
 \end{split}
\]
All counts and sums are over 1440 classes. In particular each such chain uses at least \(t+1+c_k\) internal dyadic valuation, and its nonunit excess is at least \(d_k\). These per-leaf inequalities add to the exact total forest budget. At the smallest root cutoff the realized exponent classes have asymptotically uniform proportions. The averages of the prefix-span lower bound and nonunit excess lower bound are then \(2497/60\) and \(3533/120\) per retained pure chain.

For arbitrary cutoff coefficient \(\alpha\), the mass argument proving (1) applies to chains of prefix span at least 35 with \(\gamma_G\) replaced by \(1-107/1440\): at most \(((107/1440)\alpha+o(1))D\) pure chains have prefix span at most 34. At \(\alpha=\sqrt{2/3}\), those with prefix span at least 35 therefore carry at least \((1333/2160-o(1))E\) root mass. If these chains instead carry \(o(E)\), the cutoff coefficient must be at least \(\sqrt{2880/2987}\). This uses a bound on total cost before the final unit block and allows gaps of arbitrary size, arbitrary lengths of terminal unit blocks, and all fork geometries.

## An odd coefficient obstruction to a long terminal unit run

Consider the prefix immediately before the final unit run. If it has cumulative cost \(S\), write its label as \(p_0=2^{k+S}-A\), where \(A\) is the sum of the signed-recursion subtractions without their minus signs. In a pure chain these are distinct binary powers with largest exponent \(S\), so \(A<2^{S+1}\) and \(A\) is odd. Put \(C=(A+1)/2\). If an odd prime \(s\mid C\) has even order \(d\) for 2, the terminal unit run must have length less than \(d-1\). In fact its label at step \(j\) is
\[
 1+2^j(p_0-1)\equiv 1+2^{j+k+S}\pmod s.
\]
Since \(-1\) is a power of 2 modulo \(s\), some \(0\le j\le d-1\) gives a proper multiple of \(s\). The divisor is proper because \(s\le C\le2^S<p_0\) for prime leaf exponent \(k\ge3\). This obstruction can be tested using the prefix word alone, independently of \(k\).

For example, if the only nonunit gap \(g\) immediately follows the Mersenne leaf and all remaining gaps are units, then \(C=2^{g-1}+1\). Any prime divisor of \(C\) has even order at most \(2(g-1)\), because \(2^{g-1}\equiv-1\). The terminal unit length is therefore at most \(2g-4\). It follows that \(g\ge(t+5)/2\) in this shape, with \(g\) allowed to vary. More generally, suppose the prefix consists of \(u\) unit steps followed by one nonunit gap \(g\), and \(u+1=m(g-1)\) with \(m\equiv1\pmod6\). Then \(C=X^{m+1}-X+1\) for \(X=2^{g-1}\), divisible by \(X^2-X+1\). A prime divisor \(s\) of that last polynomial has even order for 2 at most \(6(g-1)\). Indeed \(X^3\equiv-1\pmod s\) by multiplying the polynomial by \(X+1\), and the factor is odd. This bounds the terminal unit length by \(6(g-1)-2\).
