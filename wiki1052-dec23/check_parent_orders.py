"""Check the short congruences used in ParentOrders.md."""
from math import gcd
from collections import Counter

counts = Counter()
for g in range(3, 1002, 2):
    for k in range(1, g):
        if gcd(g, k) != 1:
            continue
        if 2*k < g:
            counts['power'] += 1
        elif g == 3:
            assert k == 2  # opposite primitive sixth roots sum to one
            counts['sixth'] += 1
        elif 2*k == g+1:
            assert 2*k % g == 1 and 4 < g
            counts['inverse'] += 1
        else:
            assert (k+g-k) % g == 0 and 2*(g-k+1) < g
            counts['product'] += 1
print(sum(counts.values()), dict(counts))
