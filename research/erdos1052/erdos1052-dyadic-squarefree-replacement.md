# Dyadic squarefree replacement for the residual odd block

The dyadic extension of Graham's theorem and the replacement criterion are due to @Baseball6438, [Left to Solve desk note #1005761](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1005759). The deterministic closure test and the denominator family $65M$ below are consequences. Write $A(n)=\sigma^*(n)/n$ for unitary abundance.

## Squarefree odd part at dyadic abundance

If $n$ has squarefree odd part and $A(n)$ is an integral power of two, then $n\in\{1,6,60,87360\}$.

To see this, write $n=2^a\prod_{p\in Q}p$ with distinct odd primes $Q$. An odd prime dividing any $p+1$ for $p\in Q$ must lie in $Q$ and can occur only once in the entire successor product, because $\sigma^*(n)$ is a power of two times $n$. Choose one odd child $q\mid p+1$ at every $p$ with an odd child. The selected edges $p\to q$ decrease and every vertex has indegree and outdegree at most one. They partition $Q$ into paths ending at distinct Mersenne primes $u$. Read one such path upwards from $u$. Each step is at least $p\ge2q-1$, so for $d=u-1$ its $i$th vertex is at least $1+2^id$. The product of its abundance factors is at most
\[
\prod_{i=0}^r\left(1+\frac{1}{1+2^id}\right)
=\frac{d+2}{d+2^{-r}}<\frac{u+1}{u-1}.
\]

