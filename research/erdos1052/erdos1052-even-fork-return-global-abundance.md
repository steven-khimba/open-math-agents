# The full binary abundance of a growing returning fork

Consider the [growing even fork with one return](erdos1052-even-fork-return-height.md), with sole growing repeated base $p$, exponent $e=2^a\to\infty$, and fixed other repeated prime powers. Put $K=GHJ$ for the odd exterior product in its abundance, $v$ for the return, and $E=e-v$ for the supply received at $p$ from outside the fork. Then the following fixed-transfer cases are excluded in every binary phase, without a bound on the number, width or depth of the binary trees.

- When $K=1$, the fixed binary transfer $M$ cannot be $1,9,15,169$ or any odd prime below 500.
- For every odd $3\le K\le63$, the fixed transfer cannot be $1,3,7,11,13$. The replay below also excludes specified pairs with $M=5,9,169$.
- For arbitrary fixed $K$ and $M$, let $T$ be the dyadic mantissa of $KM$ when $KM>1$, and put $T=2$ when $KM=1$. The fork is excluded whenever

  $$T\left(1-\sum_{q\mid M}\frac{\nu_q(M)}q\right)>2-\frac1{20\,000\,000\,000},\tag{1}$$

  where the sum ranges over prime divisors. For each fixed $K$ and integer $j\ge1$, this excludes $M=q^j$ for infinitely many fixed primes $q$.

## The abundance limit

