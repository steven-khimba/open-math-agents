# Large transfers through bounded odd-source trees with arbitrary self-return

This strengthens the [earlier odd-source gcd bound](erdos1052-transfer-gcd-separation.md). Fix an odd prime $p$, a finite set $S$ of possible odd receiving primes and a bound $B$ on the number of simple rows in a charged tree. As $e\to\infty$, every such charged tree rooted at a prime $z\mid p^e+1$ satisfies $\log z=o(e)$, uniformly over the allowed trees. Its multipliers may contain arbitrary powers of $p$ and of 2. Hence if the number of charged trees is also bounded, the complete outgoing odd transfer from the origin has logarithm $o(e)$. The proof uses [Levin's gcd theorem](https://link.springer.com/article/10.1007/s00222-018-0831-z) in its [outside-$S$ form](https://www.math.columbia.edu/~goldfeld/JNT-ALevin.pdf#page=45).

## Coprimality on an exceptional translate

Let $X,Y_1,\ldots,Y_t$ be torus coordinates and let $F$ be an integral polynomial in the $Y_i$ with $F(0,\ldots,0)$ odd. Suppose a connected torus translate $C$ contains a rational point $P_0$ with $v_2(X(P_0))=0$ and $v_2(Y_i(P_0))>0$ for every $i$. Assume $X$ is nonconstant on $C$. Then $X+1$ and $F$ restrict to coprime Laurent polynomials on $C$.

Write $C=P_0T$ with $T$ a connected subtorus. Its character $X/X(P_0)$ is $\chi^d$ for a primitive character $\chi$ of $T$ and an integer $d\ge1$. Because $\chi$ is primitive, its kernel is connected and there is a cocharacter $\lambda:\mathbb G_m\to T$ satisfying $\chi(\lambda(s))=s$. Over $\overline{\mathbb Q}$ each irreducible component of $X=-1$ is given by $\chi=s$ for a root $s^d=-1/X(P_0)$, and contains $P_0\lambda(s)$. Every such $s$ is a 2-adic unit under any extension of $v_2$, so $Y_i(P_0\lambda(s))=Y_i(P_0)s^{a_i}$ is in the maximal ideal for every $i$, with $a_i$ an integer. It follows that $F$ evaluates to a 2-adic unit at this point. Thus no component of $X=-1$ is contained in $F=0$. Since the coordinate ring of $C$ is a Laurent polynomial ring, this is exactly the required coprimality.

## Applying the comparison

Fix a tree topology on a subsequence and set $X=p^e$, $Y_v=2^{c_v}T_v$. Here $c_v=v_2(v+1)\ge1$ and $T_v$ is all the odd transfer at row $v$ to repeated bases. The root is the fixed integer polynomial $F(Y)$ given by applying $v=Y_v\prod_{w\text{ child}} w-1$ recursively. In particular $F(0)=-1$. The tree identity $\prod_vY_v=zA_z<2z\le 2(p^e+1)$ gives $h(Y_v)=O(e)$ for every vertex, and all coordinates are $S$-units after adjoining $2,p$. Suppose $\log z\ge\delta e$ for a fixed $\delta>0$ on an unbounded sequence. Eventually $z$ is outside any fixed prime set, so the outside-prime gcd of $X+1,F(Y)$ has logarithm at least $\delta e$.

Initially the polynomials are coprime on the full torus. Applying Levin with a sufficiently small fixed coefficient in front of the coordinate height puts the sequence in finitely many proper translates. Keep an unbounded subsequence in one connected component and choose one of its actual points as $P_0$. Rational monomial coordinates for its subtorus are rational multiples of monomials in the prior coordinates, so their heights remain $O(e)$ and they are $S$-units after adjoining finitely many primes. The coordinate $X$ still varies, as its values $p^e$ are unbounded, and the 2-adic argument supplies coprimality on the component. Clearing Laurent monomial denominators leaves the outside-prime gcd unchanged. If a restricted polynomial is constant, the large gcd is already impossible. Otherwise repeat the comparison, decreasing the dimension each time. This contradicts unboundedness and proves the individual bound. Finitely many rooted topologies with at most $B$ vertices give uniformity.

The direct odd transfer from the source to $S$ has logarithm $O_{p,S}(\log(2+e))$ by odd lifting, with direct transfer to $p$ impossible. By the tree product identity, $T_z=\prod_{v\in z}T_v<z$ because every $c_v\ge 1$. The individual bound thus implies the complete bound when the number of charged trees is bounded. The argument bounds a given tree using just its own receiving support, without imposing any bounds on other trees of its origin.

## Component consequence

Let a component have a fixed finite set $R$ of odd repeated bases, and fix a finite set $S\supseteq R$ containing the receiving support of every tree carrying internal transfer. Assume the number and sizes of trees carrying internal transfer from each $p\in R$ are bounded. Other trees and outside suppliers may be arbitrary. Write $H=\sum_{p\in R}e_p\log p$ and let $I$ be the external odd product entering $R$. As $H\to\infty$, the total internal log transfer is $o(H)$ by the preceding bounds for growing $e_p$, with bounded $e_p$ contributing bounded internal log transfer. Exact valuation balance gives $\log I=H-o(H)$. This allows self-loops and cross-returns in any pattern. With fixed $R,S$ and $\log I\le(1-\eta)H$ along an unbounded family, at least one internal edge must use either an unbounded number of contributing trees or trees of unbounded size, unless some contributing tree uses primes outside $S$.

The 2-adic specialization applies to any unbounded positive odd $S$-unit in place of $p^e$, with the height scale changed from $e$ to $\log X$. For binary sources, $s^d=-1/X(P_0)$ need not have unit roots, so this specialization does not extend to arbitrary binary trees.

## Uniform gcd version and heavy cycles

In fact, for fixed $p,S,F$ and a fixed height constant $K$, the argument gives

$$
\log\gcd\bigl(p^e+1,F(Y)\bigr)=o(e)
$$

uniformly for positive even integral $S$-unit multipliers $Y_i$ with $h(Y_i)\le Ke$, using the ordinary positive integer gcd. Any fixed finite set of primes contributes only $O(\log(2+e))$ to the gcd, independently of $F(Y)$, by the valuation of $p^e+1$. Thus if the full gcd is large, adjoining the finitely many primes of each basepoint does not affect the dimension descent. The same proof holds for $p^e-1$ with $e\ge1$: the roots $s^d=1/X(P_0)$ are again 2-adic units, and the 2-adic contribution to $p^e-1$ is $O_p(\log(2+e))$. In particular the comparison applies to any cyclotomic factor of either signed power, even when the layer index moves. This variant need not select a single common prime.

The component conclusion can also be localized to any edge carrying a fixed positive fraction of $H$. Suppose this edge can be accounted for, up to $o(H)$, by its direct transfer and a bounded number of bounded-size trees with fixed receiving support. Its direct weight is $O(\log(2+H))$ and these tree weights are $o(H)$, a contradiction. Thus in a fixed-size component with dominant recycling, every edge of a heavy cycle given by the [cycle extraction bound](erdos1052-compressed-suppliers.md) must evade this bounded-complexity description whenever the vertex used for extraction has internal excess of order $H$. The same conclusion holds when extracting using just the external input to the component instead of the total binary input. Indeed one can attach an external source to the component's incoming edges and a sink to its outgoing and loss edges, then use the same path-and-cycle decomposition.

## Binary trees whose dyadic profile is spanned by odd valuations

There is a separate extension for a binary origin. On a fixed topology and fixed receiving support $S$, write $Y_i=2^{c_i}\prod_{q\in S}q^{h_{iq}}$ for the multipliers and use $X=2^a$. Consider a sequence with $a\to\infty$ on which the vectors

$$
\beta=\lim(c_i/a)_i,
\qquad
b_q=\lim(h_{iq}/a)_i \quad(q\in S)
$$

exist. The product identity bounds every entry before taking limits. If $\beta\in\operatorname{span}_{\mathbb R}\{b_q:q\in S\}$, then the tree has $\log z=o(a)$ on the sequence. In particular, if some bounded-size tree has $\log z\ge\delta a$, every accumulation point of these profiles along such a sequence has $\beta$ outside that span. So some limiting linear functional on the rows annihilates all fixed odd transfer columns but evaluates nontrivially on the dyadic column. This rules out a macroscopic binary root whenever its normalized odd transfer columns have full row rank, and includes the case where every row with positive normalized dyadic cost has a fixed odd receiving prime supplying a nonzero limiting valuation at that row only. The other rows can have arbitrary odd transfers, as long as they do not carry a positive limiting valuation at those witness primes. It also recovers the small total dyadic cost case as $\beta=0$.

To prove the assertion, fix a purported large-root subsequence and use the Levin comparison for $X+1,F(Y)$. On a connected exceptional translate through points of the sequence, each defining monomial equation is $X^r\prod_iY_i^{s_i}=C$. Taking each odd $q\in S$ valuation and dividing by $a$ shows $s\cdot b_q=0$. Taking the 2-adic valuation and dividing by $a$ gives $r+s\cdot\beta=0$. The span hypothesis gives $r=0$. Thus the translate is unrestricted in $X$, and $X+1$ remains coprime to the Laurent polynomial in the $Y$ coordinates, which is not zero because it takes the value $z>0$. If it is constant, the large gcd is impossible. Otherwise repeat on the smaller torus. One may regard every new translate as a translate in the original torus and take the same valuation limits for its original-coordinate monomial equations. Hence every surviving translate stays unrestricted in $X$, and the strictly decreasing dimension gives the contradiction.

In fact the span condition can be weakened to a condition on which rows carry the weight. Suppose that each $i$ with $\beta_i>0$ has $b_{q,i}>0$ for at least one $q\in S$. Then again $\log z=o(a)$. Consequently a macroscopic root in a bounded charged binary tree with fixed support forces a row with positive limiting dyadic cost and zero limiting odd transfer to every repeated prime, on each normalized convergent subsequence. In words, a row in such a tree must spend a nonzero fraction of the full binary exponent in its dyadic cost while transferring only $\exp(o(a))$ as odd product. Odd transfers at that row can be nonzero.

For the proof, work on a connected exceptional translate $C=P_0T$ containing a putative large-root subsequence, with $P_0$ an actual point. The limits of the normalized 2-adic and $q$-adic valuation vectors lie in the real cocharacter space of $T$, because the defining monomial equations have fixed right sides. Thus this space contains $(1,\beta)$ and $(0,b_q)$ for every $q\in S$. Choose $M$ so large that $n=(1,\beta-M\sum_q b_q)$ has strictly negative multiplier coordinates on every row where $\sum_q b_{q,i}>0$. All its other multiplier coordinates are zero by the hypothesis. Intersect the rational cocharacter space with the equations fixing the source coordinate to 1 and those zero multiplier coordinates to 0. Rational points are dense in this nonempty rational affine subspace, so there is a rational choice with the same strict negative coordinates. Clear denominators to get an integral cocharacter $\lambda$ with positive source exponent $m$ and nonpositive multiplier exponents $m_i$.

As before $X/X(P_0)=\chi^d$ for a primitive character $\chi$ of $T$. Since $m=d k$ with $k>0$, any point $\chi=s$ of the base of a component of $X=-1$ is hit by $P_0\lambda(t)$ for a $k$th root $t$ of $s$. One has $v_2(t)=-a(P_0)/m<0$, and so $v_2(Y_i(P_0\lambda(t)))=c_i(P_0)+m_i v_2(t)\ge c_i(P_0)>0$. The root polynomial therefore specializes to $-1$ modulo the 2-adic maximal ideal on a point of every component. Coprimality survives every exceptional translate, and the same dimension descent applies. This support test subsumes the span test, since a coordinate in which every $b_q$ vanishes also vanishes on their entire span.

### The stronger root-to-row criterion

The support condition can be weakened further. It is enough that every path from the tree root to a row with $\beta_i>0$ meets at least one row $j$ with $\sum_{q\in S} b_{q,j}>0$. Therefore a macroscopic root must itself have sublinear odd transfer, and there is a path starting at the root and ending at a row whose dyadic cost is a positive fraction of $a$, on which every row has sublinear odd transfer. This applies to arbitrary branching with bounded size.

To see this, each nonconstant monomial $Y^u$ of the tree polynomial contains the root, and its support contains the full path from the root to each included row. This follows by induction from $F_v=-1+Y_v\prod_w F_w$: the sets of variables for different children are disjoint. With the path hypothesis, every nonconstant monomial with $u\cdot\beta>0$ has $u\cdot\sum_q b_q>0$. Choose $M$ so large that the multiplier part $n_Y=\beta-M\sum_q b_q$ has $u\cdot n_Y<0$ for every monomial with $u\cdot\sum_q b_q>0$. All other monomials satisfy $u\cdot n_Y=0$. Preserve these last equations, the source coordinate 1 and the strict inequalities when taking a rational point in the cocharacter space. Clearing denominators and specializing on each fiber component works as above. Individual $Y_i$ can now leave the valuation ring, but each nonconstant monomial has positive 2-adic valuation: it had positive valuation at $P_0$ and its nonpositive cocharacter exponent could only increase it. Thus the constant term $-1$ again prevents the vanishing of the polynomial. This criterion applies on each subsequence with convergent normalized profiles and with $\log z\ge\delta a$ for a fixed positive $\delta$.

### A whole subtree with light odd output

The same exceptional-fiber argument forces a full rooted subtree in which every row has sublinear odd transfer, and at least one has dyadic cost a positive fraction of $a$. Here a full subtree includes all descendants of its root within the charged tree. This is an additional conclusion alongside the root-to-row criterion.

Indeed, for a connected translate as above on which coprimality fails, fix a component $C_-$ of $X=-1$ on which the entire root polynomial vanishes. Let $b=\sum_q b_q$. The real cocharacter space contains $(0,b)$; choose an integral cocharacter of $T$ vanishing on $X$ and exactly the rows with $b_i=0$, with positive exponents $d_i$ on rows with $b_i>0$. This is possible by the same rational approximation with fixed zero coordinates. Its action preserves $C_-$ because it lies in the connected kernel of $\chi$. Work over the function field of $C_-$, letting $Y_i(s)=Y_i\,s^{d_i}$ for the action parameter $s$. Each recursive subtree expression $F_i(s)=Y_i s^{d_i}\prod_j F_j(s)-1$ is a polynomial in $s$. The full root has zero polynomial, so choose a minimal full rooted subtree with $F_i(s)=0$. Every proper descendant polynomial in this subtree is nonzero. The identity $1=Y_i s^{d_i}\prod_j F_j(s)$ then forces $d_i=0$ and all children to have degree zero. Each proper descendant has no zero child; for a nonzero constant $F_v(s)$ in this subtree the identity $F_v(s)+1=Y_v s^{d_v}\prod_j F_j(s)$ has nonzero right side, and again forces $d_v=0$ and its children to have degree zero. Induction shows $b_v=0$ throughout the minimal subtree. On it $F_i(1)=0$ identically along $C_-$.

If all these rows also have $\beta_v=0$, take the real cocharacter direction $(1,\beta)$ and rationally approximate in the affine space fixing its source coordinate and those zero entries. Clear denominators. The resulting cocharacter reaches every component of $X=-1$ from the actual basepoint, leaving all multipliers in the minimal subtree unchanged. Hence at some point of $C_-$ its polynomial is odd, contradicting $F_i(1)=0$ there. Some row in the subtree must have $\beta_v>0$. Finally a purported macroscopic sequence must encounter a coprimality failure on some translate, since otherwise the dimension descent succeeds. This proves the claimed necessary condition for the sequence's normalized profiles.

## Binary transfer through an arbitrary fixed-size charged tree

The binary argument can bound the odd transfer itself
without a restriction on the dyadic profile. Fix the
receiving support \(S\) and a bound on the number of
simple rows in the tree. Then for a simple root
\(z\mid2^a+1\), its total odd output \(D_z=\prod_i T_i\)
satisfies
\[
                             \log D_z=o(a).
\]
The root may still have large height from its dyadic cost.

Suppose to the contrary that \(\log D_z\ge\varepsilon a\)
on an unbounded sequence. Fix the topology and take a
subsequence with limits \(b_q\) of the scaled odd valuation
columns as above. At least one of these columns has a
positive entry. Also \(D_z<z\), by the tree cut, so \(z\)
has logarithmic height at least \(\varepsilon a\). Apply
the Levin argument with \(X=2^a\). On any connected
translate containing the sequence under consideration,
the vector \((0,\sum_q b_q)\) lies in its real cocharacter
space: it follows by taking odd valuations of every
defining monomial equation and dividing by \(a\).
It has nonnegative entries in the multiplier coordinates,
at least one of them positive. The cocharacter space is
rational, so it has an integer vector with the same zero
coordinates and strict signs, obtained by imposing those
zeros before approximating and clearing denominators.

Write \(F_i\) for the polynomial of the full subtree
rooted at row \(i\), with \(F_z\) the whole tree polynomial.
Any irreducible component of \(X=-1\) in the translate
is preserved by this cocharacter, since its source
coordinate is zero. Consider such a component on which
\(F_z\) vanishes identically. Over its function field,
apply the cocharacter with parameter \(t\), and write
\(d_i\ge0\) for the integer multiplier exponents. The
subtree polynomials along this action satisfy
\[
 F_i(t)=Y_i t^{d_i}\prod_{j\ {\rm child\ of}\ i} F_j(t)-1 .
\]
Choose a minimal subtree for which \(F_i(t)\) vanishes
identically. Its proper descendant polynomials are
nonzero. Degree additivity in the defining product
then forces every \(d_j\) in this subtree to be zero,
and \(F_i\) vanishes on the whole component at \(t=1\).
The chosen subtree is proper, since the entire tree
has at least one positive \(d_j\).

The Laurent polynomial \(X+1\) on this translate is
squarefree in characteristic zero (its irreducible
fibres are those of a primitive character). Thus the
common factor \(H=\gcd(X+1,F_z)\) divides the product
of the proper subtree polynomials \(F_i\) in the
Laurent ring, since every common component is covered
by one of them. At each actual point these proper
subtree roots are primes strictly smaller than \(z\).
After adjoining the finitely many denominator primes
of the Laurent coefficients, evaluation is integral
at \(z\) for large \(a\). The divisibility identity
then gives \(v_z(H)=0\), so \(z\) still divides the
value of \((X+1)/H\). That polynomial and \(F_z\) are
coprime. Levin's gcd bound can therefore be applied
on the translate to the divided pair, even when the
original pair has a common component. Its coordinate
heights are \(O(a)\). The resulting exceptional
translates have strictly smaller dimension, preserve
the same limit constraints, and the argument repeats.
This contradicts an unbounded sequence with
\(\log D_z\ge\varepsilon a\).

Consequently a binary group with total odd transfer of
logarithmic size \(\gg a\) cannot have both a bounded
number of charged trees and bounded size per tree
on a fixed receiving support.
