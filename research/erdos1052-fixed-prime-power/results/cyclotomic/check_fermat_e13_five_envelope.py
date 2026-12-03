"""Exact positive-lane search for 3^11 Fermat packets with at most four leaves."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod
import sys

CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))
R = F(19683, 16384)
GAP_BITS = int(sys.argv[1]) if len(sys.argv) > 1 else 60
LOW = R - F(1, 2**GAP_BITS)
DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 4
LATE_CUTOFF = int(sys.argv[3]) if len(sys.argv) > 3 else 10**17
assert GAP_BITS >= 52
assert LATE_CUTOFF > 2**53


@lru_cache(None)
def prime(p):
    if p < 5:
        return False
    if p % 2 == 0:
        return p == 2
    if p < 10**6:
        return all(p % divisor for divisor in range(3, isqrt(p) + 1, 2))
    odd_part = p - 1
    exponent = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        exponent += 1
    # Retain every probable prime, so only compositeness witnesses
    # can prune a genuine candidate.
    for base in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        residue = pow(base, odd_part, p)
        if residue in (1, p - 1):
            continue
        for _ in range(exponent - 1):
            residue = residue * residue % p
            if residue == p - 1:
                break
        else:
            return False
    return True


def gain(p):
    return F(p + 1, p)


def path(p):
    return F(p + 1, p - 1)


@lru_cache(None)
def leaf_path_upper(p, depth):
    if depth == 0:
        return path(p)
    # Any mixed supplier has a second ordinary factor at least 11.
    options = [path(22 * p - 1)]
    for multiplier in (2, 4, 6, 8, 12, 16, 18):
        supplier = multiplier * p - 1
        if supplier not in CORE and prime(supplier):
            options.append(leaf_path_upper(supplier, depth - 1))
    return gain(p) * max(options)




def q_charge(p):
    z = p + 1
    count = 0
    while z % 3 == 0:
        count += 1
        z //= 3
    return count


@lru_cache(None)
def options(p, sibling_floor, depth):
    """Pure recorded prefix and a cap including its entire eventual leaf path."""
    charge = q_charge(p)
    if depth == 0:
        return ((charge, frozenset((p,)), path(p)),)
    bound = min(2 * sibling_floor * p - 1, LATE_CUTOFF + 1)
    result = [(charge, frozenset((p,)), gain(p) * path(bound))]
    for j in range(9 - charge):
        value = 2 * p * 3**j
        while value - 1 < bound:
            parent = value - 1
            if parent not in CORE and prime(parent):
                for cost, vertices, cap in options(parent, sibling_floor, depth - 1):
                    if cost + charge <= 8:
                        result.append((cost + charge, vertices | {p}, gain(p) * cap))
            value *= 2
    return tuple(sorted(result, key=lambda x: x[-1], reverse=True))


def pair_options(left, right):
    result = []
    for a_cost, a_verts, a_gain in left:
        for b_cost, b_verts, b_gain in right:
            if a_cost + b_cost <= 8 and a_verts.isdisjoint(b_verts):
                result.append((a_cost + b_cost, a_verts | b_verts, a_gain * b_gain))
    return sorted(result, key=lambda x: x[-1], reverse=True)


leaves = sorted({
    2**b * 3**j - 1
    for b in range(1, 54)
    for j in range(9)
    if 3 < 2**b * 3**j - 1 <= 2**53
    and 2**b * 3**j - 1 not in CORE
    and prime(2**b * 3**j - 1)
})

basic_caps = {p: leaf_path_upper(p, 4) for p in leaves}
survivors = []
baseline = 0


def tuples_with_caps(prefix=(), budget=8, current_gain=F(1), after=0):
    remaining = 5-len(prefix)
    if not remaining:
        yield prefix
        return
    selected = leaves[after:]
    if len(selected) < remaining:
        return
    best = sorted((basic_caps[p] for p in selected), reverse=True)[:remaining]
    if current_gain * prod(best) < LOW:
        return
    for i, p in enumerate(selected, after):
        # If the largest three leaves are too large, erase their
        # three complete paths and apply the two-leaf bound.
        if len(prefix) == 2 and p >= 660:
            break
        # Erasing the two largest leaves costs at most 8/(p4-1).
        if len(prefix) == 3 and p > 2**40:
            break
        cost = q_charge(p)
        if cost <= budget:
            yield from tuples_with_caps(prefix+(p,), budget-cost, current_gain*basic_caps[p], i+1)


top_without_11 = sorted((cap for p, cap in basic_caps.items() if p != 11), reverse=True)[:5]
assert prod(top_without_11) < LOW
assert prod(sorted(basic_caps.values(), reverse=True)[:2]) + F(12,659) < LOW
assert F(1,2**GAP_BITS) + F(8,2**40) < F(1,2**36)
assert F(1,2**GAP_BITS) + F(4,2**53) < F(1,2**50)

for tup in tuples_with_caps((11,), 8-q_charge(11), basic_caps[11], leaves.index(11)+1):
    if prod(basic_caps[p] for p in tup) < LOW:
        continue
    baseline += 1
    arms = [options(p, min(set(tup)-{p}), DEPTH) for p in tup]
    if prod(a[0][-1] for a in arms) < LOW:
        continue
    left = pair_options(arms[0], arms[1])
    right_pair = pair_options(arms[2], arms[3])
    right = pair_options(right_pair, arms[4])
    if not left or not right:
        continue
    found = False
    for lc, lv, lg in left:
        if lg * right[0][-1] < LOW:
            break
        for rc, rv, rg in right:
            if lg * rg < LOW:
                break
            if lc + rc <= 8 and lv.isdisjoint(rv):
                found = True
                break
        if found:
            break
    if found:
        survivors.append(tup)

print("leaves", len(leaves), "baseline", baseline, "envelope", len(survivors))
for row in survivors:
    print(*row)
