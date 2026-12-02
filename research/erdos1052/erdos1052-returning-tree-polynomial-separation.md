# Growing simple trees over one repeated prime

Consider a fixed rooted tree of growing residual rows, with repeated origin $p^e$, $p\to\infty$, and all other vertices simple. Each successor sends a single factor to each of its simple children, a power of $p$ back to the repeated origin, and a fixed odd factor to the fixed exterior. The root sends no factor to $p$. There is no restriction on the branching of this tree.

Two conclusions hold.

- If $e$ is fixed and there is a return, then the least simple leaf has size $p^{o(1)}$ in any unbounded family. The same conclusion holds for fixed even $e$ without returns, provided there is a simple leaf.
- At any exponent, a set of simultaneous returns forces dyadic cost in the tree remaining after those rows are cut off. In particular an even-exponent tree of depth at most two cannot have all its leaves return. At fixed exponent, such a tree also cannot have a return with only one nonreturning leaf.

These are local exclusions for a single growing repeated origin with fixed exterior. They apply to any such group in a proposed width-nine family, without making claims about the other width-nine configurations.

## Subtree abundance

At a vertex $x$ with fixed odd exterior factor $F_x$ and dyadic cost $c_x\ge1$, put $a_x=F_x2^{c_x}$. For a simple vertex, let $v_x\ge0$ be its return valuation. The simple vertex equation and the repeated origin equation take the forms

$$x+1=a_xp^{v_x}\prod_{y\text{ child of }x}y,\qquad
p^e+1=a_0\prod_{y\text{ child of the origin}}y.$$

In a simple subtree rooted at $x$, let $C_x,K_x,V_x$ be the sum of the costs, product of the exterior factors and sum of the return valuations, respectively. If $A_x$ is its abundance, cancelling the simple inputs gives

$$xA_x=2^{C_x}K_xp^{V_x}.$$

Use $C,K,V,A$ for the analogous data on the whole growing group, with the origin included. Then

$$ A=2^CK/p^D,\qquad D=e-V\ge1,$$

since the return budget does not exceed $e$, while $2^CK\ge2$ and $A<2$. The subtree identity is valid independently of the shape or number of branches.

## Fixed exponent and polynomially large simple rows

Suppose $e$ is fixed and each simple row is at least $p^\varepsilon$ for a fixed $0<\varepsilon\le1$. Fix all return valuations on a subsequence and fix $b=C\bmod D$. Put $j=(C-b)/D$ and $\beta=(2^bK)^{1/D}$. Then $p/(\beta2^j)=A^{-1/D}\to1$, and $C=O(\log p)$.

For every simple subtree define $z_x=(2^{C_x}K_xp^{V_x})^{-1}$. These satisfy $z_x=O(p^{-\varepsilon})$. If $B_x=\prod_y A_y$ over the immediate children of $x$, the abundance identities give

$$A_x=B_x(1+z_x A_x)=\frac{B_x}{1-z_x B_x}.$$

Thus $A$ is a rational analytic function $\mathcal H$ of the $z_x$ and of $z_0=p^{-e}$, namely $(1+z_0)\prod_y A_y$ for the children of the origin. It has value 1 at the zero vector. Write $Z=p/(\beta2^j)$ and

$$W_x=2^{-C_x}K_x^{-1}(\beta2^j)^{-V_x},\qquad W_0=(\beta2^j)^{-e}.$$

Since $Z\to1$, all the $W_x$ are $O(p^{-\varepsilon})$. Substitute $z_x=W_xZ^{-V_x}$ for simple vertices and $z_0=W_0Z^{-e}$. The equation

$$Z^D\mathcal H\bigl(W_0 Z^{-e},(W_x Z^{-V_x})_x\bigr)=1$$

has derivative $D\ne0$ in $Z$ at $(Z,\mathbf W)=(1,0)$. Its analytic solution through that point has rational Taylor coefficients, obtained successively from the equation. Taylor expansion to a fixed degree $N$ with $\varepsilon(N+1)\ge2$, and multiplication by $\beta2^j$, now give

$$ p=\beta 2^j+\sum_{i=1}^{m}b_i2^{s_i}+O(p^{-1}).\tag{1}$$

Each $b_i$ is a fixed real algebraic number, and the $s_i$ are integer linear forms in $j$ and the costs $c_x$. Their absolute values are $O(\log p)$. Every term of positive Taylor degree individually has scale $o(2^j)$, since it is proportional to $2^j$ times a nonconstant monomial in $\mathbf W$.

