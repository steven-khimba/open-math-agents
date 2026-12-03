# Thick frontiers without a fixed repeated palette

An ordinary simple-prime forest has distinct odd prime labels, and each label has at most one ordinary supplier. The relation at a vertex is \(x+1=M_x\prod y\), where the product runs over its ordinary children, \(M_x\) is even, and its odd prime factors belong to the repeated part. The repeated bases are disjoint from the ordinary labels. There is no bound on the number, values, or exponents of repeated bases that occur. Assume the infinite forest has a finite rational total gain \(R=\alpha/\beta\).

For a numerical cut through label \(x\), let \(Q(x)\) be the product of its ordinary terminal primes and \(W(x)\) the product of all included \(M_x\). Then
\[
 \limsup_x\frac{\log Q(x)}{\log x}
 =\limsup_x\frac{\log W(x)}{\log x}\ge \frac{1+\sqrt5}{2}.
\]
If ordinary leaves occur infinitely often, the lower bound is instead 2. Compared with the [fixed-palette frontier argument](limiting-forest-frontier-mass.md), the tail estimate below is obtained from the hypothesized frontier deficit itself. It therefore remains available when the odd deliveries use arbitrary moving primes.

## Thin frontiers force a small tail

Suppose \(Q(x)\le x^L\) for all sufficiently late numerical cuts and a fixed \(1<L<2\). At a fresh leaf \(y\), let \(x\) be the previous ordinary label. Then \(Q(y)=yQ(x)\ge yx\), because \(x\) was a terminal at its own numerical cut. It follows that
\[
 y\ge x^{1/(L-1)}.
\]
In particular successive sufficiently late fresh leaves are power-spaced, with fixed exponent \(1/(L-1)>1\), even without a palette restriction on their shifts. Their reciprocal sum starting at any cutoff \(Y\) is \(O_L(1/Y)\) by a geometric comparison.

At the cut through \(x\), let \(y\) be the next ordinary label. All future vertices are covered by upward paths from the old frontier terminals and paths from future fresh leaves. To see the cover, descend from a future vertex along ordinary children until reaching a leaf or reaching the first vertex inside the cut. In the latter case the old vertex was terminal in the cut. There are \(O_L(\log y)\) old terminals, since their product is \(Q(x)\le x^L\). Any upward path starting at \(z\) contributes log gain at most \(2/(z-1)\), since the next parent exceeds or equals \(2z-1\). Use this bound at the first new vertex on each old path, which is at least \(y\), and then at every fresh leaf. The total log-gain tail is
\[
 \log(R/\rho(F(x)))\ll_L \frac{1+\log y}{y}.
\]
The same bound with \(Y\) in place of \(y\) holds for the entire forest above any numerical threshold \(Y\), by taking the last cut before that threshold.

The exact integer defect \(d=\alpha Q(x)-\beta W(x)>0\) satisfies \(d/(\beta W(x))=R/\rho(F(x))-1\). Therefore \(1\le d\ll_{L,R} W(x)(1+\log y)/y\), and
\[
 \log y\le \log W(x)+O_{L,R}(\log(2+\log W(x))).
\]
Since \(Q(x)\) and \(W(x)\) differ by a factor bounded above and below by constants, a fresh leaf at \(y\) would now give \(\log Q(y)\ge 2\log y-O(\log\log y)\). This contradicts the thin bound for late leaves. Hence infinitely many fresh leaves force limsup at least 2.

## The switch bound and the single-ray case

Under the thin hypothesis there are finitely many leaf births. There are then finitely many merges, since a merge decreases the number of open ordinary terminals. Eventually the forest consists of finitely many continuing unary paths and fixed components. At a switch the current largest label \(x\) remains terminal, and the next label \(y\) lies on another path. Hence \(Q(y)\ge xy\), which implies \(\log x\le(L-1)\log y\). The spacing upper bound above gives \(\log y\le(L+o(1))\log x\). Infinitely many switches require \(L(L-1)\ge1\), giving the claimed golden-ratio bound.

