"""Exact residue and weighted transition checks for pure-ray-modular-lanes.md."""

from collections import deque
from fractions import Fraction
from math import lcm


states = range(1, 6)
gaps = (3, 7, 11)
expected_zero = {1: [], 2: [(1, 3)], 3: [(2, 3), (5, 7)], 4: [(3, 3)], 5: [(4, 3)]}
zero_edges = {residue: [] for residue in states}
weighted_rows = {residue: Fraction() for residue in states}
weights = (Fraction(17, 25), Fraction(17, 50), Fraction(17, 100))
positive_vector = (5, 9, 14, 12, 15)

for residue in states:
    for gap, weight in zip(gaps, weights):
        target = (pow(2, gap, 7) * residue - 1) % 7
        if target not in states:
            continue
        cost = 3 * gap - 13 + 4 * (residue - target)
        assert cost == 0 or cost >= 4
        if cost == 0:
            zero_edges[residue].append((target, gap))
        weighted_rows[residue] += weight * positive_vector[target - 1]

assert zero_edges == expected_zero
assert Fraction(1, 8) < Fraction(119, 200) ** 4
max_ratio = max(weighted_rows[r] / positive_vector[r - 1] for r in states)
assert max_ratio == Fraction(663, 700)

modulus = 8191
edges = {}
for residue in states:
    for other in range(1, modulus - 1):
        edges[residue, other] = []
        for target, gap in zero_edges[residue]:
            target_other = (pow(2, gap, modulus) * other - 1) % modulus
            if target_other not in (0, modulus - 1):
                edges[residue, other].append((target, target_other))

indegree = dict.fromkeys(edges, 0)
longest = dict.fromkeys(edges, 0)
for targets in edges.values():
    for target in targets:
        indegree[target] += 1

queue = deque(vertex for vertex in edges if not indegree[vertex])
processed = 0
while queue:
    vertex = queue.popleft()
    processed += 1
    for target in edges[vertex]:
        longest[target] = max(longest[target], 1 + longest[vertex])
        indegree[target] -= 1
        if not indegree[target]:
            queue.append(target)

assert processed == len(edges) == 40945
assert sum(map(len, edges.values())) == 40940
assert max(longest.values()) == 13126
print('All modular lane, zero-cost path, and exact weighted-row checks passed.')

# Exact 15-step contraction for the other mod-5 lane at exponent 1/3.

primes = (7, 11, 13)
modulus = 1001
lane_states = {r for r in range(modulus) if all(r % prime not in (0, prime - 1) for prime in primes)}
remainders = (Fraction(1), Fraction(4, 5), Fraction(16, 25))
assert remainders[1] ** 3 > Fraction(1, 2)
assert remainders[2] ** 3 > Fraction(1, 4)
upper = {
    gap: Fraction(2**20, 2**20 - 1) * remainders[gap % 3] / 2 ** (gap // 3)
    for gap in range(1, 61, 4)
}
den = lcm(*(weight.denominator for weight in upper.values()))
lane_edges = {
    r: [
        (target, int(weight * den))
        for gap, weight in upper.items()
        if (target := (pow(2, gap, modulus) * r - 1) % modulus) in lane_states
    ]
    for r in lane_states
}
assert len(lane_states) == 495
assert sum(map(len, lane_edges.values())) == 4920
counts = dict.fromkeys(lane_states, 1)
for _ in range(15):
    counts = {
        residue: sum(weight * counts[target] for target, weight in targets)
        for residue, targets in lane_edges.items()
    }
assert 250 * max(counts.values()) < 243 * den**15  # Contraction by less than 0.972.
print('The other residue lane contracts exactly at exponent 1/3.')
