"""Enumerate the complete low-prime frontier by rooting disjoint closures."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
from sys import argv


CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))
B = int(argv[1]) if len(argv) > 1 else 10000
K = int(argv[2]) if len(argv) > 2 else 60
MAX_LEAF = 2**42
R = F(19683, 16384)
LOW = R - F(1, 2**K)
assert K >= 38 or ("projection" in argv[5:] and len(argv) >= 6 and K > 0)
assert B < MAX_LEAF

leaf_input = argv[4] if len(argv) > 4 else Path(__file__).with_name("fermat-e13-four-envelope.out")
with open(leaf_input) as file:
    next(file)
    allowed_tuples = [tuple(map(int, line.split())) for line in file if line.strip()]
processed_to_pending = defaultdict(list)
for row in allowed_tuples:
    processed = frozenset(p for p in row if p <= B)
    pending = tuple(p for p in row if p > B)
    processed_to_pending[processed].append(pending)
allowed_partial_leaves = {
    frozenset(part)
    for subset in processed_to_pending
    for size in range(len(subset) + 1)
    for part in combinations(subset, size)
}

prime_mask = bytearray(b"\x01") * (B + 1)
prime_mask[:2] = b"\0\0"
for p in range(2, isqrt(B) + 1):
    if prime_mask[p]:
        prime_mask[p*p:B+1:p] = b"\0" * ((B - p*p)//p + 1)
small_primes = [p for p in range(5, isqrt(B+1)+1) if p <= B and prime_mask[p]]

def factor_odd(number):
    factors = {}
    for p in small_primes:
        if p*p > number:
            break
        if number % p == 0:
            power = 0
            while number % p == 0:
                number //= p
                power += 1
            factors[p] = power
    if number > 1:
        factors[number] = 1
    return factors

components = {}
for p in range(5, B + 1, 2):
    if not prime_mask[p] or p in CORE:
        continue
    odd = p + 1
    while odd % 2 == 0:
        odd //= 2
    charge = 0
    while odd % 3 == 0:
        odd //= 3
        charge += 1
    if charge > 8:
        continue
    factors = factor_odd(odd)
    if any(v != 1 or q not in components for q, v in factors.items()):
        continue
    used = {p}
    leaves = set()
    gain = F(p + 1, p)
    for child in factors:
        cv, cl, cc, cg = components[child]
        if not used.isdisjoint(cv):
            break
        used.update(cv)
        leaves.update(cl)
        charge += cc
        gain *= cg
    else:
        if not leaves:
            leaves.add(p)
        leaves = frozenset(leaves)
        if charge <= 8 and leaves in allowed_partial_leaves and gain < R:
            components[p] = (frozenset(used), leaves, charge, gain)

pool = [(p, *entry) for p, entry in components.items()]
print("cutoff", B, "rooted components", len(pool), flush=True)
if len(argv) > 3 and argv[3] == 'count':
    raise SystemExit(0)

# The global closed-support gain with no vertices through the cutoff
# cannot be attained by four new leaves.
tail = F(B + 2, B)
assert tail**4 < LOW

# Join records preserve the rooted components' disjointness and
# enough information to restart any surviving prefix.
entries = [defaultdict(list) for _ in range(3)]
entries[0][(frozenset(), 0)] = [(F(1), (), frozenset(), frozenset())]
for p, vertices, leaves, charge, gain in pool:
    entries[1][leaves, charge].append((gain, (p,), vertices, leaves))
for i, (p,v,l,c,g) in enumerate(pool):
    for q,w,m,d,h in pool[i+1:]:
        if c+d > 8 or l|m not in allowed_partial_leaves or g*h >= R or not v.isdisjoint(w):
            continue
        entries[2][l|m,c+d].append((g*h, (p,q), v|w, l|m))
for n in (1, 2):
    print("records", n, sum(map(len, entries[n].values())), flush=True)
for groups in entries:
    for group in groups.values():
        group.sort(key=lambda t: t[0])
axes = [{key: tuple(record[0] for record in group) for key, group in groups.items()}
        for groups in entries]

# Largest possible near-target error from the upper forest is
# attained when each active path and each as-yet-unseen leaf
# starts immediately after cutoff. No actual support is lost.
def charge_of(p):
    z = p + 1
    result = 0
    while z % 3 == 0:
        result += 1
        z //= 3
    return result

answers = {}
for k in range(1, 5):
    m = k//2
    n = k-m
    for (a,c), left in entries[m].items():
        for (b,d), right in entries[n].items():
            possible = processed_to_pending.get(a|b)
            if not possible or not a.isdisjoint(b) or c+d > 8:
                continue
            # Deliberately allow every unseen leaf its full path
            # gain and every active root a slowest permitted suffix.
            cutoff_upper = tail**k
            best_pending = max(
                prod(F(p+1,p-1) for p in pending)
                for pending in possible
            )
            gain_lower = LOW / (cutoff_upper * best_pending)
            right_axis = axes[n][b,d]
            for g, roots, vertices, leaves in left:
                lo = bisect_left(right_axis, gain_lower/g)
                hi = bisect_left(right_axis, R/g)
                for h, more_roots, more_vertices, more_leaves in right[lo:hi]:
                    if roots and roots[-1] >= more_roots[0]:
                        continue
                    if vertices.isdisjoint(more_vertices):
                        pendings = tuple(
                            pending for pending in possible
                            if c+d+sum(charge_of(p) for p in pending) <= 8
                            and g*h*cutoff_upper*prod(F(p+1,p-1) for p in pending) >= LOW
                        )
                        if pendings:
                            answers[roots+more_roots] = (tuple(sorted(leaves|more_leaves)), c+d, g*h, pendings)
print("prefix checkpoints", len(answers), flush=True)
for roots, result in sorted(answers.items()):
    print(*roots, "leaves", *result[0], "charge", result[1], "gain", result[2],
          "pending", ";".join(",".join(map(str,pending)) for pending in result[3]))