For completeness a single growing path still cannot have rational total gain without a palette assumption. Let \(r\) be its active root and put \(C=\alpha T\) for the product \(T\) of all fixed spectator roots. Its entire future gain is at most \(r/(r-1)\), by telescoping the slowest ancestry \(x\mapsto2x-1\). In the normalized gain identity this yields \(1\le d\le C\) at every late cut. A step of even multiplier \(M\) sends \(d\) to \(Md-C\); therefore \(M\le2C\). This already produces a fixed finite palette of possible prime divisors. Pass beyond the last occurrence of all primes that appear only finitely often. At every remaining multiplier prime \(p\), the numerator valuation \(v_p(W)\) grows unboundedly, while \(Q\) is coprime to \(p\). Hence \(v_p(d)=v_p(C)=v_p(\alpha)\) eventually. Divide that fixed smooth part from \(d\) and \(C\), obtaining bounded states \(e,e'\) with \(Me=c+e'\) and \(e\) coprime to the multiplier palette. The successor \(e'\) determines \(M\) as the full palette-supported part of \(c+e'\), and thus determines the predecessor \(e\). An infinite path in a finite directed state graph of indegree at most one eventually cycles. The resulting periodic multiplier block is an affine permutation modulo the starting ordinary prime of a late repetition. Some later repetition returns to residue zero, contradicting primality of a strictly larger label. This is the [one-ray inverse-state proof](limiting-forest-defect-spikes.md#one-growing-path-cannot-have-rational-gain-even-with-infinitely-many-charges), now with the finite palette deduced from rationality.

## Arbitrary cofinal cuts and large defects

Let \(F_i\) be any nested cofinal sequence of finite downward-closed cuts. They need not be numerical cuts. Write \(W_i,Q_i,d_i\) for their numerators, terminal products, and positive integer defects, and let \(m_i\) be the least omitted ordinary label. Then
\[
 \limsup_i\frac{\log W_{i+1}}{\log m_i}\ge\varphi,
 \qquad
 \limsup_i\frac{\log W_{i+1}}{\log(W_i/d_i)}\ge\varphi .
\]
Both lower bounds improve to 2 if there are infinitely many fresh leaves. Indeed \(m_i\) is nondecreasing and tends to infinity. For any numerical label \(x\) with \(m_i\le x<m_{i+1}\), the whole numerical cut through \(x\) is contained in \(F_{i+1}\), so \(W(x)\le W_{i+1}\). Thus the first ratio has limsup at least the numerical frontier limsup. The first omitted gain gives \(d_i/(\beta W_i)\ge1/m_i\), and \(W_i/d_i\to\infty\) because the cuts are cofinal in a convergent product. This yields the second ratio. Repeated values of \(m_i\) give empty interpolation intervals and cause no problem.

For example, if \(d_i\le W_i^\eta\) eventually, with fixed \(0\le\eta<1\), then \(\limsup \log W_{i+1}/\log W_i\ge\varphi(1-\eta)\), or \(2(1-\eta)\) if there are infinitely many leaves. When the numerical frontier is eventually thin with some \(L<2\), the self-induced tail bound applies to each arbitrary \(F_i\): its missing labels lie in the whole forest above \(m_i\). Combined with the single omitted gain, this gives \(\log(W_i/d_i)=\log m_i+O(\log\log m_i)\). No uniform small-remainder hypothesis is used.

## More continuing arms force nearly full thickness

Assume a late numerical bound \(Q(x)\le x^L\) for a fixed \(1<L<2\), and suppose \(k\ge2\) unary arms continue indefinitely after the finitely many leaf births and merges. Write \(H=\log Q(x)\) and \(c=2-L\). A root of log size \(h\) can update only if \(h\ge(c-o(1))H\). Indeed after its update to \(y\),
\[
 H-h\le(L-1)\log y\le(L-1+o(1))H
\]
by the thin frontier and integer-spacing estimates. Moreover every indefinitely growing root meets this lower bound at every late cut: otherwise it stays unchanged until its next update, while the total log frontier only increases. Fixed terminal roots contribute a bounded amount to \(H\).

At a switch from the current largest label \(x\) to a different arm, both \(x\) and the new largest label \(y\) contribute to the new mass \(H'\). The other \(k-2\) indefinitely growing roots must remain movable after this switch, so
\[
 H'\ge 2\log x+(k-2)(c-o(1))H'
     \ge (2/L)H+(k-2)(c-o(1))H'.
\]
Thus each switch grows the total log frontier by a factor at least \(g-o(1)\), where
\[
 g=\frac{2}{L(1-(k-2)c)}.
\]
The denominator must be positive. To justify this before dividing, the spacing bound at the switch gives \(H'-H\le\log y\le(1+o(1))H\), so the coefficient multiplying \(H'\) cannot tend to zero in the displayed inequality.

At a late cut, order the other \(k-1\) growing roots by their next switch into activity. The \(j\)-th such switch is preceded by at least \(j-1\) switches. Its root's current log size stays unchanged until then and therefore is at least \((c-o(1))g^{j-1}H\) for fixed \(k\). The largest root itself has log size at least \(H/L\). Summing these bounds proves the necessary inequality
\[
 1\ge\frac1L+c\sum_{j=0}^{k-2}g^j.
\]
For \(k=2\) it recovers the golden ratio. For \(k=3\) and \(k=4\) it gives thresholds approximately 1.8105 and 1.8885. A simpler exact consequence for \(k\ge3\) is
\[
 2-L\le \frac{(k/2)^{1/(k-1)}-1}{k-2},
\]
using \(g\ge1+(k-2)c\) and \(1-1/L\le1/2\) in the geometric sum. Thus the loss below 2 is at most \((\log k-\log2+o(1))/k^2\) as \(k\) grows. The switch estimate counts changes of the active arm, not the number of unary vertices within a run.

## A palette-free obstruction to periodic defect-and-arm schedules

After finitely many leaves and merges, suppose a finite list of growing unary arms has an eventually periodic sequence of pairs consisting of the full numerical-cut defect and the index of the arm updated next. This is impossible in a genuine prime forest, even with arbitrary moving repeat factors. In particular a constant exact defect and a repeating alternating schedule cannot realize the geometric two-arm threshold.

To prove this fix the periodic tail and choose an ordinary prime \(p\) on one of its actively updated arms larger than all defect values in the period. Start the modular comparison at the cut where that arm's root is \(p\). At a given phase, if the active root is \(r\) and the spectator product is \(T\), the exact relation is
\[
 M d=\alpha T+d',\qquad r'=Mr-1,
\]
where \(d,d'\) are the fixed current and successor defect values of that phase. Over \(\mathbb F_p\) the multiplier is the determined function \((\alpha T+d')/d\), with \(d\) invertible. It is nonzero along the actual trajectory because multiplier prime factors cannot include the already used ordinary prime \(p\). The step is thus an injective partial map of the full root tuple: from the successor one retains all spectators, recovers the same nonzero multiplier, and inverts the updated coordinate. The composition over one period remains an injective partial map on a finite state space. Its infinite actual orbit must return to the initial residue tuple. The chosen arm moves in every period, so the coordinate that began at the ordinary prime \(p\) now gives a larger label divisible by \(p\), a contradiction. This argument places no bound on the sizes or factor sets of the multipliers.

The same obstruction applies to selected cofinal cuts separated by one-arm intervals with unrestricted intermediate defects. Record the endpoint defect, the updated arm, and the interval's affine loss \(A\), so its update is \(r'=Mr-A\). If these triples are eventually periodic, use \(Md=\alpha T A+d'\) in the same injective modular argument. No bound on intermediate defects or number of steps in the interval is needed.

If a family of finite ordinary forests stabilizes to a limit of the stated rational gain, the numerical result transfers to bounded-scale witnesses in that family. For every fixed cutoff \(B\) and \(L<\varphi\), choose a limiting label \(x\ge B\) with \(Q(x)>x^L\). The labels and their ordinary child classifications through this fixed \(x\) stabilize, so this same strict inequality holds at that numerical cut in every sufficiently late finite witness. One may prescribe any fixed number of disjoint windows by choosing further limiting labels. This transfer assumes the limit retains the prescribed gain; the frontier theorem does not itself control gain escaping to infinity.
