# Direction-free transfer costs in each binary cyclotomic layer

Let $a=2^t m$ be the binary exponent of a unitary perfect number, with odd $m$ and $t\ge1$. Write $k=2^t$. For each $d\mid m$, let
\[
 F_d=\Phi_{2d}(2^k),\qquad
 T_d=k\varphi(d),\qquad Z_d=k\frac{d}{\operatorname{rad}(d)},
\]
where $\operatorname{rad}(1)=1$. Work in the layer consisting of the direct repeated factors of $F_d$ and the disjoint simple trees rooted at its simple prime factors. Let $C_d$ be the dyadic cost of those trees. Select odd transfer factors at simple physical rows with support $S$ of size at most $s$. Leave all direct repeated factors unselected. Let $W_d$ be the remaining layer transfer, including unselected factors at selected rows, and set
\[
 B_d=C_d+1+\log W_d,\qquad \Pi=\prod_{q\in S}\max(1,\log q),\qquad
 L_d=\log\big(2+\Pi(1+\log(2+T_d))\big).
\]

A selected tree contains at most $J$ selected rows. Apart from $E_d$ exceptional selected trees, it either has an uncharged Mersenne terminal or is unary with all its odd transfer at the terminal. In the unary case the selected factor $U>1$ has arbitrary valuation vector supported on $S$, and its unselected cofactor $V$ has $\log V\le G$. Define a short terminal to be a selected terminal of such a unary tree of total cost at most $t/2$. A tree satisfying the uncharged-terminal alternative is counted there. Then
\[
 \frac{t}{\Pi(1+G)}\ll_s \log B_d+
 \left(1+J\left[\sqrt{\frac{C_d}{\log(2+C_d)}}+
 \frac{C_d}{t+1}+E_d\right]\right)L_d.                       \tag{1}
\]
If the layer contains no short terminal, the stronger version with $\log Z_d$ on the left also holds.

In particular for fixed $S$, bounded $G$, $d\le\exp(O(t))$, and $E_d=o(t/\log(2+t))$, the inequality $\log W_d\le\exp(\epsilon t)$ for sufficiently small fixed $\epsilon>0$ implies $C_d\gg t^2/\log(2+t)$. This applies to the initial layer $d=1$ independently of the size and factors of the odd index $m$. The other binary layers need no support or topology assumptions. It bounds how close the full transfer can come to $2^a$, since $a-\log_2 D>C_{\rm bin}-1\ge C_1-1$, with $C_{\rm bin}$ the full binary cost. The layer bounds can also be added in disjoint layers.

## The cyclotomic correction in the real comparison

The [binary layer identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer) gives
\[
 \log F_d=T_d\log 2+R_d,
 \qquad R_d=\sum_{c\mid d}\mu(d/c)\log(1+2^{-kc}),
 \qquad |R_d|<2^{1-Z_d}.                                   \tag{2}
\]
The last bound holds because every $c$ with nonzero coefficient is at least $d/\operatorname{rad}(d)$. The simple trees of the layer have abundance $A_d=2^{C_d}D_d/F_d\in[1,2)$, where $D_d$ is its whole odd transfer. In particular $\log D_d\le \log F_d+\log 2\ll T_d$.

