# A uniform transfer bound through seven residual rows

If binary transfer is unbounded at residual width seven, the [two-anchor exclusion](erdos1052-width6-transfer-bound.md#extending-the-anchor-exclusion-past-two-fixed-rows) leaves a subsequence with a fixed closed downstream set of three rows and four growing rows. The fixed triple has exactly one repeated row, namely the row at the least repeated base.

For a fixed closed set $S$, define $D_S$ as the product of all odd input from outside $S$, with multiplicity. This includes supply from growing residual rows, so $D_S$ need not be the binary transfer. Since all odd successor output from $S$ stays within it, cancellation gives
$$
D_S A_S=2^{C_S},\qquad A_S=\prod_{x\in S}(1+1/x),
$$
where $C_S$ is the total dyadic cost. The fixed-set abundance lies in $(1,2)$. The limiting simple binary abundance after deletion of the growing-base supply paths is $W=2/A_S=D_S/2^{C_S-1}$. Each of its retained forests is strictly below $W$, because before deletion the binary row and the growing residual rows still contribute abundance factors greater than one. Its surviving odd output at a fixed base spends at most the corresponding valuation in $D_S$.

## Three repeated rows

If the fixed triple consists of three repeated rows, the [three-repeated-row graph calculation](erdos1052-k3-all-repeated-exclusion.md) applies to their closed equations through the last step that uses the binary forest. The underlying supply graph rules out two or three high rows, and its one-high case forces $D_S=15$, using only the column capacities and $1<A_S<2$. The prior [transfer-15 replay](erdos1052-transfer15-exclusion.md) rules out any forest with this budget and no simple 3 or 5 in $[15/8-1/100,15/8)$. That interval exclusion does not use a binary seed equation.

If no fixed row is high, then $C_S=3$, so $D_S=5$ or 7. Transfer 5 would require $A_S=8/5$, larger than $(1+1/9)(1+1/25)(1+1/49)$. Thus $D_S=7$. The fixed triple must include the base 3, because otherwise its abundance is at most $(1+1/25)(1+1/49)(1+1/121)<8/7$. The retained forest has at most one copy of 7 as odd output and omits the fixed repeated bases 3 and 7. Its limit is $7/4$ from below. The [uncapped search](erdos1052-semiprime-three-intervals.py) with simple 3 omitted excludes $[7/4-2^{-30},7/4)$ in two states with greatest row horizon 27. In particular this rules out the three-repeated fixed triple independently of the possible growing supply graph.

For the last test, run from the research directory:

~~~python
from fractions import Fraction
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
gap = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
target = Fraction(7, 4)
assert gap(
    target - Fraction(1, 2**30), target,
    pure['next_vertices'], pure['could_be_prime'], base=7, budget=1, omit_three=True,
) == (2, 27)
~~~

## Two repeated rows and a low simple row

Write $p^e,r^f$ for the repeated rows and $q$ for the simple row. The simple row belongs to the downstream closure of the least repeated base, so its unique supplier is one of the repeated rows. Relabel so that $p^e$ supplies $q$. If $q$ has dyadic cost one, the [two-repeated-row calculation](erdos1052-k3-two-repeated-exclusion.md) applies from its equations (1) and (2) with $D_S$ in place of its binary transfer. Those equations follow from closed supply, capacity and the simple cost alone.

In the mutual-supply case reciprocity gives cost one at both repeated rows. In the non-mutual case the calculation first makes $e$ even and the cost at $p^e$ one. When $p\ne3$, its three deficit cases leave only $p^e=25$ and $r^f=49$, again with both costs one. When $p=3$, the odd-$f$ branch is impossible and both costs are one. Thus in every surviving case $C_S=3$, and $D_S=5$ or 7. The smallest possible row values are bounded below by the ordered list $5,9,13$, since all must be distinct odd prime powers congruent to one modulo four. Their abundance product is less than $8/5$, so $D_S=7$.

Write the fixed row values in increasing order as $x<y<z$, and write $A(t)=1+1/t$. When $A(x)A(y)A(z)=8/7$, the inequalities $A(x)<8/7\le A(x)^3$ give $x\in\{9,13,17\}$, using the cost-one congruence and the prime-power restriction. For each such $x$, take $y\equiv1\pmod4$ with $y>x$ and $A(y)^2\ge(8/7)/A(x)$, and solve $A(z)=(8/7)/(A(x)A(y))$. The integer pairs with $z>y$ and $z\equiv1\pmod4$ are

| $x$ | $(y,z)$ |
| ---: | --- |
| 9 | $(37,665),(41,245),(45,161),(49,125),(53,105),(65,77)$ |
| 13 | $(17,441),(21,77),(25,49)$ |
| 17 | $(21,33)$ |

The only triple of prime powers with exactly two repeated rows is $(13,25,49)$. The retained forest has a single allowed copy of 7 and omits the fixed bases $5,7,13$. The simple row 13 is already supplied by 25. The gap below $7/4$ with these omissions has 20 states and greatest horizon 159. It follows by replacing the generator and primality filter in the preceding replay with the following filters and allowing simple 3.

~~~python
omitted = {5, 7, 13}

def next_vertices(roots, cutoff, horizon):
    for prime, children in pure['next_vertices'](roots, cutoff, horizon):
        if prime not in omitted:
            yield prime, children

def could_be_prime(prime):
    return prime not in omitted and pure['could_be_prime'](prime)

assert gap(
    target - Fraction(1, 2**30), target,
    next_vertices, could_be_prime, base=7, budget=1,
) == (20, 159)
~~~

## Two repeated rows and a high simple row

If $q$ has dyadic cost at least two, its repeated supplier has odd exponent. The following three cases exhaust the closed local equations.

- If $q\mid p+1$, the [nonprimitive calculation](erdos1052-k3-nonprimitive.md#terminal-closure) forces the other row to be simple and terminal. Its proof up to terminal closure uses only the local equations and incoming capacities.
- If $q\nmid p+1$ and $v_2(p+1)\ge2$, the [higher-cost primitive calculation](erdos1052-k3-higher-cost-primitive.md) likewise forces a simple third row unless $p$ is Mersenne. When $p$ is Mersenne, a third-base factor in the alternating quotient $(p^e+1)/(p+1)$ forces a simple third row by the [Mersenne-supplier calculation](erdos1052-k3-mersenne-supplier.md). If the quotient is the prime $q$, the [repeated-third-row exclusion](erdos1052-repeated-mersenne-exclusion.md) contradicts the local return equation. Its two-adic logarithm bound uses no assumption on the binary forest.
- If $q\nmid p+1$ and $v_2(p+1)=1$, the [cost-one primitive calculation](erdos1052-k3-cost-one-primitive.md) gives the unique local ledger $(p^e,q,r^f)=(125,7,9)$. The deficit product is $D_S=25$ and the costs sum to 5. The retained forest therefore has abundance tending to $25/16$ from below, may supply only powers of 5 with total exponent at most two, and omits the fixed repeated base 3. The [uncapped no-three gap](erdos1052-transfer-25-no-three-gap.md) excludes every such forest in $[151/100,2)$, even with no bound on its output exponent at 5. This rules out the final ledger.

## The one repeated row has odd exponent and Mersenne base

Write $p^e$ for the only fixed repeated row. Since the fixed triple is its downstream closure, the two fixed simple rows form either a fork directly below $p^e$ or a chain starting there.

In a chain with $e$ even, the [local even-chain calculation](erdos1052-k3-sole-repeated-exclusion.md#chain), through the Ramanujan–Nagell step, leaves the four ledgers below. That calculation uses $p^e+1=2w$ for the first simple child $w$, $w+1=2p^u q$ for the second child $q$, and the capacities within the triple. Its local classification at $p=3$ gives $e=4$. For $p\ne3$, the Ramanujan–Nagell equation for a square of the form $p^e$ leaves $p\in\{5,11,181\}$ and $e=2$. The final binary restrictions in the earlier proof are not needed here.

| Fixed triple | $D_S$ | Interval exclusion for the retained forest |
| --- | ---: | --- |
| $(81,41,7)$ | 27 | The [gap at $27/16$](erdos1052-width6-transfer-bound.md#two-exact-gap-searches) omits 3 and 7 and allows three copies of 3. |
| $(25,13,7)$ | 25 | The [chain gap](erdos1052-k3-sole-repeated-exclusion.md#exact-checks-of-the-remaining-transfers) omits 5, 13 and 7. |
| $(121,61,31)$ | 121 | The [chain gap](erdos1052-k3-sole-repeated-exclusion.md#exact-checks-of-the-remaining-transfers) omits 11, 61 and 31. |
| $(32761,16381,8191)$ | 32761 | The replay below omits 181, 16381 and 8191 and allows two copies of 181. |

For the last entry, the same [uncapped chain verifier](erdos1052-k3-simple-supplier-gap.py) excludes $[32761/16384-2^{-40},32761/16384)$, visiting 2,883 states with greatest row horizon $2^{44}-2$ and at most eight visible roots. Run from the research directory.

~~~python
from runpy import run_path

verify = run_path('erdos1052-k3-simple-supplier-gap.py')['verify']
assert verify(32761, 181, (8191, 16381), 2**40, 100000) == (
    2883, 2**44 - 2, 8,
)
~~~

In an odd-exponent chain the first simple child is the only odd factor of $p^e+1$, with exponent one. The odd quotient $(p^e+1)/(p+1)>1$ then forces $p+1$ to be a power of two, so $p$ is Mersenne.

In a fork, neither simple child can return a factor $p$. If both return, reciprocity forces cost one at $p^e$, and both children are $-1\pmod p$, contradicting $p^e+1=2wq$ modulo $p$. If exactly one child returns and $e$ is even, both children are $1\pmod4$, and the child with no return would have successor 2. If exactly one child returns and $e$ is odd, reciprocity forces $v_2(p+1)=1$. The returning child is at least $2p-1>p+1$, since $p\equiv1\pmod4$. The other child must then be the odd part of $p+1$, as its valuation in $p^e+1$ is one. The returning child equals $(p^e+1)/(p+1)\equiv1\pmod p$, again impossible.

Without returns, both children are terminal Mersenne primes. Their residues modulo four force $e$ odd. If $p+1$ has an odd factor, exactly one child divides it, since the nontrivial odd quotient $(p^e+1)/(p+1)$ needs another factor. Therefore

$$ p+1=2^d r,\qquad r=2^z-1,\qquad
\frac{p^e+1}{p+1}=q=2^c-1. $$

If $d=1$, the quotient is $1\pmod4$, whereas $q\equiv3\pmod4$. If $d=2$, then $p=4r-1$ is composite when $r>3$, and the case $r=3$ and $p=11$ is ruled out by the [local prime-quotient calculation](erdos1052-k3-higher-cost-primitive.md#the-only-surviving-shape-has-two-terminal-simple-rows). For $d\ge3$, $q>p$ gives $c>d$ and the alternating quotient modulo $2^d$ gives $e\equiv-1\pmod{2^d}$. The [local terminal-family sieve](erdos1052-terminal-mersenne-sieve.md) gives $d\ge33$ and $z\ge127$, so $p>2^{159}$. This contradicts the [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) of $10^{13}$ for width seven once the binary exponent is at least 14. Consequently the fork also requires a Mersenne base.

The fixed triple must therefore consist of an odd power $p^e$ of a Mersenne prime and two simple rows. They are either its two direct children or a two-edge chain. The [local fork argument](erdos1052-width7-mersenne-fork.md) excludes the first shape. The [Mersenne chain argument](erdos1052-width7-mersenne-chain.md) excludes the second, using the least-base bound $p\le10^{13}$ and the limiting forest gap for $p=3$.

This eliminates the fixed triple required by an unbounded-transfer family at width seven. Together with the [width-six result](erdos1052-width6-transfer-bound.md), binary transfer is uniformly bounded through seven residual rows. The fixed-triple arguments only use bounded width for the exponent estimates needed to delete the moving supply paths and for the bound $p\le10^{13}$. That same least-base bound holds at width eight. Therefore a width-eight unbounded-transfer sequence must have exactly four fixed and four growing rows on a subsequence. The uniform binary exponent and Lean formalisation remain open.

A further width-eight restriction follows if the fixed set has just one repeated base. Its closure must use all four fixed rows. Otherwise it is a closed pair or triple already excluded here or in the width-six proof. All simple rows in that closure are fully supplied inside it. As in the [two-anchor absorption argument](erdos1052-width6-transfer-bound.md#extending-the-anchor-exclusion-past-two-fixed-rows), the extra fixed simple rows can be included in the retained forest. They have no growing children. They cannot supply a simple row in the closed core or in the binary forest because those rows already have their unique suppliers there. Their charges consume part of the same fixed input budget and their abundance factors cancel out of the limit. The earlier gap exclusions therefore still apply.
