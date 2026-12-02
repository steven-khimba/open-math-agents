# Seed-path exclusions for odd exponents at powers of five

Let $a=v_2(n)$ be odd for a unitary perfect number, and let $D$ denote its binary transfer to repeated odd bases. If $D=5^u$ for any $u\ge1$, none of the 1,182 prime indices generated below can divide $a$. Of these, 1,174 are at least 199 and extend the [previous screen for every prime index below 199](erdos1052-low-three-five-binary-phases.md#odd-exponents-at-powers-of-five). This applies to every odd $a$, including composite exponents, with arbitrary repeated components outside the binary forest. It imposes no width, depth or mantissa restriction.

The earlier screen first forces every prime divisor of $a$ to be $1\bmod6$. The present replay searches backwards from 3 for witnesses at those indices, using only small prime factorizations. It finds 268 indices with a witness seed prime at most 350,000 and 1,182 with a witness seed prime at most 2,000,000. The largest certified index is 332,947. Examples beyond the previous screen are

| Prime divisor $\ell$ of $a$ | Seed prime and path to 3 |
| ---: | --- |
| 211 | $4643\to3$ |
| 241 | $2411\to3$ |
| 271 | $1627\to11\to3$ |
| 283 | $1699\to17\to3$ |
| 337 | $21569\to3$ |
| 367 | $2203\to29\to3$ |
| 373 | $60427\to15107\to3$ |
| 332947 | $1997683\to41\to3$ |

## The collision forces transfer outside five

For a certified index $\ell$, the witness is a path of odd primes $p_0,\ldots,p_s=3$, omitting 5, with $p_{j+1}\mid p_j+1$ and $\operatorname{ord}_{p_0}(2)=2\ell$. If $\ell\mid a$ with $a$ odd, $p_0\mid 2^a+1$. If all the vertices on this path are simple, the seed supplies $p_0$ and each vertex supplies the next, so 3 receives one copy from its parent as well as a copy directly from the seed. This violates its simple capacity. Otherwise the first repeated vertex on the path is supplied by the binary row or an earlier simple binary row. It therefore consumes a unit of transfer at a prime outside 5. This proves the exclusion for transfer $5^u$ even if the number has other repeated odd components.

There is a pointwise version for variable transfer. Let $J$ count the certified indices dividing a given odd $a$. If $3\nmid D$, all $J$ paths must first meet a repeated vertex before reaching 3. If $3\mid D$, they may first meet one at 3 and the seed also sends at least one separate unit directly to 3. The first repeated vertices of the $J$ paths consume distinct valuation units. Their seed roots are distinct by their different orders. If two paths charged the same repeated prime from the same simple parent, the parent would have two paths of simple ancestors from distinct binary seed roots, contrary to uniqueness. Charging it from the binary seed on both paths would make their seed roots the same. Hence the part of $D$ away from 5 has at least $J$ valuation units, or at least $J+1$ if $3\mid D$. When $3\nmid D$, the same argument gives the lower bound $\prod b_\ell$ on the part away from 5, where $b_\ell$ is the last prime before 3 on the selected path for each certified divisor $\ell$ of $a$. Each first repeated vertex on a path is at least $b_\ell$.

By the Chinese remainder theorem, avoiding the 1,174 additional prime divisors has relative density $\prod_{\ell}(1-1/\ell)=0.888221\ldots$ among odd integers. This finite density factor also applies after conditioning on any other finite set of forbidden prime divisors disjoint from these 1,174. It does not measure a density ratio within the full infinite restriction to primes $1\bmod6$.

## Exact replay

The standard-library replay verifies every path by independent trial division and modular exponentiation after generating candidates by a smallest-prime-factor sieve. It prints the counts and the additional finite sieve factor. Set `show_paths = True` to print all the certificates.

```sh
python3 - <<'PY'
from fractions import Fraction
from math import isqrt, prod

limit = 2_000_000
show_paths = False
smallest_factor = list(range(limit + 2))
for prime in range(2, isqrt(limit + 1) + 1):
    if smallest_factor[prime] == prime:
        for multiple in range(prime * prime, limit + 2, prime):
            if smallest_factor[multiple] == multiple:
                smallest_factor[multiple] = prime

def distinct_factors(value):
    while value > 1:
        factor = smallest_factor[value]
        yield factor
        while value % factor == 0:
            value //= factor

def order_of_two(prime):
    order = prime - 1
    for factor in distinct_factors(order):
        while order % factor == 0 and pow(2, order // factor, prime) == 1:
            order //= factor
    return order

def prime_by_trial_division(value):
    return value > 1 and all(value % d for d in range(2, isqrt(value) + 1))

paths = {3: (3,)}
witnesses = {}
for prime in range(7, limit + 1, 2):
    if smallest_factor[prime] != prime:
        continue
    child = next((q for q in distinct_factors(prime + 1) if q in paths), None)
    if child is None:
        continue
    paths[prime] = (prime, *paths[child])
    order = order_of_two(prime)
    index = order // 2
    if order % 4 == 2 and index > 1 and index % 6 == 1:
        if smallest_factor[index] == index:
            witnesses.setdefault(index, paths[prime])

for index, path in witnesses.items():
    root = path[0]
    assert prime_by_trial_division(index) and index % 6 == 1
    assert all(map(prime_by_trial_division, path))
    assert path[-1] == 3 and 5 not in path
    assert all(parent > child and (parent + 1) % child == 0
               for parent, child in zip(path, path[1:]))
    assert pow(2, index, root) == root - 1 and 2 != root - 1

additional = {index for index in witnesses if index >= 199}
assert sum(path[0] <= 350_000 for path in witnesses.values()) == 268
assert len(witnesses) == 1_182 and len(additional) == 1_174
assert max(witnesses) == 332_947 and witnesses[332_947] == (1_997_683, 41, 3)
assert witnesses[211] == (4643, 3) and witnesses[373] == (60427, 15107, 3)
density = prod(Fraction(index - 1, index) for index in additional)
assert Fraction(888221, 10**6) < density < Fraction(888222, 10**6)
print(f'{len(witnesses)} indices, {len(additional)} at least 199, '
      f'additional sieve factor {float(density):.9f}')
if show_paths:
    for index, path in sorted(witnesses.items()):
        print(index, *path)
PY
```
