# Smooth seed mass and dyadic cost below a size cutoff

Let $n$ be unitary perfect, $a=v_2(n)$, and $D$ the [total transfer from the binary group to repeated odd bases](erdos1052-fixed-transfer-dichotomy.md#uniform-terminal-path-tail). Direct repeated factors of $2^a+1$ and repeated factors of the successors of all simple binary rows spend this same product $D$. Write $M(B)$ for the number of Mersenne primes at most $B$, and $N_{\le B}$ for the full part of an integer $N$ supported on primes at most $B$. Fix $B\ge3$ and put $L=\log_2 B$.

## Smooth part of the seed

For arbitrary numbers of simple and repeated rows,
$$
 (2^a+1)_{\le B}\le
 B^{M(B)+\Omega(D_{\le (B+1)/2})}
 \frac{D_{\le B}}{D_{\le (B+1)/2}}
 \le B^{M(B)+\Omega(D_{\le B})}.
 \tag{1}
$$

Every simple prime dividing the seed is the root of a simple tree. The roots have disjoint trees, since each simple prime has exactly one supplier. Simple child values decrease strictly. To each seed root at most $B$, assign one terminal in its tree, also at most $B$. An uncharged terminal $t$ has $t+1$ a power of two, so at most $M(B)$ roots can receive such an assignment. A charged terminal spends at least one unit of the valuation of an odd prime $q$ dividing $t+1$, with $q\le(B+1)/2$. Assign one such valuation unit to that root. The units assigned at different terminals are distinct in the supply ledger.

Repeated seed factors contribute their actual valuations to the smooth part. They consume separate units from $D$. For $q\le(B+1)/2$ a direct unit contributes $q\le B$ and a terminal unit pays for a simple root at most $B$. For $(B+1)/2<q\le B$, only direct units enter this accounting. Multiplying gives (1).

## Dyadic cost in the full simple forest below the same cutoff

Let $C_B$ be the sum of $v_2(p+1)$ over **all** simple binary rows with $p\le B$, and let $D_B$ be their repeated output. Then
$$
 C_B < 1+M(B)L+
        \sum_{q\le (B+1)/2} v_q(D)\log_2(B/q).
 \tag{2}
$$

The selected rows contain every simple child of each of their members. They form a forest with roots of product $Q$; these include roots whose actual supplier lies above $B$. Cancellation gives $A_B=2^{C_B}D_B/Q$, where $A_B=\prod_{p\text{ selected}}(1+1/p)<2$. Its distinct roots can again be assigned distinct terminals. Hence $Q\le B^{M(B)+\Omega(D_B)}$. Every prime factor of $D_B$ is at most $(B+1)/2$, and $D_B\mid D$. Taking logarithms proves (2). In particular $C_B=O_D(L^2/\log L)$ at bounded transfer. For variable transfer the estimate discounts each charged valuation by the logarithm of its receiving base.

## Consequence for growing binary exponents

Every Mersenne prime $2^b-1$ has prime exponent $b$, so $M(B)\le\pi(\lfloor\log_2(B+1)\rfloor)$. The elementary estimate $\pi(u)=O(u/\log u)$ follows by bounding the product of primes between $k$ and $2k$ by $\binom{2k}{k}\le4^k$ and summing dyadic intervals.

In particular, at bounded $D$, if $a\to\infty$ and $L=o(\sqrt{a\log a})$ grows, (1) gives $\log_2((2^a+1)_{\le2^L})=o(a)$. Equation (2) also gives $C_{2^L}=o(a)$. For $D>1$ the binary simple forest has total dyadic cost $a-\lfloor\log_2 D\rfloor$. For $D=1$ the binary group has dyadic abundance strictly above one and at most two, hence abundance two, and the simple rows carry $a+1$ cost. In either case the rows above $2^L$ carry $a-o(a)$ cost. For the smooth seed bound alone, the same $o(a)$ conclusion holds for variable $D$ whenever $L\Omega(D_{\le 2^L})=o(a)$. Taking $L=c\sqrt{a\log a}$ with a sufficiently small absolute $c>0$ shows that at bounded transfer the seed must have a simple prime factor above $2^L$ for all sufficiently large $a$. The argument imposes no upper bound on that factor.

As an arithmetic check, in Wall's unitary perfect number the binary row has exponent 18 and $2^{18}+1=5\cdot13\cdot37\cdot109$. The simple binary roots are $13,37,109$, and the total transfer is $5^3$. At $B=37$, the cut contains $3,7,11,13,19,37$. Its component roots are $11,13,37$, since the actual parent of 11 is 109. The cut has $C_B=11$, $D_B=5$, $Q=5291$ and abundance $10240/5291$. This illustrates why cut roots may include a non-seed prime.

## Exact cutoff experiment

At $B=2^{1024}$, there are at most 14 eligible Mersenne terminals. At $B=2^{2978}$ there are at most 17. The short Python replay below sieves the possible exponents by trial division and Fermat's necessary congruence. Surviving exponents are counted as possible primes, so the upper bounds do not depend on primality claims for the survivors.

```python
from math import isqrt

survivors = []
for b in range(2, 2979):
    if any(b % d == 0 for d in range(2, isqrt(b) + 1)):
        continue
    candidate = 2**b - 1
    if candidate <= 7 or all(pow(w, candidate - 1, candidate) == 1 for w in (3, 5, 7)):
        survivors.append(b)
assert survivors == [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127,
                     521, 607, 1279, 2203, 2281]
assert sum(b <= 1024 for b in survivors) == 14
```

For example, if $a\ge65536$ and $\Omega(D)\le5$, the part of $2^a+1$ above $2^{1024}$ exceeds $2^{46080}$, because $(14+5)1024=19456$. The seed also has a prime factor exceeding $2^{2978}$, since $(17+5)2978=65516<65536$. If $D\le2^{2978}$ this last factor must be a simple binary root. These tests are necessary conditions. Even one sufficiently large simple seed root can pass both.
