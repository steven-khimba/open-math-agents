# The singleton denominator at 16651 exceeds 298

Under the [six-candidate hypotheses](erdos1052-six-candidate-three-cuts.md), suppose the repeated origin at $w=16651$ has no other repeated origin downstream. The [denominator replay](erdos1052-six-candidate-denominator-sieve.md#exact-terminal-test-at-16651) left one profile through denominator 253. Its abundance is $2^{7096}/w^{506}$, with the groups at 7 and 8191 present. This profile requires a larger terminal contribution than the singleton forest permits.

Every simple terminal in the forest has the form $t=2^c w^i-1$, with $i\ge0$. At $t>30000$, the restriction $t\equiv1\pmod3$ and $w\equiv1\pmod3$ give $c$ odd. The [terminal path estimate](erdos1052-six-candidate-layer-budget.md#terminal-paths-and-the-shared-abundance-budget) charges at most $2/(t+1)$ to each path. The exact possible primes above 30000 with $i\le6$ and $t\le10^{10}$ are 131071, 524287, 2147483647, 33301, 34101247, 545619967 and 2218046407. PARI/GP verifies the enumeration.

For each $i\le6$, if $C_i$ is the first odd cost giving a candidate above $10^{10}$, the remaining summands total at most $8/(3\cdot2^{C_i}w^i)$ by a geometric series. The contribution for $i\ge7$ is bounded by $2/[w^6(w-1)]$, allowing every positive dyadic cost. Below the 30000 cutoff the original group's intervals already cover the eligible terminals. The row on 31 belongs to 3967, and 7933 sends a copy of 3967, so both are outside this singleton forest.

Tighten the path at $t=131071$. A simple parent must be $kt-1$ with $k\equiv2\pmod6$. The candidates at $k=2,8$ are composite, so a first parent is at least $Q=1834993$. The terminal and its allocated path therefore have abundance at most $U=(1+1/t)(Q+1)/(Q-1)$. Its charge can be replaced by $1-1/U$. The same charge bounds a path consisting of the terminal alone, and omitting the path consumes no charge. Combining the charges as in the original path estimate bounds the total terminal abundance multiplier by $1/(1-\sum\mathrm{charge})<1.000073$.

The denominator-253 profile requires a multiplier strictly greater than 1.000073 after the small group ceilings and the correction for $w^{E_w}$ have been included. Replaying all denominators with the tighter terminal cap excludes each $h\le298$. The first necessary interval match is $h=299$, $m=4193$, $k=28$, with the groups at 3 and 8191. It would have $j_w=8372$ and dyadic cost $117404$. A match certifies only membership in the relaxed arithmetic intervals. The denominator for a general strongly connected transfer component remains unbounded by this calculation.

Run the [exact replay](erdos1052-16651-singleton-tail.py) with Python 3 and PARI/GP available as `gp`.

```sh
python3 research/erdos1052/erdos1052-16651-singleton-tail.py
```