Group the dyadic powers whose exponent differences stay bounded along a subsequence, fixing the integer differences. After combining terms, the remaining distinct exponent scales have pairwise differences tending to infinity in absolute value. Apply the two-place Subspace Theorem to the vector consisting of $p$ and the remaining dyadic powers, including $2^j$. Use the linear form in (1) and the other coordinate forms at infinity and use coordinate forms at 2. Because $p$ is odd, the product over the two places is just the error in (1). Clearing dyadic denominators preserves that product and makes the vector primitive, with height $p^{O(1)}$. If the error vanishes on an infinite subsequence, use the resulting exact equality directly. Otherwise the theorem gives a fixed nontrivial rational linear relation on an infinite subsequence. It must involve $p$, since distinct separated dyadic scales cannot satisfy a fixed nontrivial linear relation. In either case we obtain an exact expression for $p$ as a fixed linear combination of those dyadic powers. Its leading term is $\beta2^j$ by division by $2^j$. [H. P. Schlickewei, *On linear forms with algebraic coefficients and Diophantine equations*](https://doi.org/10.1016/0022-314X(77)90073-7)

## The real contradiction

Substitute the exact expression for $p$ into the recursive tree equations, computing the simple rows upward from the leaves. The origin equation becomes a finite sum of fixed real algebraic coefficients times dyadic powers, vanishing on the subsequence. Again group exponent differences that remain bounded and fix those differences. Each group cancels exactly, because dividing by the largest separated scale forces its coefficient to vanish, then gives the same conclusion for each remaining scale.

The exponent differences fixed in this way, together with $C-Dj=b$, are affine integer relations in the vector of costs and $j$. For an integer direction preserving all these relations, take the difference between two of the surviving exponent vectors. Choose the later vector so that $j$ and every growing individual cost increase strictly, every bounded cost stays fixed, and each gap between $j$ and a lower power in the exact expression for $p$ increases strictly. This is possible after passing to a subsequence on which each cost is either constant or tends to infinity. Replace every dyadic power $2^s$ by $2^{s_*}T^{\Delta s}$ for $T>0$, using the earlier vector and this direction. All grouped cancellations are preserved. We obtain exact tree identities of Laurent polynomials in $T$, with the cost relation still holding and with $p(T)\to+\infty$ as $T\to\infty$ by its positive leading term. All simple rows tend to $+\infty$ as well: a returning leaf contains a positive power of $p(T)$, a nonreturning leaf has a growing cost, and the other rows follow by the upward recursion.

Let $(T_0,\infty)$ be the positive component of $p(T)>0$ containing all large $T$. Every simple row is positive throughout this component. Indeed, if a simple row vanishes at some $T$ in the component, its parent is $-1$ there and subsequently tends to $+\infty$. Its parent therefore also has a zero in the component, unless the original row was already a direct child of the repeated origin. Propagating the zeros upward gives a zero on a direct child, impossible since the product of those children, times $a_0(T)$, equals $p(T)^e+1>0$. Continuity and eventual positivity then prove the assertion for all simple rows.

If $T_0>0$, we have $p(T)\to0$ as $T\downarrow T_0$, while all coefficients and all simple rows stay bounded by the recursion. If $T_0=0$, cancelling the exact positive tree identities and using the cost relation gives $p(T)^D A(T)=\prod_x a_x(T)=(\beta\,2^{j_*}T^{\Delta j})^D$. Hence $0<p(T)<\beta\,2^{j_*}T^{\Delta j}\to0$, since $A(T)>1$ and $\Delta j>0$. All $a_x(T)$ stay bounded as $T\downarrow0$ because the cost directions are nonnegative, so the simple rows are again bounded by recursion. In either case any returning row tends to $-1$, contrary to positivity. This excludes every returning tree under the assumed polynomial lower bound.

If there are no returns and $e$ is even, $p(T)^e+1>0$ for every $T>0$, regardless of the sign of $p(T)$. Each leaf has a growing cost and is $a_x(T)-1$, so it has a positive zero somewhere on $(0,\infty)$. Propagation to a direct child is again impossible. This proves the even no-return claim.

The least simple row is a leaf, since a simple row strictly exceeds each simple child. If its size failed to be $p^{o(1)}$ there would be a subsequence admitting the polynomial lower bound just excluded.

## A cut across simultaneous returns, without fixing the exponent

Choose a nonempty antichain $U$ of returning vertices. Let $I$ be the vertices remaining when all subtrees rooted at $U$ are removed, with the origin included. Set $t=\min(e,\min_{u\in U}v_u)$, and let $C_I,K_I,V_I$ be the sums of costs and return valuations and product of exterior factors on $I$, respectively. Replace every cut child by $-1$ and evaluate the remaining equations upward at the original $p$. The resulting root expression $R$ is congruent to $p^e$ modulo $p^t$, since each cut row is $-1$ modulo $p^t$. It is a nonzero odd integer, even if some substituted rows become negative. At each retained vertex the absolute value of the substituted expression is at most

$$ (a_x+1)p^{v_x}\prod_{y\text{ retained child}}\max(1,|R_y|),$$

where $v_0=0$. Thus $p^t\le |R|\le p^{V_I}\prod_{x\in I}(a_x+1)$. Since $a_x\ge2$, this proves the cost bound

$$C_I\ge (t-V_I)\log_2p-\log_2 K_I-|I|\log_2(3/2).\tag{2}$$

For the cut consisting of the highest returning vertices, $V_I=0$. If all leaves return and the other costs above the cut are bounded, (2) is impossible for growing $p$. In particular, if $e$ is even then the origin has cost one and each direct simple child is $1\bmod4$ because it divides $(p^{e/2})^2+1$. Thus every even tree of depth at most two with all leaves returning is excluded at any exponent.

More generally suppose all non-leaf costs are bounded, at least one vertex returns, and only one leaf does not return. It must survive the highest-return cut, since otherwise all costs in $I$ would be bounded. In (2) its cost is at least $t\log_2 p-O(1)$, so its physical row is $\gg p$. The returning leaves are also $\gg p$, and all other simple rows exceed their leaf descendants. Therefore the fixed-exponent exclusion above applies. This includes the stated depth-two situation for even $e$.