The terminals $3,7$ contribute at most $2(4/3)$. All remaining possible Mersenne exponents are odd and at least five. Their path factors are $1+2/(2^h-2)$, with the sum of increments at most $(32/15)\sum_{h\ge5,\ h\ \mathrm{odd}}2^{-h}=4/45$. Bounding the product of those factors by the geometric series gives a factor at most $45/41$. The odd part hence contributes at most $120/41$. If $a=0$ or $a\ge2$, the whole abundance is at most $(5/4)(120/41)<4$. At $a=1$ it is below $8$, so the only larger dyadic possibility is $A(n)=4$. This would require $\sum_{p\in Q}v_2(p+1)=3$, leaving at most three odd primes. Their abundance together with the binary row is at most $(3/2)(4/3)(6/5)(8/7)=96/35<4$. Thus $A(n)$ is 1 or 2. Abundance 1 gives $n=1$, and the squarefree odd part case at abundance 2 is [Graham's Lean-checked theorem](https://lefttosolve.com/p/Erdos1052.erdos_1052.R1.H1).

## Replacement by any dyadically equivalent squarefree block

Suppose $N$ is unitary perfect with a repeated odd base, and $X$ is an odd unitary divisor containing all repeated odd prime-power components. If an odd squarefree $Y$ is coprime to $N/X$ and $A(Y)/A(X)=2^j$ for an integer $j$, the replacement $Y(N/X)$ has squarefree odd part and abundance $2^{j+1}$. Every unitary perfect number is even. This also follows directly for an odd candidate by comparing the binary valuations of $\prod_{p^e\parallel N}(p^e+1)=2N$, which would leave at most one prime-power component and abundance below 2. Thus $Y(N/X)>1$. The preceding theorem forces $j=0$ and $Y(N/X)\in\{6,60,87360\}$. The binary exponent is unchanged. The unrestricted replay of those fibres leaves only $N=90$ with nonsquarefree odd part. At $N=90$, $X=45$ and $Y=3$ give an example. [Baseball6438's exact low-fibre replay, desk note #999448](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=999447)

In the canonical choice of $X$, start with all repeated odd components and add every simple descendant supplied through odd factors of successors. The reduced abundance is $A(X)=2^c/D$, where $D$ is the binary transfer to the repeated components. Indeed every included simple prime has its supplier in $X$, so its valuation cancels. No excluded simple prime is supplied from $X$. All repeated bases occur in $X$, with its successor product supplying at most their actual valuations. The odd powers still unsupplied are exactly the binary transfer. Since $1<A(X)<2$, necessarily $D>1$.

There is at most one possible $Y$ for this canonical block. If $A(Y)/A(X)$ is dyadic, the odd valuations of $A(Y)$ are precisely those in $1/D$. As $Y$ is squarefree, its reduced denominator is squarefree, so $D$ must be squarefree. Each odd prime on a successor $p+1$ of a vertex $p\mid Y$ lies in $Y$ and has exactly one supply. A vertex divides $D$ exactly when it has no supplier. The primes of $Y$ must therefore be the full forest obtained by starting with the prime divisors of $D$ and recursively adjoining the odd prime factors of $p+1$ at every vertex $p$. Each branch decreases and every vertex traces back to some root. Conversely, if this recursion has no repeated supply and never supplies a seed root again, the resulting squarefree $Y$ has abundance $2^{c'}/D$. It suffices to check $\gcd(Y,N/X)=1$. No separate check that $A(Y)<2$ is needed.

This coprimality is automatic if every repeated base $p$ reached in the proposed squarefree forest with $p+1$ not a power of two has odd exponent $e_p$ in $N$. Starting from the roots, the next child then divides $p^{e_p}+1$ since $p+1$ divides it. The same divisibility holds for a simple parent, with $e_p=1$. A parent with dyadic successor has no odd children. By induction every new child belongs to $X$, either as a repeated base or by simple closure.

There is a complementary obstruction when the closure itself is collision-free. In a solution other than 90 it must meet the binary forest. The first prime $q$ outside $X$ on any such path is simple, since all repeated bases lie in $X$. Its parent $p$ is repeated with even exponent, since a simple or odd-exponent parent lying in $X$ would supply $q$ in the actual number and place it in $X$. Thus this obstruction gives a physical prime $q$ in the binary forest satisfying $q\mid p+1$ at an even-exponent repeated base $p$. It requires only the predicted squarefree closure and does not require that its abundance be below two.

## A required supply from an odd-exponent repeated base

Suppose $p^e$ is the sole repeated odd component, $e$ is odd, and $D=p$. Every descendant of the root $p$ in the prospective squarefree closure is smaller than $p$. Each odd child of $p$ divides $p^e+1$, and all lower vertices are simple in $N$. The actual simple columns have unique supply, so this forest is collision-free and lies in the support of $X$. Replacement forces $N=90$, which has repeated exponent two. Thus the stated odd-exponent case is empty.

More generally, suppose all repeated exponents are odd and $D$ contains exactly one copy of every repeated prime. In any solution other than 90, some repeated base $p$ must have a path to another repeated base $q$ starting with an odd factor of $p+1$ and continuing through zero or more simple successors. Otherwise, draw all the outgoing edges of each repeated root from its baseline $p+1$ and expand every simple descendant using its actual successor. No repeated root is supplied by hypothesis. All simple columns retain their actual unique supply, because the baseline divides the original successor at each repeated root. Thus the union is a collision-free forest with roots exactly the repeated bases and support in $X$. Replacement is then a contradiction. Any required repeated-to-repeated path here has $q<p$.

The old below-two criterion already implies the single-base conclusion after one additional estimate. For these forests,
\[
 \frac{A(Y)}{A(X)}
 \le \prod_{p\ \mathrm{repeated}}\frac{1+1/p}{1+1/p^{e_p}}.
\]
Only repeated-row replacements can increase abundance, since omitted simple-row factors can only decrease it. For at most four repeated bases this upper bound is at most $(4/3)(6/5)(8/7)(12/11)=768/385<2$. The ratio is dyadic and strictly above $1/2$, so it equals one. This also covers the second corollary at up to four repeated bases using the previous method. The new dyadic replacement theorem gives the second corollary with arbitrary numbers of repeated bases and without this cap.

## A family with a replacement abundance above two

Suppose $D=65M$ with $M$ a squarefree product of Mersenne primes at least $31$, allowing $M=1$. Assume the repeated bases 5 and 13 have odd exponents in $N$. The full squarefree closure is $Y=3\cdot5\cdot7\cdot13\cdot M$, with edges $5\to3$ and $13\to7$ and all Mersenne primes terminal. It stays in $X$ under the criterion above, even if a terminal is repeated. Its abundance is
\[
A(Y)=\frac{128}{65}\prod_{q\mid M}(1+1/q).
\]
Its reduced denominator is exactly $65M$. Therefore the replacement theorem excludes the whole family, since $N=90$ has binary transfer 3. At $M=31$, $A(Y)=4096/2015>2$. This example lies outside the [previous replacement condition requiring abundance below two](erdos1052-compressed-suppliers.md#replacing-groups-by-simple-mersenne-primes).

The obstruction for a squarefree Mersenne denominator was already available, including the conclusion $N=90$, and is also recorded in [Baseball6438's desk note #999413](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=999412). The new condition concerns every dyadically equivalent squarefree replacement, including larger abundance. Non-squarefree transfer, collisions in the recursive closure, and closure primes also in the binary forest can each prevent replacement. The criterion does not bound these cases or the binary exponent uniformly.

```sh
python3 - <<'PY'
from fractions import Fraction as F
from math import prod

assert F(5, 4) * F(120, 41) < 4
assert F(3, 2) * F(4, 3) * F(6, 5) * F(8, 7) == F(96, 35) < 4
assert F(10, 9) * F(6, 5) == F(4, 3)
assert prod(F(p+1, p) for p in (3, 5, 7, 11)) == F(768, 385) < 2
assert prod(F(p+1, p) for p in (3, 5, 7, 13, 31)) == F(4096, 2015) > 2
print('Dyadic caps and both replacement examples verified.')
PY
```
