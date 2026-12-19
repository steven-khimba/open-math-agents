# Erdős 938 • results of the three experiments

## 1. Prime index comparison

[Counts and replay](dec19-prime.md). After the original pilot, 9 of 160 primes and 10 of 280 composites through j=1501 passed b≤10000. No convincing reason to restrict the search to primes.

## 2. Exact block skipping

[Initial benchmark](dec19-geometry-screen.md) and [integer implementation](dec19-strip.py). Run python3 dec19-strip.py from this directory. The latter uses only the input data and brute reference from the initial prototype. Its exclusion decisions use integer and rational arithmetic throughout.

For a putative hit in the interval X²±d with d<2X−1, the difference between a and f(b)=X/b^(3/2) is less than 2/b^(3/2). On b=B+i with 0≤i≤h≤2B/3, set S=2^112 and F=floor(S f(B)). The tangent is f(B)(1−3i/(2B)). Replacing f(B) by F/S underestimates this by at most 1/S. The convex remainder is between zero and (15/8) f(B) (h/B)² by the second derivative. Round both allowances and the interval width outwards. For any reduced p/q approximating the tangent slope, the possible integer z=q a−p i is now in a single computable interval, since the linear part takes its extrema at the ends. For each such z, solve −p i=z modulo q and check only the indicated offsets by exact multiplication. Approximation quality affects runtime only.

[Run log](dec19-strip.log) columns give row, first b, count, block size, blocks, z values, products checked, hits, seconds and optional brute seconds. Matches brute on four 200000-value slices, the obstructed b=42 control including duplicate 168 and eight planted nonsquare controls. The following additional ranges are **isolated**, with no claim to the intervening gaps.

| Row | Inclusive b range | Exact product tests | Intruders |
|---|---|---:|---:|
| 9 | 4000000000000–4000999999999 | 714324 | 0 |
| 10 | 100000000000000–100000999999999 | 2232746 | 0 |

Near b=10^11 on row 10 the Python version is roughly as slow as Python brute force. At the high end, the useful next test is a compiled version of this residue enumeration against the existing optimised scanner, including the dual curve for small a. Do not extrapolate timings to the full search.

## 3. Alternative core pairs

[Bounded initial search](dec19-gaps-results.md). The [broader conic search](dec19-conics.py) uses squarefree 2≤b<h≤60. For u=b³, v=h³ look for a seed u a²+v c²=2x² with 1≤a,c≤100. There were 129 seeded pairs. For each, use rational slopes m/n approximating the four signed diagonal directions (±x/√u−a)/(±x/√v−c), including rescaled continued fractions. With z=u m²+v n² and t=u a m+v c n, reflect to (az−2mt,cz−2nt,xz), take absolute values and divide out the common gcd. This preserves the equation. Decimal approximations choose proposals only. The search is incomplete and does not establish a minimum across all slopes.

[146 exact proposals](dec19-conics.log) on 48 pairs passed the square spacing bound. 81 survived all b from 2 through 10000. The [full interval check](dec19-conics-cert.cpp) verified all 14 of these with X below 10^20. The other 67 remain screened only. For U=X²+d−1 choose K=floor(U^(1/5)). Either a or b is at most K for any a²b³≤U. For each fixed coordinate through K, take the largest allowed other coordinate using integer-corrected roots. If this gives the middle square step down once. A product above X²−d then disproves consecutiveness. The selected rows fit unsigned 128 bits. The certifier also rejected all nine deliberately reintroduced obstructed rows with X below 10^13.

[Full results](dec19-conics-cert.log). These seven certified X values had no literal decimal middle square match in the two local research collections checked (text files under 10 MB, selected extensions, top level). This is a local comparison only. No priority claim.

| X | d | Endpoint cores, unordered |
|---:|---:|---|
| 142849562 | 8190628 | 2,26 |
| 533732268 | 61706952 | 2,6 |
| 96228451250 | 12491313668 | 2,23 |
| 980576397438 | 319155056156 | 2,58 |
| 700093762472530 | 93985826335100 | 2,15 |
| 10527224501106925502 | 578831410219185596 | 2,11 |
| 13194991281333152260 | 15692266412874313525 | 3,5 |

The smallest d/X in this scan is the previously known 82564/16856942. The 2,11 row has d/X about 0.055. Each triple is X²−d, X², X²+d. No infinite family follows.

    python3 dec19-conics.py > dec19-conics.log
    g++ -O3 -std=c++17 dec19-conics-cert.cpp -o /private/tmp/dec19-cert
    /private/tmp/dec19-cert < dec19-conics.log
    awk 'NR==1 || ($8>0&&length($2)<14){$8=0;print}' dec19-conics.log | /private/tmp/dec19-cert
