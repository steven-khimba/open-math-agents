# The odd binary index for the sole repeated component $3^{11}$

Let $n$ be unitary perfect with $3^{11}$ as its sole repeated odd component. Write $a=v_2(n)=km$, where $k$ is a power of two and $m$ is odd.

- If $k=8$, then $m$ is prime. The existing seed exclusions give $m\ge241$.
- If $k\ge64$, then $m=1$ or $m$ is prime. In the prime case the initial layer and the prime-index layer each send four copies of $3$ to $3^{11}$. One contains simple $5$ and the other contains simple $11$.

These are restrictions on exact solutions. [Hargrave, version 6](https://doi.org/10.5281/zenodo.24734755) leaves $3^{11}$ open.

## The core and the layer identity

Factoring $3^{11}+1=4\cdot67\cdot661$ forces the two simple paths $67\to17$ and $661\to331\to83\to7$, where an arrow denotes a simple child. Their successors send three copies of $3$ back to $3^{11}$. The repeated row and these six simple rows have total dyadic cost 13 and combined abundance $2^{13}/3^8$. The binary forest has eight copies of $3$ to spend and omits every prime in

$$
E=\{3,7,17,67,83,331,661\}.
$$

In particular its abundance is strictly below $W=3^8/2^{12}$. To see the layer identities, put $X=2^k$ and write

$$
F_d=\Phi_{2d}(X)=\prod_{c\mid d}(X^c+1)^{\mu(d/c)},\qquad
2^a+1=\prod_{d\mid m}F_d.
$$

For the phases considered here $a$ is even, so $3\nmid2^a+1$. Every seed prime is simple. Hence each $F_d$ has disjoint seed roots, and their descendant graphs are disjoint by unique supply to simple primes. Let $J_d$ count the copies of $3$ supplied by one such layer, and $C_d$ count the powers of $2$ in its simple successors. Multiplying its exact successors and cancelling its simple children gives its abundance $A_d=2^{C_d}3^{J_d}/F_d$. With

$$
R_d=\log\frac{F_d}{2^{k\varphi(d)}}=
\sum_{c\mid d}\mu(d/c)\log(1+2^{-kc}),
$$

this is $A_d=2^{C_d-k\varphi(d)}3^{J_d}e^{-R_d}$. The layer charges sum to eight. See the [layer ledger](erdos1052-compressed-suppliers.md#the-budget-of-a-layer) for the corresponding identity with repeated factors in the seed.

## The phase $k=8$

The initial factor is $257$, forcing $257\to43\to11$ and sending two copies of $3$. Those three simple rows increase the fixed dyadic cost to 18. The remaining layers omit $E'=E\cup\{11,43,257\}$, spend six copies of $3$ in total and have combined abundance strictly below $W'=187353/131072$. The fixed cost excludes $m=1$, since then $a+1=9$.

The index $m$ is coprime to $15$. If $3\mid m$, the seed contains $97\mid2^{24}+1$, and $97+1=2\cdot7^2$. If $5\mid m$, then $4278255361\mid2^{40}+1$ forces the prime path $4278255361\to2139127681\to101\to17$, duplicating the core's supply of $17$. The full [seed screen](erdos1052-terminal-prime-bounds.md#all-additional-seed-primes-exceed-109) gives $a\ge1928$.

For $d>1$ every divisor $c>1$ of $d$ is at least seven. By the logarithmic sum,

$$
\bigl|R_d-\mu(d)\log(257/256)\bigr|
\le \sum_{\substack{c\ge7\\c\ \mathrm{odd}}}2^{-8c}
<2^{-55}.
$$

Each layer has $1\le A_d<W'$. For $J_d=1,3,5$, no power-of-two multiple of $3^{J_d}e^{-R_d}$ lies in this interval. Indeed the mantissas $3/2,27/16,243/128$, even after multiplication by $256/257$ and $e^{-2^{-55}}$, exceed $W'$, and their next lower power-of-two multiples are below one even with the opposite corrections.

For $J_d=2$, the only possible dyadic scaling puts $A_d$ within $2^{-40}$ of one of $2313/2048,288/257,9/8$, according as $\mu(d)=-1,1,0$. The exact enumeration below excludes each interval for a forest omitting $E'$ with at most two copies of $3$ to spend. Finally every prime-power index $d>1$ has $J_d>0$ by the [pure negative and positive layer obstructions](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch). Thus each of the $\Omega(m)$ prime-power indices consumes at least four of the six available copies of $3$. It follows that $m$ is prime.

## The phases $k\ge64$

The core remains $E$, the total budget is eight and $1\le A_d<W$ for each layer. The sum for $R_d$ gives $\lvert R_d\rvert<2^{-63}$ for all $d$. In the initial layer $R_1=\log(1+2^{-k})>0$, which excludes $J_1=0$ because the candidate abundance then lies below one or above $W$. Every prime-power layer $d>1$ likewise has $J_d>0$ by the cited pure-layer obstructions.

For each such layer, $J_d=1$ and $J_d=2$ give abundance within $2^{-40}$ of $3/2$ and $9/8$, respectively. Both intervals are excluded by the replay, using only the core omissions $E$. The mantissa $27/16$ for $J_d=3$ exceeds $W$ after either correction. Therefore the initial layer and the $\Omega(m)$ prime-power layers each use at least four copies of $3$. There are at most two such layers. If $m$ is prime, their charges are exactly four, so both abundances are within $2^{-40}$ of $81/64$. The replay excludes this interval upon omitting both $5$ and $11$, in addition to $E$. By disjointness each layer has exactly one of $5$ and $11$.

Some phases are already ruled out by direct witnesses. At $k=4$, the seed root $17$ duplicates the core's $17$. At $k=16$, $65537+1$ supplies $331$, already supplied by $661$. At $k=128$, the certified seed root $5704689200685129054721$ supplies $7$, already supplied by $83$. Its primality certificate is in [the sole-large-repeat replay](erdos1052-sole-large-repeat.py). The [Fermat collision replay](erdos1052-fermat-transfer-support.md) excludes $v_2(a)=5,6,10,11,12,13,15,17,18,19,25,30,36,39,52,284,287$ for every transfer supported on one prime. Neither the layer allocation nor those phase exclusions close $3^{11}$ overall.

## Exact replay

Run from this directory. The [gap verifier](erdos1052-semiprime-three-intervals.py) builds simple forests in increasing order and sums a certified upper bound for the unseen paths. It takes the budget as an upper bound, so it includes profiles that spend less than the specified number of copies. Filtering both generators enforces the fixed omissions in the uncharged and charged branches. Each asserted count and horizon refers to the closed search for the half-open interval with the specified centre and radius.

```sh
python3 - <<'PY'
from fractions import Fraction
from math import isqrt
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
core = {3, 7, 17, 67, 83, 331, 661}
stripped = core | {11, 43, 257}
radius = Fraction(1, 1 << 40)

def gap(centre, budget, omitted):
    def uncharged(roots, cutoff, horizon):
        return (row for row in pure['next_vertices'](roots, cutoff, horizon)
                if row[0] not in omitted)

    def charged_candidate(p):
        return p not in omitted and pure['could_be_prime'](p)

    return verify(centre - radius, centre + radius, uncharged,
                  charged_candidate, budget=budget, omit_three=True)

assert gap(Fraction(2313, 2048), 2, stripped) == (736, 227897314880)
assert gap(Fraction(288, 257), 2, stripped) == (475, 1610045569)
assert gap(Fraction(9, 8), 2, stripped) == (194, 21001801)
assert gap(Fraction(3, 2), 1, core) == (22, 192)
assert gap(Fraction(9, 8), 2, core) == (227, 21001801)
assert gap(Fraction(81, 64), 4, core | {5, 11}) == (49, 186)
for p in (97, 4278255361, 2139127681, 101):
    assert all(p % q for q in range(2, isqrt(p) + 1))
assert pow(2, 24, 97) == 96 and (97 + 1) % 49 == 0
assert pow(2, 40, 4278255361) == 4278255360
assert (4278255361 + 1) % 2139127681 == 0
assert (2139127681 + 1) % 101 == 0 and (101 + 1) % 17 == 0
PY
```
