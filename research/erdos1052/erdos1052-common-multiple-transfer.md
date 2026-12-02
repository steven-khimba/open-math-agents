# A transfer lower bound from overlapping binary forests

Let $a_1,\ldots,a_m$ be positive binary exponents, all with the same dyadic part. If $c$ is an odd multiple of each $a_i$, then the binary seed $2^c+1$ is divisible by
\[
L=\operatorname{lcm}_i(2^{a_i}+1).
\]
For a set $V$ of odd primes, write $[x]_V$ for the part of $x$ supported on $V$. Suppose $V$ is finite and every $q\in V$ occurs in $L$ or divides $p+1$ for another $p\in V$. For example, take $V$ to be the union of the simple rows in several candidate binary forests at the $a_i$. The candidate forests may have different transfer magnitudes and different repeated supports. Define the integer
\[
K_V=\frac{[L]_V\prod_{p\in V}[p+1]_V}{\prod_{p\in V}p}.
\tag{1}
\]
If $n$ is unitary perfect with $v_2(n)=c$, its binary transfer on $V$ is at least $K_V$. The bound also holds when $V$ is assembled from a partial list of verified seed divisors and successor factors. One can use any positive known divisor of $L$ in (1), provided every prime in $V$ still has a source.

## The comparison identity

In the solution at $c$, let $A\subseteq V$ consist of the simple primes reached from the selected input $[L]_V$ through simple rows in $V$. Put $B=V\setminus A$. Use just the selected input copies and all copies supplied into $V$ by rows in $A$. Every simple hit has exactly one such copy, since a simple row has only one copy in its entire receiving column. Every simple hit belongs to $A$ by construction, and every prime in $A$ is hit. All other hits are repeated and are supplied from the binary origin or its simple descendants. The product of these selected repeated hits is therefore
\[
M_c=\frac{[L]_V\prod_{p\in A}[p+1]_V}{\prod_{p\in A}p},
\tag{2}
\]
a divisor of the part of the binary transfer supported on $V$. Dividing (2) by (1) gives the exact comparison
\[
\frac{M_c}{K_V}=\prod_{p\in B}\frac{p}{[p+1]_V}
 \;\ge\;\prod_{p\in B}\frac{2p}{p+1}\;\ge\;(3/2)^{|B|}.
\tag{3}
\]
The middle inequality uses that $p+1$ is even. This proves the claimed size bound, with an extra factor of at least $3/2$ if $K_V>1$: in that case $B$ cannot be empty, since otherwise all selected input and successor copies would be consumed by the simple rows, and (2) would be one.

Equation (1) counts surplus copies simultaneously. At each vertex $q$, its exponent in $K_V$ equals its number of receiving copies from the selected seed and the full list of rows, minus one. Equation (3) shows why a single conversion to a repeated prime cannot remove surplus deeper in the forest for free. Several forests can enter the same calculation with shared physical sources counted only once. The result also counts multiplicity within a single source, even when that source had a different role in a different candidate forest.

With a known upper bound $T$ for transfer supported on $V$, any row $p\in V$ with $K_V p/[p+1]_V>T$ is necessarily active and simple. More generally, the product of the factors $p/[p+1]_V$ over all omitted rows must be at most $T/K_V$. This is an additional size test when the selected surplus alone is below the available transfer.

## Comparison with the greatest-common-divisor cut

Take two forests at $a,b$ with the same odd transfer $D$, and use $V$ equal to the union of their simple primes. Put $g=\gcd(a,b)$. The simple seed primes common to both are exactly those retained by the [divisor cut at $g$](erdos1052-divisor-compression-rigidity.md). Those common seed roots and their descendants form whole trees in both forests. Removing these trees from the intersection leaves the shared forest beyond the common seed. Each root $q$ of this extra shared forest has different suppliers in the two original forests. Otherwise it would have a common parent, or be a common seed root. Hence each such $q$ divides $K_V$, and their product is a lower bound for $K_V$. Every prime in $V$ is outside the old support $\{p:p\mid D\}$, so all of this transfer at $c$ is on new receiving primes.

