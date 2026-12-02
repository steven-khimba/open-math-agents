# High-phase transfer concentration for branching trees

Let $a=2^t m$ be the binary exponent of a unitary perfect number, with $m$ odd and $t\to\infty$. Let $D$ be its binary transfer to repeated bases. Fix a finite set $S$ of odd receiving primes and suppose the part of $D$ outside $S$ has logarithm $o(a)$. An individual simple seed root $z$ has layer index $d\mid m$ and hence

\[
 z\mid 2^{2^t d}+1,\qquad z\equiv1\pmod{2^{t+1}}.
\]

A charge is a nontrivial odd transfer at a physical row. The conclusions below allow arbitrarily many branches and any number of rows in the whole binary forest.

## Fixed branching patterns

Suppose all but $o(a)$ of the logarithmic indirect transfer into $S$ belongs to a collection of selected trees. For each selected tree, choose one of finitely many rooted shapes with prescribed dyadic costs, and one of finitely many fixed odd integers $Q>1$. At each vertex $v$, the odd repeated multiplier is $L_v Q^{w_vh}$, with fixed positive odd $L_v$, nonnegative integer $w_v$, and common exponent $h\ge1$ for that tree. At least one $w_v$ is positive. The fixed factors may include primes outside $S$. Composing the row equations gives a fixed polynomial $F(Y)$ with integer coefficients from each shape, where $z=F(Q^h)$. Assume that all odd $2$-adic roots of $F(Y)-1$ are simple. This is automatic when the variable multiplier occurs at one site with $w_v=1$, since $F(Y)$ is then affine. The location of that site is unrestricted, and its tree can have uncharged or fixed-charge branches.

There is a positive function $\eta(t)\to0$ such that the following hold.

1. If $m$ is bounded, the number of selected roots is bounded, and $\log D=o(a)$.
2. The same transfer conclusion holds if $m=o(\eta(t)^{-2})$.
3. If $F(0)\ne1$ for each selected pattern, the same conclusion holds when, for every chosen $Q$, the part $m_Q$ of $m$ coprime to $Q$ is $O(\sqrt m)$. This allows arbitrarily large $m$. In particular $F(0)\ne1$ holds when there is just one variable charge site, even when it is internal.

