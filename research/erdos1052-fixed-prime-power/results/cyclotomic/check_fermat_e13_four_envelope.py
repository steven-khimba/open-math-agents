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
LATE_CUTOFF = int(sys.argv[3]) if len(sys.argv) > 3 else 10**14
assert GAP_BITS >= 38
assert LATE_CUTOFF > 2**42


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
    for b in range(1, 43)
    for j in range(9)
    if 3 < 2**b * 3**j - 1 <= 2**42
    and 2**b * 3**j - 1 not in CORE
    and prime(2**b * 3**j - 1)
})

basic_caps = {p: leaf_path_upper(p, 4) for p in leaves}
survivors = []
baseline = 0
for tup in combinations(leaves, 4):
    if sum(q_charge(p) for p in tup) > 8:
        continue
    if prod(basic_caps[p] for p in tup) < LOW:
        continue
    baseline += 1
    arms = [options(p, min(set(tup)-{p}), DEPTH) for p in tup]
    if prod(a[0][-1] for a in arms) < LOW:
        continue
    left = pair_options(arms[0], arms[1])
    right = pair_options(arms[2], arms[3])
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