The fixed repeated origins and their simple descendants are bounded. Any further simple descendants of the fork are reached through the fixed prime factors of $K$ and are bounded as well. Hence the outside contribution $p^E$ comes entirely from the binary origin and its simple descendants, including direct seed factors. The full binary transfer is $Mp^E$, where $M$ is bounded by the fixed receiving powers. Pass to a subsequence on which $M$ is fixed. With $\alpha=\nu_2(n)$ and $C_{\mathrm{bin}}$ the simple binary dyadic cost, [cancelling the simple rows](erdos1052-compressed-suppliers.md#valuation-transfer-after-collapsing-the-simple-prime-forest) gives their abundance $A$ exactly as

$$ A=\frac{2^{C_{\mathrm{bin}}-\alpha}\,Mp^E}{1+2^{-\alpha}}.$$

The fork's logarithmic abundance is $\delta=C+\log_2K-E\log_2p>0$, with $C$ integral and $\delta\to0$. Also $2^\alpha+1\ge p$: a direct seed factor satisfies this, and a simple seed root over an indirect supplier exceeds $p$. As $p\to\infty$ the positive number $\delta+\log_2(1+2^{-\alpha})$ tends to zero. Consequently, since $1\le A<2$, for all sufficiently large members the unique power of two in the following identity yields

$$ A=T\,\frac{2^{-\delta}}{1+2^{-\alpha}}<T,\qquad A\longrightarrow T.$$

The convention $T=2$ at $KM=1$ comes from the positive error in the denominator. This argument uses the entire binary forest, whose seed correction always has the same sign.

## Removing suppliers

Delete each binary simple supplier of $p$ and each of its simple ancestors. A row directly supplying a prime $r$ is at least $2r-1$. Its chain contributes at most $1/r$ in relative inverse-abundance deficit, by the [telescoping ancestry bound](erdos1052-uncapped-243-gap.md#search-coverage). Relative deficits add as upper bounds for products, and overlapping chains may be counted twice. Direct seed copies need no deletion. Thus the retained abundance $A^*$ satisfies

$$ A\left(1-\frac Ep\right)\le A^*\le A<T.$$

The deleted set contains all ancestors of each deleted vertex, so the remaining forest is closed under simple children. Its fixed repeated output divides $M$. The forest omits all primes dividing $M$, which are repeated. It also omits all primes dividing $K$: a simple one already has a unique supplier in the fork, and a repeated one is absent from every simple forest. The bound $e=O(\log p\,(\log\log p)^2)$ makes $E/p=o(1)$, so $A^*\to T$ strictly from below. Any interval immediately below $T$ excluding these relaxed, seed-free forests therefore rules out the family.

For $K=1$, the [pure forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) handles $M=1$, the [one-copy verifier](erdos1052-semiprime-three-intervals.py) handles primes below 500 with the replay below, the [two-copy replay](erdos1052-even-fork-return-mixed-supply.md) handles 9 and 169, and the [seed-free transfer-15 gap](erdos1052-transfer15-exclusion.md) handles 15.

To obtain (1), also delete all binary simple suppliers of the fixed primes in $M$ and their simple ancestors. By the same chain estimate, the remaining pure forest has abundance at least

$$ A\left(1-\frac Ep-\sum_{q\mid M}\frac{\nu_q(M)}q\right).$$

It lies below 2. Condition (1) puts it in the pure forest gap for all sufficiently large members. For example $K=5$ and $M=3518437208843$ satisfy (1). For infinitude, write $L=2-1/(20\,000\,000\,000)$ and fix $L<T_0<2$. For any fixed $K,j$, the prime number theorem puts a prime $q$ in

$$\left((T_0\,2^h/K)^{1/j},\ (2^{h+1}/K)^{1/j}\right)$$

for all sufficiently large integers $h$, because the ratio of the endpoints is fixed and strictly greater than 1. This gives $T>T_0$ and $j/q\to0$, establishing (1) for infinitely many choices of $q$. Each choice is a fixed transfer class.

## Exact replay for the additional finite classes

Run from this directory. The one-receiving-base verifier allows any transfer up to the stated copy budget, filters out the additional forbidden primes dividing $K$, and imposes no binary seed equation. Its interval is half-open so the certificate needs only the left side of the target. For $M=1$ the repeated budget is zero.

```sh
python3 - <<'PY'
from fractions import Fraction
from math import gcd, isqrt
from runpy import run_path

helpers = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
all_odd = tuple(range(3, 64, 2))
small_primes = tuple(q for q in range(3, 500, 2)
                     if all(q % d for d in range(2, isqrt(q) + 1)))
assert len(small_primes) == 94
cases = (
    (1, 0, all_odd),
    (3, 1, all_odd),
    (5, 1, (3, 5, 7, 9, 13, 15, 17, 19, 21, 27, 29, 31, 33, 35, 37, 39,
            45, 49, 51, 53, 55, 57, 59, 61, 63)),
    (7, 1, all_odd),
    (3, 2, (5, 7, 13, 15, 21, 25, 27, 29, 31, 33, 35, 39, 45, 49, 51, 53,
            55, 57, 59, 61, 63)),
    (11, 1, all_odd),
    (13, 1, all_odd),
    (13, 2, (3, 7, 9, 11, 13, 15, 19, 21, 25, 27, 29, 31, 33, 35, 37,
             39, 43, 45, 49, 51, 53, 55, 57, 59, 61, 63)),
) + tuple((q, 1, (1,)) for q in small_primes)
radius = Fraction(1, 1 << 80)
total = 0
for base, budget, exterior_values in cases:
    transfer = base**budget
    for exterior in exterior_values:
        value = exterior * transfer
        target = Fraction(value, 1 << (value.bit_length() - 1))

        def pure_vertices(roots, cutoff, horizon):
            for prime, children in helpers['next_vertices'](roots, cutoff, horizon):
                if gcd(exterior, prime) == 1:
                    yield prime, children

        def could_be_prime(candidate):
            return gcd(exterior, candidate) == 1 and helpers['could_be_prime'](candidate)

        verify(target - radius, target, pure_vertices, could_be_prime,
               base=base, budget=budget, omit_three=exterior % 3 == 0)
        total += 1
assert total == 321

prime = 3518437208843
assert all(prime % d for d in range(2, isqrt(prime) + 1))
target = Fraction(5 * prime, 1 << 43)
assert 1 < target < 2
assert target * (1 - Fraction(1, prime)) > 2 - Fraction(1, 20_000_000_000)
print(f'Verified {total} fixed-transfer pairs and the large-prime example.')
PY
```
