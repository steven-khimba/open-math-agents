# Binary charged supplier with M17, M19 and M31 present

In the last one-charged-leaf pair, the charged leaf is 6143 and the next neutral leaf is 8191. This panel has the neutral leaves 131071, 524287 and 2147483647. The remaining charged nonleaf is incomparable with 6143, supplies one copy of 3, has two ordinary children, and is below \(2^{40}\) by the [parent charge-band replay](../README.md).

The smallest ordinary leaf below that nonleaf must be one of 11, 19, 23 or 31. The four larger minima close by exact arithmetic.

| Smallest leaf | Candidate subtrees | Continuation states |
| ---: | ---: | ---: |
| 47 | 216 | 882,946 |
| 127 | 69 | 1,030,882 |
| 383 | 76 | 379,013 |
| 8191 | 7 | 204,500 |
| Total | 368 | 2,497,341 |

## Coverage and reduction

Below \(2^{40}\), the prescribed ordinary leaves exhaust the possibilities. A neutral leaf has the form \(2^k-1\) with prime \(k\). In the remaining range \(32\le k\le40\), only 37 is prime, and \(223\mid 2^{37}-1\). Any extra charged leaf is forbidden by the one-charged-leaf scope. The charged nonleaf's proper ordinary descendants, other than the prescribed leaves, are neutral because the sole remaining unit of charge is at their root. Rooted subtrees are generated in increasing label order. An internal neutral vertex has successor shift \(2^k\prod_i p_i\), and the root shift is \(3\cdot2^k\prod_i p_i\), where \(k\ge1\) and the child supports are pairwise disjoint. A Miller–Rabin rejection certifies compositeness. Accepting a pseudoprime only enlarges the menu. The required arity is two, and a subtree containing 6143 would violate incomparability. The replay checks the full menu hash and all eight minimum-leaf counts.

For each candidate, fold the exact product of its gain factors into the starting fraction, subtract its total 3-charge, and forbid all its labels as later vertices. Place its root on the initial frontier. Every other vertex of the fixed subtree already has a supplier inside the subtree, so only its root can be consumed later. Even if that root is made available early, any original continuation remains allowed. All prescribed leaves consumed by the fixed subtree exceed 31. The prescribed order begins with 23 and 31 and contains at least four leaves in total. The fixed first four leaves and all relevant leaf deadlines therefore remain valid for the reduced search. The root is itself an early charged nonleaf. The target gain interval is unchanged.

## Replay

```sh
c++ -O3 -std=c++17 leaf-charge-prepaid-carrier.cpp -lgmpxx -lgmp -o /tmp/e11-prepaid-carrier
python3 q1-6143-M17-M19-side-tree-menu.py 40 > /tmp/e11-D1-carriers.tsv
set -o pipefail
for anchor in 47 127 383 8191; do
  python3 replay.py /tmp/e11-prepaid-carrier "$anchor" --menu /tmp/e11-D1-carriers.tsv | sed 's/ *$//' | diff -u "anchor${anchor}.out" - || exit 1
done
```