To prove these statements apply the [moving gcd comparison](erdos1052-moving-support-transfer-gcd.md#keeping-the-source-coordinate-separate) to $X=2^{e'}$, $Y=Q^h$, $e'=2^t d$, and the polynomials $X+1,F(Y)$. The tree identity bounds $Q^h$ by $z$ because every dyadic cost is positive and the tree abundance is less than two. The common prime $z$ is at least $2^{t+1}+1$, so eventually outside the fixed set of unit places. At the place 2 the variable $Y$ has zero valuation, whereas $v_2(X)=e'$. Consequently the comparison gives $\log_2 z=o(e')$, with a uniform bound $\log_2 z\le\eta(t)e'$ across all the finitely many patterns and all layers $d$. Uniformity follows by choosing a violating root on a subsequence. In particular $h=O(\eta(t)2^t d)$.

For each fixed $F$, the odd $2$-adic roots $\xi$ of $P=F-1$ have small disjoint neighbourhoods in which

\[
 v_2(P(Y))=v_2(Y-\xi)+v_2(P'(\xi)).
\]

This follows by polynomial Taylor expansion at each simple root. On the compact complement in the odd $2$-adic units the valuation of $P$ is bounded. Hence for large $t$, the congruence $P(Q^h)\equiv0\pmod{2^{t+1}}$ puts $Q^h$ into at most $\deg P$ classes modulo $2^{t-O_F(1)}$. If two distinct exponents lie in one such class, odd-base lifting gives

\[
 v_2(Q^{h_1}-Q^{h_2})\le v_2(Q^2-1)-1+v_2(h_1-h_2).
\]

Thus $h$ lies in finitely many classes modulo $2^{t-O_{F,Q}(1)}$. For a fixed $F,Q,h$ the seed root is determined and can occur at most once, since it is simple. When $d\le m$, the number of selected roots per pattern is therefore $O(1+\eta(t)m)$, each with logarithmic transfer $O(\eta(t)a)$. A fixed pattern contributes only $O(1)$ logarithmic transfer from fixed factors per tree, also $o(a)$ in each of the regimes claimed here. The total is $O(a\eta(t)(1+\eta(t)m))$ including the growing factors. This proves the first two claims after adding the omitted $o(a)$ transfer. Direct transfer into $S$ contributes $O_S(\log(2+a))$ by odd-prime lifting.

For the third claim, take $q\mid Q$. Since $d\mid z-1$ and $z=F(Q^h)$, we have $v_q(d)\le v_q(F(0)-1)$ as soon as $h v_q(Q)>v_q(F(0)-1)$. Finitely many smaller $h$ give bounded roots and disappear for large $t$. Thus $d\le K_{F,Q}m_Q$. The preceding count now gives a total logarithmic transfer per pattern of order

\[
 \eta(t)2^t m_Q(1+\eta(t)m_Q),
\]

which is $o(a)$ if $m_Q=O(\sqrt m)$. Finally, when the only variable charge is at one site, setting $Y=0$ gives value $-1$ at that site. Every proper ancestor then has exactly one negative child and positive other children, so is negative as well. This gives $F(0)\le-1$ regardless of branching.

If the odd roots are all fixed integral powers $Q^{h_0}$, then the whole pattern disappears for bounded $m$. In fact the exponent classes above are $h\equiv h_0\pmod{2^{t-O(1)}}$, also for negative $h_0$ by applying the same valuation calculation to rational odd units. Each exact equality $h=h_0$ gives a bounded root, and all other positive choices have $h\gg 2^t$, contradicting $h=O(\eta(t)2^t)$. This applies to the branching star with charged leaves $2Q^h-1$, $2Q^{2h}-1$ and cost-one root. Its polynomial satisfies $F(Y)-1=4Y(Y-1)(2Y+1)$, with only the simple odd $2$-adic root $Y=1$.

## Growing low-cost charged trees

There is also a version without a fixed bound on the number of rows in any selected tree. Suppose each selected tree has exactly one nontrivial odd multiplier $LQ^h$ at one physical site, with $L>0$ odd and $Q>1$ odd drawn from fixed finite sets. Let $C$ denote the dyadic cost of that entire tree. Assume the total dyadic cost of all selected trees is $O(t)$ and $m$ remains bounded.

There is a function $H(t)\to\infty$, with $H(t)=o(t)$, such that macroscopic transfer is impossible if every selected tree has cost at most $H(t)$ or at least $\lambda t$ for a fixed $\lambda>0$. In particular all costs can be unbounded with a common growing ceiling $H(t)$. The conclusion also holds if the selected trees at costs strictly between $H(t)$ and $\lambda t$ carry $o(a)$ logarithmic transfer.

Indeed, composing the equations along the ancestry of a charge gives $z=AQ^h-B$ with $A,B$ positive integers. The reset to zero at the charge gives $B\ge1$. The ratio $B/A<1$ follows inductively along this ancestry: start with $B=1$ and $A$ equal to the selected site's dyadic multiplier times $L$ and the product of its children. Each higher row multiplies both $A$ and $B$ by an even coefficient and adds one to $B$, preserving $B<A$. Also $A\le L2^C$, by bounding each uncharged subtree root by the product of its dyadic multipliers. Thus $\log(2A+2B)=O(t)$ for all selected trees. The same moving gcd comparison now has moving linear polynomials of logarithmic coefficient height $o(2^t d)$, giving a uniform $\log_2z\le\eta(t)2^t d$ as before.

For $C\le H$ there are $O(2^{2H})$ possible pairs $(A,B)$, and $v_2(A)\le H$ because it equals the sum of the costs on the ancestry of the charged site including that site. Reduction of $AQ^h\equiv B+1\pmod{2^{t+1}}$ fixes $Q^h$ modulo $2^{t+1-v_2(A)}$ whenever this congruence has a solution. Odd-base lifting thus confines $h$ to one class modulo $2^{t-H-O(1)}$. Since $h=O(\eta(t)2^t)$ for bounded $m$, each of the $O(2^{2H})$ types has at most $O(1+\eta(t)2^H)$ eligible exponents. Total logarithmic transfer from the low-cost trees is therefore at most

\[
 O\left(2^{2H(t)}\eta(t)(1+\eta(t)2^{H(t)})a\right).
\]

Choose $H(t)$ slowly enough for this to be $o(a)$, for example the integer part of $\min(\sqrt t,\tfrac14\log_2(1/\eta(t)))$ for large $t$. There are only $O(1)$ trees of cost at least $\lambda t$ by their joint cost budget. Each contributes $o(a)$ by the uniform gcd estimate. This proves the claim without requiring short trees to be unary.

Whenever the whole binary forest has cost $O(t)$, the binary group identity gives $\log_2D>a-O(t)$. The new results therefore exclude growing $a$ if their charged-tree hypotheses hold in that regime. The restriction on intermediate costs, or the prescribed pattern hypotheses in the first result, remains necessary to the present argument.

## Exact local checks

The first check below is a branching local forest with one charged leaf returning $5^8$ and one pure Mersenne leaf. The root has exact phase $t=4$ and occurs exactly once in its binary seed. The other seed factors and the global residual rows are unassigned. The second check tests the exponent-class spacing for the affine pattern $F(Y)=24Y-7$ on the short branch with terminal $Y=11^h$ and pure child 3. It tests the residue calculation, irrespective of primality of that root.

```python
from math import isqrt, prod

def prime(n):
    return n == 2 or (n > 2 and n % 2 == 1 and
                      all(n % d for d in range(3, isqrt(n) + 1, 2)))

charged = 2**5 * 5**8 - 1
pure = 2**17 - 1
root = 2 * charged * pure - 1
order_factors = (2, 2, 2, 2, 2, 3, 3, 3, 17, 6607, 16883)
order = prod(order_factors)
a = order // 2
assert all(prime(p) for p in (charged, pure, root, *order_factors))
assert a & -a == 16
assert root == 2**6 * pure * 5**8 - (2*pure + 1)
assert pow(2, a, root) == root-1 and pow(2, a, root**2) != root**2-1
assert pow(2, order, root) == 1
assert all(pow(2, order // p, root) != 1 for p in set(order_factors))
assert all(pow(2, a, p) != p-1 for p in (charged, pure, 5))

for t in range(5, 13):
    # v2(24)=3 and v2(11^2-1)-1=2.
    modulus, spacing = 2**(t+1), 2**(t-4)
    survivors = [h for h in range(1, 4*spacing+1)
                 if (24*pow(11, h, modulus)-8) % modulus == 0]
    assert len(survivors) == 4
    assert all(v-u == spacing for u, v in zip(survivors, survivors[1:]))
```
