# Large transfers through bounded charged trees

Fix a source prime $p$, which may be 2, and a finite set of odd transfer primes $S$. Work in its [compressed origin group](erdos1052-compressed-suppliers.md), with source value $p^e$. A simple seed root $z$ is an immediate simple recipient of $p^e+1$. Its tree is charged if a simple descendant, including the root, supplies a repeated base. Write $D_z$ for the odd transfer of that tree and $C_z$ for its dyadic cost. Then $2^{C_z}D_z=zA_z$, where $A_z$ is the tree's abundance and $1<A_z<2$.

Suppose the number of charged roots and the number of physical rows in each charged tree are bounded, and every odd transfer from the group is supported on $S$. As $e\to\infty$, the group's complete odd transfer satisfies $\log D_p=o(e)$ under either of these conditions:

- The source is odd and its total self-return is $o(e)$. The charged trees may branch and pay arbitrary dyadic costs.
- The source is binary and the total dyadic cost in its charged trees is $o(e)$. The charged trees may branch and supply repeated bases at any number of their rows.

For a binary source there is a second sufficient condition. Each charged tree may be a unary chain with only its bottom vertex supplying repeated bases, with arbitrary dyadic costs. It is also enough that the path to the single charged bottom vertex has uniformly bounded side subtree roots.

In particular there are only finitely many unitary perfect numbers in either binary regime with $D\ge\exp(\delta a)$ for fixed $\delta>0$. These regimes bound the complexity of charged trees and allow arbitrary uncharged trees and residual width. The bound is qualitative.

## The gcd comparison

