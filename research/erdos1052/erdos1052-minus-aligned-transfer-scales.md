# Cost of large transfers aligned with the binary minus sign

Let $a=v_2(n)$ for a unitary perfect number, $D$ its binary transfer, and $C$ the dyadic cost of its binary simple forest. Select one nontrivial odd transfer factor $D_i$ at each of $r\ge1$ distinct physical rows of that forest. Suppose the selected product $Q=\prod_iD_i$ divides $2^a-1$. Write $W=D/Q$ for the remaining transfer. Sort $h_i=\log_2 D_i$ in increasing order and partition this list into $b$ nonempty consecutive blocks of sizes $m_1,\ldots,m_b$. Within each block suppose the largest $h_i$ is at most $\kappa$ times the smallest. Then
\[
 a<\bigl(C+\log_2W+\log_2(3r/2)\bigr)
       \prod_{j=1}^b (1+\kappa m_j)
 \le \bigl(C+\log_2W+\log_2(3r/2)\bigr)
       (1+\kappa r/b)^b.\tag{1}
\]

This estimate has no restriction on the support of $D$, the number of unselected sites, or the topology of the forest. The assumption $Q\mid2^a-1$ is essential to this proof. Direct seed factors cannot be selected under it, so $r\le C$.

## Freezing the smaller sites

Freeze the first $j<r$ selected factors at their actual values, and put $Q_j=\prod_{i>j}D_i$. As in the [ordered transfer estimate](erdos1052-ordered-transfer-cost.md#freezing-the-smallest-transfers), a row is active if it has an unfrozen selected factor in its descendant tree. Keep the actual values of inactive subtrees. At each active row omit the subtraction of one when evaluating its leading value. The binary leading value is $L_j=A_j Q_j$, with $A_j$ a positive integer and
\[
 A_j\le 2^C W\prod_{i\le j}D_i.
\]
This follows by bounding each omitted subtree's root by the product of its dyadic multipliers and all of its repeated outputs. Every simple prime is supplied by one row, so no factor is charged twice across the active cut.

The relative error satisfies
\[
 0<L_j-2^a\le L_j\sum_{i>j}D_i^{-1}.
\]
Indeed the error at the root is bounded by the sum of reciprocal leading values at the active vertices. Assign each active vertex to one deepest active transfer site in its descendant tree; the reciprocal values along the assigned ancestry path sum to at most the reciprocal of that site's selected factor. The binary root costs zero, but its reciprocal contribution and the positive dyadic costs of the odd ancestors together still give the same geometric bound. This is the [leading-deficit estimate](erdos1052-index-aligned-transfer-cost.md#the-minus-side-of-the-binary-exponent); enlarging the summation from deepest active sites to all unfrozen sites only weakens it.

Since $Q_j\mid 2^a-1$, the positive integer $L_j-2^a+1$ is a multiple of $Q_j$. Thus
\[
 1-1/Q_j\le A_j\sum_{i>j}D_i^{-1}\le\frac{(r-j)A_j}{D_{j+1}}.
\]
As $Q_j\ge3$, taking logarithms gives
\[
 h_{j+1}\le C+\log_2W+\sum_{i\le j}h_i+\log_2(3r/2).
 \tag{2}
\]
Set $L_*=C+\log_2W+\log_2(3r/2)$. At the start of a block of $m_i$ sites, equation (2) bounds the first height by $L_*$ plus the total height already frozen. Every height in the block is at most $\kappa$ times this bound. Freezing the whole block therefore multiplies $L_*$ plus the frozen height by at most $1+\kappa m_i$. Finally the exact binary abundance gives $a<C+\log_2D$, so iteration proves (1). The second inequality follows by the arithmetic-geometric mean inequality.

More generally, without assuming $Q\mid 2^a-1$, let $R_j$ be the least positive residue of $-2^a$ modulo $Q_j$. At a block start $j$, the leading deficit is at least $R_j$. Thus if $R_j\ge\eta Q_j$ for every block start and some $\eta>0$, the same argument gives (1) with $\log_2(r/\eta)$ in place of $\log_2(3r/2)$. The arithmetic condition is then a lower bound on specific suffix residues, not a restriction on transfer support.

For an exact local example, take $a=18$ and the seed $5\cdot13\cdot37\cdot109$. Keep simple paths $13\to7$ and $109\to11$, and declare $5,19,3$ repeated. The root 37 supplies 19 and the row 11 supplies three. The two copies of five come from the seed and row 109, so $D=5^2\cdot19\cdot3$ and $C=8$. Select $3,19$, whose product divides $2^{18}-1$. The root leading values before and after freezing three are 296,400 and 269,230. The leading deficits plus one are 34,257 and 7,087, divisible by 57 and by 19 respectively. This verifies both suffix comparisons in a consistent local binary forest, without asserting a residual completion.

## Consequences

If the whole transfer is selected, so $W=1$, the singleton blocks give
\[
 a<2^C\bigl(C+\log_2(3C/2)\bigr).
\]
Thus in the minus-aligned regime $C\ge\log_2 a-\log_2\log_2 a-O(1)$ as $a$ grows, even when the support varies. More generally, if $C+\log_2W\le a^{1-\eta}$ with fixed $\eta>0$, then there are at least $(\eta-o(1))\log_2 a$ selected physical sites by taking singleton blocks.

With $W=1$ and fixed $b,\kappa$, equation (1) gives $C\gg_{b,\kappa}a^{1/(b+1)}$ using $r\le C$. If the blocks are exact ties and the sites are simple terminals whose full odd outputs equal their selected factors, the bound is stronger. Within a block a row has value $2^cD_i-1$, so distinct rows require distinct positive costs. Hence $C\ge\sum_i m_i(m_i+1)/2\ge r^2/(2b)$ and
\[
 C\gg_b a^{2/(b+2)}.
\]
For a single block this gives $C\gg a^{2/3}$ without a fixed receiving support or a logarithmic loss. These are restrictions on how a near-full binary transfer can be assembled from large receiving primes of the minus sign. They do not bound $a$ when the alignment fails or the binary cost can grow freely.