Sort the selected factors $D_i$ by their heights $h_i=\log D_i$. After freezing the first $j<r$ of them, write $P_j=\prod_{i>j}D_i$ and $B_j=B_d+\sum_{i\le j}h_i$. Compute the leading value of the layer product by keeping every inactive subtree exact and omitting the subtracted one at each active simple row, as in the [ordered transfer argument](erdos1052-ordered-transfer-cost.md#freezing-the-smallest-transfers). The virtual top row for this layer is simply the product of its seed roots and direct repeated factors, with no subtraction. Its leading value is an integer $A_jP_j$ with
\[
 \log A_j\le B_j,\qquad
 0\le1-\frac{F_d}{A_jP_j}\le\sum_{i>j}D_i^{-1}.
\]
The same ancestor-chain estimate applies, since the virtual top row adds no error. The logarithmic form
\[
 \Lambda_j=\log(A_jP_j)-T_d\log 2
\]
is nonzero, because the odd factor $P_j>1$ makes $A_jP_j$ different from a power of two. This avoids any assumption on the sign of the cyclotomic correction. If $h_{j+1}\ge\log(2r)$, the two error estimates give
\[
 |\Lambda_j|\le 2r\exp(-h_{j+1})+2^{1-Z_d}.
\]
Apply the [weighted real logarithm comparison](erdos1052-ordered-transfer-cost.md#a-logarithmic-comparison-at-each-site) with the fixed logarithms from $\{2\}\cup S$ and the moving last argument $A_j$. The coefficient parameter is at most $O(1+(T_d+1)/B_j)$, since $\log P_j\le\log D_d\ll T_d$. Also $r\le C_d\le B_j$, since each selected row is simple and costs at least one. We obtain
\[
 \min(h_{j+1},Z_d)\ll_s \Pi B_j(1+\log(2+T_d)).              \tag{3}
\]
The case of smaller $h_{j+1}$ satisfies this bound directly. If $A_j=1$, omit its logarithm as in the ordered argument.

Choose a multiplier $K$ greater than one with $\log K=O_s(L_d)$ so that whenever the comparison in (3) remains below $Z_d$, one has $B_{j+1}\le K B_j$. Inductively $\min(h_{j+1},Z_d)\le B_d K^{j+1}$. Indeed if $B_dK^j\ge Z_d$ the claim is immediate, and otherwise every preceding comparison is unsaturated. If all comparisons remain unsaturated, the exact layer identity gives $\log F_d\le B_r\le B_d K^r$. Since $T_d\ge Z_d$ and (2) gives $\log F_d\gg Z_d$, the first saturation or the final identity gives $\log Z_d\le\log B_d+O_s((r+1)L_d)$ whenever comparison is continued through all sites.

For Wall's number, $a=18$ and the layer at $d=9$ has $F_9=37\cdot109=4033$, compared with $2^{T_9}=4096$. Mark one copy of 5 at each of the simple rows 19 and 109. The leading value is $40\cdot110=4400$ before freezing, and $37\cdot110=4070$ after freezing the copy at 19. The two comparisons thus lie on opposite sides of the dyadic target. Their relative errors from $F_9$ are less than $2/5$ and $1/5$, respectively, as required by the ordered estimate.

## Stopping at the first short terminal

At a simple seed root in the layer the order of two has dyadic part $2^{t+1}$, so the root is $1\bmod 2^{t+1}$. The [short-terminal argument](erdos1052-direction-free-terminal-cost.md#lower-height-for-a-short-unary-terminal) applies unchanged to give
\[
 \log(2+\log U)\gg_s \frac{t}{\Pi(1+G)} .
\]
Here $U$ is the **selected** factor at that terminal. Since $\log Z_d\ge t\log2$, the logarithm of $2+\min(\log U,Z_d)$ obeys the same lower bound up to the implied constant. Before the first short terminal in the height ordering there are only selected sites in the other trees. Their number is
\[
 r_0\ll J\left(\sqrt{\frac{C_d}{\log(2+C_d)}}+\frac{C_d}{t+1}+E_d\right).
\]
Indeed distinct trees with an uncharged terminal pay for distinct prime Mersenne indices, while each non-short unary tree costs more than $t/2$. Applying (3) through the first short terminal proves (1). If there is no short terminal, use the final identity comparison above with $r\le r_0$, yielding the stated bound with $\log Z_d$.

## Sharing the Mersenne budget across good layers

For $N$ layers with $d\le\exp(O(t))$, suppose uniformly that $S$ is fixed, $G$ is bounded, $J$ is fixed, $C_d$ is polynomially bounded in $t$, and $\log W_d\le\exp(\epsilon t)$ with small enough fixed $\epsilon$. The comparisons before inserting the terminal count force each layer to have $\gg t/\log(2+t)$ non-short sites. The Mersenne terminals chosen in their trees are all distinct across the layers as well as within a layer. Therefore
\[
 N\frac{t}{\log(2+t)}\ll
 \sqrt{\frac{C_{\rm bin}}{\log(2+C_{\rm bin})}}+
 \frac{\sum_d C_d}{t+1}+\sum_d E_d .
\]
If every non-short tree in these layers has a Mersenne terminal and there are no exceptions, the two last terms can be dropped. Setting $X=Nt/\log(2+t)$ gives $C_{\rm bin}\gg X^2\log(2+X)$, a stronger dependence on the number of layers than summing the separate bounds. The stated topology and support restrictions still leave arbitrary binary forests outside the estimates.

## Branching trees with tied valuations

The ordered comparison also accepts selected branching trees whose only shared constraint is one common $S$-supported integer $Y>1$ across their selected multipliers. At a row $v$ write the whole odd multiplier as $L_vY^{w_v}$, where $w_v>0$ at marked sites and $w_v=0$ elsewhere. Select $Y^{w_v}$ and count the odd factor $L_v$ in the unselected transfer. Assume the total weight $\sum_v w_v$ is bounded by a fixed $R$. The vector of valuations of $Y$ may vary arbitrarily, and the trees can have any branching or depth. If
\[
 C_z+\sum_v\log L_v\le G',
\]
where $C_z$ is the cost of the tree, then every selected site in it satisfies
\[
 \log(2+\log Y^{w_v})\gg_{s,R}\frac{t}{\Pi(1+G')} .          \tag{4}
\]
Thus in (1) these trees may be admitted in addition to the stated alternatives, with all their selected sites counted as short. Replace $G$ by $\max(G,G')$ and allow the constant to depend on $R$. In particular such a tree need not have an uncharged terminal. A growing allowance $G'$ is permitted as long as (4) still dominates the logarithmic comparison before the first short site.

To prove (4), evaluate the row equations as polynomials with $Y$ indeterminate. The root is $F(Y)$ for an integral polynomial $F$ of degree at most $R$. Its coefficient sum norm is at most $2^{2C_z}\prod_v L_v$: at each row the product part has norm at least one, so subtracting one adds a factor at most two to the product bound, and the number of rows is at most $C_z$. The polynomial $P(Y)=F(Y)-1$ is nonconstant because there is a selected site, and $P(Y)=z-1\ne0$ at the actual value. Its coefficients have logarithmic height $O(1+G')$.

Factor $P$ over the $2$-adic algebraic closure, using the extension of $v_2$ with $v_2(2)=1$. A root $\alpha$ with $v_2(\alpha)\ne0$ contributes at most zero to $v_2(Y-\alpha)$ because $Y$ is odd. For a unit root, apply [Yu's bound](https://doi.org/10.1515/FORUM.2007.009) in $\mathbb Q(\alpha)$ to $Y/\alpha-1$. The algebraic degree is at most $R$ and the logarithmic height of $\alpha$ is $O_R(1+G')$. For instance the Cauchy root bound controls every conjugate and the leading coefficient of its primitive minimal polynomial divides that of $P$. The coefficient parameter for the primes dividing $Y$ is $O(1+\log Y)$, and the coefficient of $\alpha$ is $-1$. Hence each such contribution is $O_{s,R}(\Pi(1+G')\log(2+\log Y))$. Add these bounds with multiplicity and add the leading coefficient's $O(1+G')$ valuation. The source order gives $v_2(P(Y))=v_2(z-1)\ge t+1$, proving (4). In particular no assumption on simplicity of the $2$-adic roots of $F-1$ is required.