We use [Levin's multivariable gcd theorem](https://link.springer.com/article/10.1007/s00222-018-0831-z) in its [outside-$S$ formulation](https://www.math.columbia.edu/~goldfeld/JNT-ALevin.pdf#page=45). For a finite prime set enlarged to contain denominators, and fixed coprime Laurent polynomials $f,g$, the sum of the common positive valuation weights of $f,g$ outside that set is at most $\varepsilon$ times the maximum coordinate height on rational $S$-unit points, outside finitely many translates of proper algebraic subgroups of the torus. This formulation follows by clearing Laurent monomials, which are units outside the prime set. All logarithmic heights below are the usual absolute ones. In both applications the input coordinates have height $O(e)$, so an outside prime common divisor of size at least $\exp(\delta e)$ forces the points into the exceptional translates for sufficiently small fixed $\varepsilon$.

We repeatedly use the same reduction. Pass to an infinite subsequence in one exceptional translate and one connected component of it. A connected subtorus is defined by a saturated lattice of integral monomial relations. A rational point of the translate on the subsequence supplies a rational basepoint. Monomial coordinates on its connected subtorus therefore express the new parameters as fixed rational multiples of monomials in the original coordinates. They are $S$-units after adjoining the finitely many primes of the basepoint, and their heights are still $O(e)$. Enlarging $S$ any finite number of times does not remove a common prime tending to infinity. Each proper restriction decreases dimension, so this procedure terminates.

### A separated source coordinate

Fix an ordinary polynomial $F(Y_1,\ldots,Y_t)$. Take $X=p^e$ and rational $S$-units $Y_j$ with heights $O(e)$ and $v_p(Y_j)=o(e)$ for each $j$. If $z\mid X+1$ and $z=F(Y_1,\ldots,Y_t)$ is an odd positive prime, then $\log z=o(e)$.

Indeed, an unbounded sequence with $\log z\ge\delta e$ would have a large outside-$S$ gcd for $X+1,F(Y)$. If $F$ is constant the conclusion is immediate. Otherwise the two polynomials are coprime. A defining relation on an exceptional translate has form $X^r\prod_jY_j^{s_j}=c$. Its $p$-adic valuation forces $r=0$, since $v_p(X)=e$ and the remaining valuations are $o(e)$. Hence the translate is unrestricted in the $X$ coordinate. After reparametrising its $Y$ coordinates, $X+1$ and the new Laurent polynomial in the $Y$ parameters remain coprime. The latter is not identically zero because its values on the subsequence are positive primes. If it is constant, $z$ is bounded. Otherwise the new $Y$ parameters still have $p$-adic valuations $o(e)$, so another gcd comparison strictly reduces their dimension. This contradicts the purported large prime.

For a charged binary or odd-source tree, fix its rooted topology along a subsequence and set $Y_v=2^{c_v}T_v$, where $c_v=v_2(v+1)$ and $T_v$ is all the odd transfer from row $v$ to repeated bases. The root is a fixed polynomial in these $Y_v$, using the recurrence $v=Y_v\prod_{w\text{ child}}w-1$. Their product is $zA_z<2z\le2(p^e+1)$, so each height is $O(e)$. For an odd source $v_p(Y_v)$ is at most the total self-return in that origin, and for source 2 it equals $c_v$. Under the stated respective assumptions these valuations are $o(e)$. The comparison therefore bounds each charged root, and $D_z<z$ by the tree identity.

### A separated odd transfer at the bottom of a unary chain

Let one charged tree have a unary path from its root to its unique charged site, which is terminal. Put $Y_i=2^{c_i}$ for the dyadic multipliers on this path and let $T$ be the odd transfer at its bottom. The recurrence makes its root

$$
z=M(Y)T-K(Y),
$$

where $M(Y)=\prod_iY_i$ is a unit monomial on the torus. The same form holds if each side subtree of this path has bounded root, after fixing those values on a subsequence and absorbing their product into the monomial coefficient. The core of the argument applies whenever $T$ has an unbounded valuation at a fixed odd prime different from $p$.

Suppose $\log T\ge\delta e$ on an unbounded sequence. All coordinates $X=p^e,Y_i,T$ have height $O(e)$, by the tree identity or divisibility into its leading product. For source 2, such a sequence has a subsequence on which $v_q(T)\to\infty$ at some fixed $q\in S$. In the odd-source version assume such a $q\ne p$ exists. The prime $z\ge T$ divides both $X+1$ and $MT-K$. These are coprime, since the leading coefficient in $T$ is a unit in the Laurent ring of the other coordinates. Any defining monomial relation of an exceptional coset has zero coefficient on $T$, by taking $v_q$ and using that $X$ and the $Y_i$ are $q$-adic units. Thus the coset is unrestricted in $T$. After restriction the leading coefficient in $T$ remains a unit monomial, and $X+1$ remains a nonzero Laurent polynomial independent of $T$, since $X$ is unbounded on the subsequence. Hence coprimality survives restriction. The next comparison again forces a proper coset omitting $T$, reducing dimension. This contradiction proves $\log T=o(e)$ for binary chains, with no bound on their individual dyadic costs.

### Adding up the transfers

Direct output from $p^e+1$ on fixed odd support contributes log weight $O_S(\log(2+e))$ for fixed $p$. For each contributing $q\ne p$, odd lifting writes its valuation as a constant depending on $p,q$ plus $v_q(e)$, and $\prod_{q\in S} q^{v_q(e)}\mid e$. A direct return at an odd source to its own prime is impossible. The bounded number of charged roots and the preceding individual bounds therefore give $\log D_p=o(e)$. In the binary case, if $\log D\ge\delta' a$ for any fixed $\delta'>0$, this rules out unbounded $a$. The [bounded-exponent Lean theorem](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1) turns that into finiteness.

For a component with fixed repeated bases in which each origin meets the first condition, let $H=\sum_p e_p\log p$ be its total log height and $I$ its external incoming odd product. If $H\to\infty$, the sum of the origins' outgoing log transfers is $o(H)$, by the preceding argument for all exponents that grow. In the exact balance for the component, every incoming unit is either internal or part of $I$. Thus $\log I=H-o(H)$. In particular, if its internal valuation graph has only cross-transfers and its total number and sizes of charged simple trees are bounded, the component cannot grow with $\log I\le(1-\eta)H$ for any fixed $\eta>0$. The components may have unbounded uncharged trees, and the incoming transfers may come from moving outside bases.
