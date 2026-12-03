# Large unary gaps carry Fermat root mass near the smallest cutoff

Fix a core \(3^e\) and a pure Fermat sequence with \(E=2^t\to\infty\). Write \(D=\sqrt{E/\log E}\), using natural logarithms. Suppose all Fermat root logarithms are at most \(K=(\alpha+o(1))\sqrt{E\log E}\). For \(g\in\{5,9,13\}\), let \(M_g\) be the total base-2 logarithmic mass of entirely neutral pure root chains containing a unary gap greater than \(g\). The fork components can have arbitrary arity, depth and number of leaves. Then
\[
 \liminf_{E\to\infty} M_g/E\ \ge\ \max\{0,2-(2+\beta_g)\alpha^2\},\qquad
 (\beta_5,\beta_9,\beta_{13})=\left(\frac{791}{1440},\frac{1026}{1440},\frac{1427}{1440}\right).
\]
In particular, at \(\alpha=\sqrt{2/3}\) the root-mass lower bounds in chains with gaps at least 9, 13 and 17 are \(649/2160\), \(23/120\) and \(13/2160\), respectively. The same three classes carry at least \(649/4320\), \(23/240\) and \(13/4320\) of all dyadic valuation in their internal vertices alone.

## Finite exclusion for leaf exponents

Discard components meeting any ordinary prime at most 37 or spending positive charge. Only \(O_e(1)\) components are discarded. Their log mass is \(O_e(K)=o(E)\). The remaining fork-free components are pure neutral chains. Their leaf exponent \(k\) is prime and is \(1\bmod4\), and all their gaps are \(1\bmod4\), by the [pure chain analysis](fermat-irregular-mass-limit.md). The root's valuation \(v_2(r-1)\ge t+2\) requires at least \(t+1\) consecutive terminal unit gaps: starting at the Mersenne leaf the valuation of the label minus one is 1, each unit gap raises it by 1, and any larger gap resets it to 1.

For each residue screen with a tuple of odd primes \(s\le37\), the labels of every node in one of these chains avoid both 0 and \(-1\bmod s\). The first is excluded by primality and the cutoff. The second would make \(s\) an ordinary child, also within the discarded range. The unit recurrence from a label \(x\) has labels \(1+2^j(x-1)\). Once \(t+1\ge\max_s\operatorname{ord}_s(2)\), the start of the final unit block must have its full orbit modulo every \(s\) avoid these two residues. This gives a finite set of possible residues modulo the product of the primes in a screen.

Suppose the chain has at least one nonunit gap, and its maximum gap is at most \(g\). Starting at the possible residues for the final unit block, apply one reverse step \(x\mapsto2^{-b}(x+1)\) for \(b\in\{5,9,\ldots,g\}\). Then close the resulting set under all reverse steps with gap from \(\{1,5,\ldots,g\}\), retaining only admissible residues. This finite closure contains the Mersenne leaf residue \(2^k-1\) of any such chain, regardless of earlier length or gap sequence. Testing that membership imposes a condition on \(k\) modulo the least common multiple of 4 and the orders of 2 in the screen. Intersect the screens for each \(g\) to get the following bounds on allowed reduced classes with \(k\equiv1\pmod4\), using common period 13860.

| Maximum gap \(g\) | Classes allowed out of 1440 | Largest modulus prime used |
|---:|---:|---:|
| 5 | 791 | 37 |
| 9 | 1026 | 37 |
| 13 | 1427 | 29 |

The [exact replay](check_fermat_small_gap_leaf_classes.py) uses a queue to compute every reachable residue and tests the final classes by direct modular exponentiation. The state transition is invertible modulo these odd products. No probabilistic primality or approximate counting occurs in the replay. All screens are valid for \(t\ge35\), since the largest local order is at most 36.

All-unit chains can be ignored in these asymptotic bounds. An all-unit chain with leaf exponent \(k\) has length at most \(2\cdot2^{v_2(k-1)}-3\), by reduction modulo \(2^{2^{v_2(k-1)}}+1\) as in the [unit-chain bound](fermat-unit-root-mass.md). Its length is at least \(t+1\). Thus \(k\equiv1\pmod{2^b}\) eventually for each fixed \(b\), and there are \(o(D)\) such chains: use the prime number theorem in arithmetic progressions with fixed \(2^b\), then take \(b\) arbitrarily large. Fixed prime exponents dividing 13860 also affect only \(O(1)\) chains. Hence the number \(A_0\) of retained pure chains all of whose gaps are at most \(g\) is at most \((\beta_g\alpha+o(1))D\).

## Passing from counts to mass

Write \(A_1\) for the other retained pure chain count, \(H\) for the retained fork count, and \(mE\) for the mass in those \(A_1\) pure chains. All ordinary leaves in these components are Mersenne primes and their distinct prime exponents are at most \(K+1\). Every pure component uses one exponent and every fork uses at least two. The prime number theorem therefore gives
\[
 A_0+A_1+2H\le(2\alpha+o(1))D.
\]
The two retained groups other than \(A_1\) have root mass at most \(K(A_0+H)\), and \(A_1K\ge mE\). The full Fermat seed has root mass \(E+o(1)\). It follows that
\[
 1\le m+K(A_0+H)/E+o(1)
 \le \alpha^2(1+\beta_g/2)+m/2+o(1).
\]
The discarded components have negligible mass, so this gives the claimed lower bound for \(M_g\). For example when \(M_5=o(E)\), necessarily \(\alpha\ge\sqrt{2880/3671}\), compared with \(\sqrt{2/3}\) without the shape hypothesis.

At equality in the smallest cutoff \(\alpha=\sqrt{2/3}\), the [component rigidity](fermat-irregular-mass-limit.md) exhausts all eligible prime exponents \(1\bmod4\) up to \(K\), to within \(o(D)\) omissions. Its root logarithms differ from \(K\) by a total \(o(E)\). Every omitted residue screen class must therefore appear with its usual prime density in the large-gap pure chains, apart from the negligible all-unit count. In each such chain its internal dyadic valuation is its root logarithm minus \(k\), up to a bounded error. The fixed screen residues excluded by the finite replay have relative density \(1-\beta_g\) among the prime class \(1\bmod4\); their normalized exponent measure is uniform on the cutoff interval. Summing \(K-k\) over these excluded classes gives internal valuation at least \(((1-\beta_g)\alpha^2/2-o(1))E\), which proves the three asserted internal-cost bounds.
