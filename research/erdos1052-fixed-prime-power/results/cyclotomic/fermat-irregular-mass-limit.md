# Internal dyadic mass at a dispersed Fermat root cutoff

Fix a core \(3^e\) and a cutoff \(Y\ge5\). In pure Fermat witnesses write \(E=2^t\), \(D=\sqrt{E/\log E}\), and suppose every Fermat root has \(\log_2 r\le K=\alpha\sqrt{E\log E}\), for a fixed \(\alpha>0\). Here \(\log\) without a subscript is natural. The conclusions concern sequences with \(E\to\infty\) and allow arbitrary high fork arity and depth.

Discard the root components meeting an ordinary prime at most \(Y\) or spending a positive 3-charge. There are \(O_{e,Y}(1)\), with total log mass \(O_{e,Y}(K)=o(E)\). Their combined dyadic valuation also has that bound, by cancellation and gain less than 2. Let \(A\) count the remaining fork-free components, which are pure neutral chains, and let \(H\) count the other remaining components. Put
\[
 a=A/D,\qquad d=E^{-1}\sum_{r\text{ pure}}\sum_{v\text{ internal in its chain}}v_2(v+1).
\]
All the pure-chain leaves have Mersenne exponent \(1\bmod4\), by the [modulo 5 argument](fermat-root-mass-leaves.md). Every remaining fork component has at least two distinct Mersenne leaves. All these exponents are distinct across the two classes of components.

The following inequalities include any admissible sequence of \(a,d\):
\[
 0\le a\le \alpha+o(1),\qquad H/D\le \alpha-a/2+o(1),\qquad
 1\le\alpha^2+\alpha a/2-\max(0,a^2/2-d)+o(1). \tag{1}
\]
The first two follow by counting the primes \(1\bmod4\), and then all the primes, at most \(K+1\). Each component here has total dyadic valuation \(B_r=\log_2 r+\log_2\rho_r\), with \(1<\rho_r<2\). In particular all neutral leaf exponents are at most \(K+1\). The largest possible sum of \(A\) distinct prime exponents \(1\bmod4\) in that interval is \((\alpha a-a^2/2+o(1))E\). For this estimate, the prime number theorem in arithmetic progressions gives \(\pi(x\sqrt{E\log E};4,1)/D\to x\) for each fixed \(x>0\). Thus the top \(aD\) prime exponents converge to unit empirical density on \([\alpha-a,\alpha]\) on the \(\sqrt{E\log E}\) scale. The displayed sum holds with varying \(a\) by compactness, including zero and \(\alpha\).

The pure roots carry at most the lesser of \(AK\) and the upper bound on the leaf exponent sum plus \(dE\). The fork roots carry at most \(HK\). Since the total root log mass is \(\log_2(2^E+1)=E+o(1)\), this proves (1).

## Positive internal cost or a larger root

For \(2/3\le\alpha^2\le8/9\), (1) gives
\[
 d\ge
 \begin{cases}
 2(1-\alpha^2)^2/\alpha^2-o(1),&2/3\le\alpha^2\le4/5,\\
 1-9\alpha^2/8-o(1),&4/5\le\alpha^2\le8/9.
 \end{cases}
\]
Indeed (1) first forces \(a\ge2(1-\alpha^2)/\alpha-o(1)\), then \(d\ge1-\alpha^2-\alpha a/2+a^2/2-o(1)\). The unconstrained minimizer of the latter quadratic is \(a=\alpha/2\), feasible exactly when \(\alpha^2\ge4/5\). If the pure internal cost is \(o(E)\), the root cutoff becomes \(\alpha\ge\sqrt{8/9}\), compared with \(\alpha\ge\sqrt{2/3}\) without the cost assumption. This condition permits arbitrary internal cost in the fork components.

## Rigidity at the smallest cutoff

Take \(\alpha_0=\sqrt{2/3}\) and suppose \(\max_r\log_2r\le(\alpha_0+o(1))\sqrt{E\log E}\). Use this upper bound as \(K\), with the preceding estimates uniform as its coefficient tends to \(\alpha_0\). Equality in the root count estimates gives
\[
 A=(\alpha_0+o(1))D,\qquad H=(\alpha_0/2+o(1))D.
\]
It also gives \(\sum_r(K-\log_2r)=o(E)\), so all but \(o(D)\) roots have log size \(K+o(K)\) in the sense that at each fixed relative tolerance the exceptional count is \(o(D)\). Consequently pure components carry \((2/3+o(1))E\) log mass and fork components \((1/3+o(1))E\).

The \(A\) pure leaves exhaust the eligible \(1\bmod4\) exponents up to \(o(D)\) omissions. All but \(o(D)\) fork components have exactly two leaves because \(A+2H\) already exhausts all eligible prime exponents up to \(o(D)\) omissions. Apart from \(o(D)\) exceptions, both fork exponents are \(3\bmod4\). Their sum across all fork components is \((\alpha_0^2/2+o(1))E=(1/3+o(1))E\), since they exhaust the available exponents in that class to \(o(D)\) omissions. The pure leaf exponent sum has the same limit. The root span differs from its log mass by less than 1. Subtracting these leaf sums from component spans therefore shows that pure internal vertices carry \((1/3+o(1))E\) dyadic valuation, while fork internal vertices carry \(o(E)\).

For each fixed \(\varepsilon>0\), all but \(o(D)\) of the two-leaf fork components have their two exponents summing to within \(\varepsilon K\) of \(K\). The upper bound follows from total component span at most \(K+1\); for the lower bound, omit the \(o(D)\) roots outside the size tolerance and the \(o(D)\) components with internal cost exceeding a prescribed positive fraction of \(K\). In the pure components, similarly, for all but \(o(D)\) chains the internal valuation differs from \(K-k\) by at most \(\varepsilon K\), where \(k\) is the leaf exponent. As an example the pure chains with \(k\le K/2\) have internal valuation \((1/4+o(1))E\) in total: the normalized exponents have unit density on \([0,\alpha_0/2]\) and \(\int_0^{\alpha_0/2}(\alpha_0-x)\,dx=3\alpha_0^2/8=1/4\).

Every pure chain in this proof has all its gaps \(1\bmod4\). In fact its leaf is \(1\bmod5\), and by neutrality every gap is odd. The chain avoids residue 4 because that would supply 5, and avoids zero because all its vertices exceed 5. From residue 1 a gap \(3\bmod4\) moves to residue 2, which can only go to 3 with a gap \(1\bmod4\). From 3 only gaps \(3\bmod4\) are possible. Such a departure from 1 leaves no way to end with the Fermat root's required \(t+1\) consecutive unit gaps: the only allowable unit gap after departure is the single step from 2 to 3. Thus every pure chain that has any nonunit gap has one of size at least 5. The [unit-chain mass estimate](fermat-unit-root-mass.md), here with \(K=O(\sqrt{E\log E})\), shows that all-unit chains carry \(o(E)\) mass. At the smallest cutoff, pure chains with some gap at least 5 consequently carry \((2/3+o(1))E\) mass, and their internal dyadic valuation is \((1/3+o(1))E\) since the all-unit cost is bounded by the all-unit spans. This necessary rigidity leaves open sequences with larger root cutoffs or the indicated irregular pure chains.