For fixed $D$ and bounded $g$, suppose the two forests agree on their simple prime sets through $Y$ and $2^a\ge Y$. The [intersection estimate](erdos1052-divisor-compression-rigidity.md#separation-between-arbitrary-forests) bounds the full common frontier product below by $\gg_D Y/\log(2Y)$. Removing the common-seed trees divides this frontier product by at most $2^g+1$. Thus a unitary perfect number at any common odd multiple must have transfer on new support at least $\gg_{D,g} Y/\log(2Y)$. This constrains the transfer of common multiples and leaves the individual exponents $a,b$ to be controlled.

The idea of comparing the structure that survives a divisor cut came from the [divisor-ordering paper for generalised ménage numbers](https://isitsolved.com/journal/319b4531735f). Its enumeration formula is specific to that problem. Equations (1)–(3) give the supply argument for binary forests directly.

## A conditional density bound for transfer on new high primes

Fix $D$, a power of two $k$, and a threshold $H$. Suppose there is a family at exponents $a_i=km_i$ with the same transfer $D$, where the $m_i>1$ are pairwise coprime odd integers, and $\sum_i1/m_i$ diverges. Then for each fixed $\ell\ge0$, the odd integers $M$ admitting a solution at exponent $kM$ with
\[
\sum_{p>H,\ p\nmid D} v_p(D_{kM})\le \ell
\]
have relative density zero among the odd integers. Here $D_{kM}$ denotes the binary transfer of that solution, with any support allowed. The cap concerns high primes outside the reference support, so valuations at the old receiving primes may grow freely.

Choose a large finite cutoff $Y$. Colour the family by its simple prime sets through $Y$, and restrict to one class with divergent reciprocal sum. Choose an exponent in that class with $2^{a_i}\ge Y$ as a reference. Since all pairwise greatest common divisors are $k$, the intersection estimate guarantees a shared frontier prime $q>H$ outside the common-seed trees for its pairing with every other member, once $Y$ is large enough that the lower bound exceeds the product of the primes at most $H$. The reference forest is finite, so the family can be further restricted to one such prime $q$ while retaining a divergent reciprocal sum.

The paths to $q$ from these seed roots start at pairwise distinct roots. When $M$ is divisible by $J$ of these indices, all $J$ original paths start in $2^{kM}+1$. At most one remains simple throughout, since a simple row has only one supplier. Each of the other paths has a first conversion from simple to repeated, at a prime $p\ge q$ with $p\nmid D$. These are distinct physical supply copies. If two coincided at the seed, their starting roots would coincide. If they coincided at a simple parent, its unique incoming path would again identify their roots. Thus the new high transfer has at least $J-1$ units.

For a finite selection of the pairwise coprime indices, the divisibility indicators $\mathbf{1}_{m_i\mid M}$ are independent in natural density among odd $M$ by the Chinese remainder theorem. Let $\mu=\sum_i1/m_i$ over that selection and $t=\ell+1$. The density allowed by the cap is at most the lower-tail probability of $J\le t$. Its mean is $\mu$ and variance at most $\mu$, so the density is at most $\mu/(\mu-t)^2$ for $\mu>t$. The finite selections allow $\mu$ arbitrarily large, proving the assertion. This conditional result permits the original indices themselves, each with a single selected divisor.

## Exact examples

At $a=5$ and $a=7$ with transfer support $\{3\}$, the simple forests are $(11)$ and $(43\to11)$. Each has total binary abundance $9/8$, including its seed factor. Taking $V=\{11,43\}$ gives $K_V=11$. From the exact local suppliers, any unitary perfect number at an odd multiple of $35$ must have transfer divisible by $43$ or $11^2$. If $43$ is repeated, its seed unit enters the transfer. If it is simple, the seed and $43$ together supply two units of $11$.

One can add $a=11$ with chosen support $\{3,19\}$ and $a=13$ with chosen support $\{3\}$. Their simple rows are $(683)$ and $(2731\to683\to19\to5)$. The combined $V$ gives $K_V=11\cdot683$. The exponent $a=9$ with $V$ enlarged to include $3$, using a separate forest at $a=5$ whose chosen support is $\{11\}$, tests a surplus containing several copies of a seed prime. These are local seed and successor configurations. The comparisons use no assumption that these exponents occur in full solutions.

The following standard-library replay verifies the seed and row factors and all repeated/simple assignments in these three projections. Assignments giving multiple copies of a selected simple prime are rejected. The algebraic proof covers arbitrary size.

```python
from fractions import Fraction
from math import lcm, prod


def part(value, primes):
    result = 1
    for prime in primes:
        while value % prime == 0:
            value //= prime
            result *= prime
    return result


def check(exponents, vertices, expected):
    inputs = part(lcm(*(2**a + 1 for a in exponents)), vertices)
    outputs = {p: part(p + 1, vertices) for p in vertices}
    base = Fraction(inputs * prod(outputs.values()), prod(vertices))
    assert base == expected
    valid = 0
    for mask in range(1 << len(vertices)):
        repeated = {p for i, p in enumerate(vertices) if mask >> i & 1}
        active = set()
        supplied = inputs
        for prime in sorted(vertices, reverse=True):
            if supplied % prime == 0 and prime not in repeated:
                if supplied % (prime * prime) == 0:
                    break
                active.add(prime)
                supplied *= outputs[prime]
        else:
            transfer = Fraction(supplied, prod(active))
            removed = set(vertices) - active
            assert transfer.denominator == 1
            assert transfer / base == prod(Fraction(p, outputs[p]) for p in removed)
            assert transfer >= base * Fraction(3, 2)**len(removed)
            valid += 1
    return valid


for a, rows in [(5, [11]), (7, [43, 11])]:
    assert Fraction(2**a + 1, 2**a) * prod(Fraction(p + 1, p) for p in rows) == Fraction(9, 8)

c = lcm(5, 7)
assert pow(2, c, 11) == 10 and pow(2, c, 43) == 42 and (43 + 1) % 11 == 0
assert 3 * 683 == 2**11 + 1 and 3 * 2731 == 2**13 + 1
assert 2731 + 1 == 4 * 683 and 683 + 1 == 4 * 3**2 * 19
assert 19 + 1 == 4 * 5 and 5 + 1 == 2 * 3

print(check([5, 7], [11, 43], 11))
print(check([5, 7, 11, 13], [5, 11, 19, 43, 683, 2731], 11 * 683))
print(check([5, 9], [3, 5, 11, 19], 3**4))
```

The associated [Lean file](erdos1052-common-multiple-transfer.lean) formalises the complete projection bound for `Erdos1052.IsUnitaryPerfect`, including reachability through simple successors, the selected transfer's divisibility into full binary transfer, and the factor $(3/2)^{|B|}$. The theorem `binaryTransfer_ge_commonMultiple` applies the bound to the least common multiple of a finite collection of seeds. The same file formalises exact cancellation in the full binary forest. It gives $2^a<2^C D\le2^{a+1}$ and $C+\operatorname{clog}_2D=a+1$, where $C$ is the total dyadic cost of the simple rows. The upper endpoint is strict when the odd part is nonsquarefree, and $D=1$ holds exactly when the odd part is squarefree. The proof uses the merged successor product identity and odd-row count from reduction R1. The odd-support identities in [R22.H1](https://github.com/lefttosolve2/open-math-agents/pull/181008) give related graph bookkeeping.

Factoring the successors in the five known examples gives $(a,C,D)=(1,2,1),(2,3,1),(1,0,3),(6,7,1),(18,12,125)$ in increasing order of the numbers. Direct multiplication checks both the cancellation identity and the ceiling-log identity in each case.
