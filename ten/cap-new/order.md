# A lower conditional cutoff for the sole repeated component 3¹⁹

The existing [charge argument](../../research/erdos1052/erdos1052-h2-3e19-charge-replay-2026-12-12.md) needs a zero-unresolved cap-13 replay to make the following implication useful. No checkpoint subtotal proves that hypothesis.

Let A=v₂(n), t=v₂(A), with t≥3. Every Fermat-layer prime q dividing 2^(2^t)+1 is simple and has q=1+k·2^(t+2) by the existing [order argument](../../research/erdos1052/erdos1052-h2-3e19-pure-seed-support-replay-2026-12-12.md). At least one such q is 2 modulo 3, since their product with multiplicities is. It pays a copy of 3. If all 14 remaining copies must be paid below 2^224, then this q is below that bound. Its multiplier lies between 1 and 2^(222−t)−1 inclusive and is 1 modulo 3 at even t or 2 modulo 3 at odd t.

The [direct sieve](order.cpp) deletes candidates divisible by a prime up to 131071, always smaller than the production candidates, and then tests the exact Fermat congruence by GMP modular exponentiation. Composites passing it would be retained. The [closure sieve](closure-order.cpp) also removes candidates whose q+1 is divisible by a forbidden small prime. All ten fixed simple primes already receive their unique supply from the [fixed closure](../../experiments/h2_3e19_forced_terminal.py). A new simple row cannot supply them. Recursively a new simple prime p is forbidden if p+1 contains a forbidden child or the square of an odd prime other than 3. Children are smaller, so the sieve table can be filled in increasing order. These tests are necessary conditions only.

See the [independent review](../audit-new/cap-order-review.md), which checked all small-prime flags and a separate positive control. The original C++ small-range screen and the new direct screen have identical hits at heights 5 through 31 and cutoff 2^34, including the composite 4294967297. A separate [Python replay](python200.log) agrees at heights 200 through 221. The [partial ledger](partial-collisions.log) and [finite controls](finite.log) were rerun, including all A≤256. The 42 original and 118 partial phase certificates cover 121 distinct heights. The earlier conditional upper height 200 had 117 unexcluded indices.

The strengthened order tests are computational. Their conclusions also require the [even-exponent shape reduction](../../research/erdos1052/erdos1052-h2-3e19-even-exponent-shapes-2026-12-12.md) for the claim that only pure powers of two remain, and the charge result for odd A. They cannot establish an unrestricted exponent bound.

## Reproduction

Run at the research root. Compile with assertions enabled.

~~~sh
d=ten/cap-new
c++ -O3 -std=c++17 "$d/order.cpp" $(pkg-config --cflags --libs gmp) -o /tmp/erdos1052-gmp-order
c++ -O3 -std=c++17 "$d/closure-order.cpp" $(pkg-config --cflags --libs gmp) -o /tmp/erdos1052-closure-order
/tmp/erdos1052-gmp-order 5 31 34
/tmp/erdos1052-gmp-order 195 221 224
/tmp/erdos1052-closure-order 192 194 224
/tmp/erdos1052-closure-order 190 191 224
/tmp/erdos1052-closure-order 189 189 224
/tmp/erdos1052-closure-order 188 188 224
python3 -B experiments/h2_3e19_large_fermat_roots.py --min-height 200
python3 -B experiments/h2_3e19_fermat_replay.py --finite
python3 -B experiments/h2_fermat_partial_collisions.py experiments/reports/h2_3e19_fermat_512.json
python3 -B ten/cap-new/indices.py
~~~

## Updated result under the earlier reductions

All heights 188 through 221 returned zero hits. The [pinned sources and outputs](orders.sha256) are checked by pin_check.py, including the complete ranges for the direct and closure runs. After the earlier phase exclusions this removes twelve further indices, leaving [105 pure powers](indices.log). Together with the completed cap-13 calculation and the earlier fixed-core reductions, this gives A≤2^187 in this branch. This replaces the earlier conditional figure 2^200. The independent sieve review preceded the last four heights and the added hash checks. It reviewed the common algorithm, not another full replay of those heights.
