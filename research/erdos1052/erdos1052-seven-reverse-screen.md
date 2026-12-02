# Reverse donor screen for seven rows before the singleton

In the [proper-source branch of the (13, 29) residual](erdos1052-fermat-five-proper-five.md), take the stage before the possible singleton at 641. With source width $k$ the frozen input is $I=641^2 5^4 61$ and the odd output is $O$. The source abundance is $2^kO/I$. The exact six-row replay excludes all 160,828 outgoing products by visiting 1,669,175 states. This experiment takes the output first and asks which row could have supplied its largest prime factor. The width-seven source has four ordinary repeated rows in addition to the three seeded bases 5, 61 and 641.

## Reserving the donor

If a prime $q$ divides $O$, at least one source row supplies it. A seeded base $p$ can do so only when its order modulo $q$ is even and its half-order is at most the source's upper bound for the exponent at $p$. Compute those bounds by the [ordered denominator recurrence](erdos1052-fermat-five-layer-budget.md#finite-exponent-bounds). The exponent bounds for $(5,61,641)$ are $(497,194,123)$ at width six and $(1003,392,249)$ at width seven. Compute the order exactly by successively testing the prime divisors of $q-1$. If all seeded bases fail, reserve one ordinary row of value $x$ for the donor. As $x+1$ is even and divisible by $q$, we have $x\ge 2q-1$. This argument allows the donor to supply additional primes.

Set $T=250000$. For every fixed seeded base, enumerate all allowed powers through $T$. Group higher powers in one interval whose maximum abundance comes from the first power above $T$. For the ordinary rows, enumerate every combination of distinct prime bases and admissible powers through $T$, using the existing exponent floors of three at 17 and four at 19. Each ordinary row above $T$ contributes an abundance in $[1,1+1/(T+1)]$. In the reserved calculation the donor occupies a separate slot with abundance at most $1+1/(2q_0-1)$, where $q_0$ is the least tested donor prime in that output class. The control leaves this slot available for any ordinary row. Both calculations test only outputs coprime to the frozen bases. Thus a small row whose successor supplies a frozen base is impossible and is discarded. Other untested compatibility requirements are relaxed.

Intersect the resulting exact rational intervals with the ordered output list. The inclusive endpoints enlarge the feasible set. An output outside the intervals is excluded for all exponents. An output inside still requires an actual factorisation.

## Exact counts

| Width | All outputs | Prime outputs | Prime outputs passing control | Prime outputs passing reverse screen | Additional exclusions from donor |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 160,828 | 24,690 | 19,910 | 12,104 | 7,806 |
| 7 | 80,414 | 12,658 | 12,540 | 10,161 | 2,379 |

Every listed prime output requires an ordinary donor. At width seven, 2,497 prime outputs are eliminated in total. The first prime ruled out specifically by the donor reservation is 122536133. There is also a check independent of the exponent caps. Among the 772 width-seven prime outputs $q\equiv3\pmod4$ for which all three seeded bases are quadratic residues, all three orders are odd. The control allows 762 and the reverse test allows 591.

The same test applies to a composite output coprime to all frozen bases when it has a prime divisor $q>T$ failing all three seeded order tests. Such a divisor is unique, since $T^2>O$. Removing candidate small factors through $O/T$ finds it without requiring complete factorisation of every output. The tested composite cohorts give the following bounds.

| Width | Composite outputs tested | Least donor prime | Passing control | Passing reverse screen | Additional exclusions from donor |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 27,031 | 250,543 | 21,790 | 14,654 | 7,136 |
| 7 | 11,894 | 251,297 | 11,766 | 10,002 | 1,764 |

Together the width-seven screens exclude **4,389 of 80,414** outgoing products, including **4,143** excluded specifically by the donor reservation. Of the 76,025 still open under this screen, 20,163 passed the tested intervals and 55,862 lay outside the two tested cohorts. The width-six screen likewise admits many outputs in the independently exhausted source. The earlier seven-row [two-large-recipient exclusion](erdos1052-fermat-five-two-large.md) is a conditional restriction on the exponent of 5; these output counts do not measure overlap with all other screens.

## All outgoing products and a larger donor catalogue

The extension uses every outgoing product, including products divisible by frozen primes. Write $F=3\cdot7\cdot11^2\cdot13\cdot29$ for the exterior capacity and $F_O=\gcd(F,O)$. For any row value $x$, let $m(x)$ be the largest divisor of $x+1$ supported on those five primes. A row is admissible only if $m(x)\mid F_O$. For any collection of rows of the source their **product** of these multiplicities also divides $F_O$.

For each $q\mid O$, check the seeded rows by exact order. For an even order $d$, check every exponent $e=d/2\pmod d$ through the individual cap for that seed. Keep exponents satisfying its lower bound, $p^e\equiv1\pmod4$, and $m(p^e)\mid F_O$. If a seed could supply $q$, leave that prime unrestricted. Otherwise enumerate all allowed anonymous prime powers $x\le 10^7$ and factor their odd successors. At each $q$ and each frozen multiplicity pattern retain the least donor value. If there is a compatible entry, its minimum bounds the supplying row below. If there are none, the row is at least $\max(10^7+1,2q-1)$. Take the largest of the separate lower bounds over $q\mid O$. This reserves just one row, even when different outgoing divisors have different suppliers.

The control enumerates small rows through 250,000, enforcing the combined multiplicities above. The donor test reserves a separate row whenever its lower bound exceeds 250,000. For each small-row choice the product of its exact abundances gives the lower output endpoint, and the previous upper bounds on all unselected rows other than the reserved donor give a provisional upper endpoint $U$. For each combined frozen pattern, take the largest $U$ among choices whose lower endpoint is already reached at $O$. If the donor floor is $L$, its contribution is at most $(L+1)/L$, so compatibility requires $U\ge OL/(L+1)$. The replay compares the floors of both sides after scaling by $2^{20}$. A strict failure of this rounded inequality proves failure of the exact one. The unreserved control agrees with the previous control at **every output** in its original prime and composite cohorts.

| Width | All outputs | A donor must exceed $10^7$ | Control exclusions | Further exclusions from reserving a donor | Total excluded | Unresolved |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 160,828 | 156,940 | 29,219 | 50,300 | 79,519 | 81,309 |
| 7 | 80,414 | 77,152 | 700 | 13,334 | **14,034** | **66,380** |

The width-seven result contains all 4,389 earlier exclusions. Of the 9,645 additional exclusions, 5,846 share at least one frozen factor with $F$. All 66,380 remaining outputs passed the combined screen. The exact six-row calculation rules out the 81,309 remaining outputs at that width by further constraints.

Run the new [screen](erdos1052-seven-reverse-screen.py) and the existing exhaustive six-row control from the repository root with Python assertions enabled.

```sh
python3 research/erdos1052/erdos1052-seven-reverse-screen.py
python3 research/erdos1052/erdos1052-fermat-five-proper-five.py --seed 641 --width 6
```
