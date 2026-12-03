"""Exact positive-lane search for 3^11 Fermat packets with five leaves."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod
import sys

EXPONENT = int(sys.argv[1])
LATE_CUTOFF = int(sys.argv[2]) if len(sys.argv) > 2 else 10**14
GAP_BITS = int(sys.argv[3]) if len(sys.argv) > 3 else 100
CORE, BUDGET, N, MIN_CHILD = {
    13: (frozenset((5, 7, 13, 17, 19, 103, 617, 398581)), 9, 3, 11),
    19: (frozenset((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917)), 14, 4, 17),
}[EXPONENT]
R = F(3**BUDGET, 2**((3**BUDGET).bit_length() - 1))
LOW = R - F(1, 2**GAP_BITS)
MULTIPLIERS = sorted({
    2**b * 3**j for b in range(1, 7) for j in range(4)
    if 2**b * 3**j < 2 * MIN_CHILD
})
assert LATE_CUTOFF < 2**60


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
    # Any mixed supplier has a second ordinary factor at least MIN_CHILD.
    options = [path(2 * MIN_CHILD * p - 1)]
    for multiplier in MULTIPLIERS:
        supplier = multiplier * p - 1
        if supplier not in CORE and prime(supplier):
            options.append(leaf_path_upper(supplier, depth - 1))
    return gain(p) * max(options)



def is_charge_leaf(p):
    z = p + 1
    while z % 2 == 0:
        z //= 2
    count = 0
    while z % 3 == 0:
        z //= 3
        count += 1
    assert z == 1
    return count


leaves = sorted({
    2**b * 3**j - 1
    for b in range(1, 12)
    for j in range(8)
    if 3 < 2**b * 3**j - 1 < 1000
    and 2**b * 3**j - 1 not in CORE
    and prime(2**b * 3**j - 1)
})
strength = sorted(
    [leaf_path_upper(p, 3) for p in leaves if p < 200] + [path(200)] * N,
    reverse=True,
)
few_leaf_cap = prod(strength[:N-1])
assert few_leaf_cap < LOW
max_leaf = next(p for p in range(30, 1000) if few_leaf_cap * path(p) < LOW)
tuples = [
    c for c in combinations([p for p in leaves if p < max_leaf], N)
    if prod(leaf_path_upper(p, 3) for p in c) >= LOW
    and sum(is_charge_leaf(p) for p in c) < BUDGET
]
assert tuples == {
    13: [(11, 23, 31), (11, 23, 47), (11, 23, 53), (11, 23, 71),
         (11, 31, 47), (11, 31, 53)],
    19: [(17, 47, 53, 71), (17, 47, 53, 107), (17, 47, 53, 127),
         (17, 47, 53, 191)],
}[EXPONENT]
print("Core", EXPONENT, "max leaf <", max_leaf, "tuples", len(tuples), flush=True)
if len(sys.argv) > 4:
    requested = tuple(map(int, sys.argv[4].split(",")))
    assert requested in tuples
    tuples = [requested]


@lru_cache(maxsize=25000)
def candidates_after(active, last, budget, top):
    result = []
    for size in range(1, len(active) + 1):
        for children in combinations(active, size):
            ordinary_product = prod(children)
            for charge in range(budget + 1):
                value = ordinary_product * 3**charge * 2
                while value - 1 <= top:
                    p = value - 1
                    if p > last and p not in CORE and prime(p):
                        result.append((p, charge, children))
                    value *= 2
    return tuple(sorted(result))


@lru_cache(None)
def pending_bound(pending):
    return prod(leaf_path_upper(p, 3) for p in pending)


nodes = 0
unfinished = []
visited = set()


def search(active, pending, last, budget, current_gain, selected):
    global nodes
    nodes += 1
    if current_gain >= R or sum(is_charge_leaf(p) for p in pending) > budget:
        return
    state = (active, pending, last, budget, current_gain)
    if state in visited:
        return
    visited.add(state)

    future_leaf_bound = pending_bound(pending)
    prior_bound = current_gain * future_leaf_bound
    top = min(pending[0], LATE_CUTOFF) if pending else LATE_CUTOFF
    if prior_bound < LOW:
        theoretical_top = int(1 + 4 * len(active) / (LOW - prior_bound))
        if pending and pending[0] > theoretical_top and theoretical_top <= last:
            return
        top = min(top, theoretical_top)
    if top <= last:
        return
    # First-parent lower bound from the immediate options, unless
    # a later sibling supplies a new mixed option.
    options = candidates_after(active, last, budget, top)
    first_by_child = {
        child: min(top + 1, 2 * child * (last + 2) - 1)
        for child in active
    }
    for p, charge, children in options:
        for child in children:
            if p < first_by_child[child]:
                first_by_child[child] = p
    if current_gain * future_leaf_bound * prod(path(p) for p in first_by_child.values()) < LOW:
        return

    for p, charge, children in options:
        if pending and p >= pending[0]:
            break
        if current_gain * future_leaf_bound * path(p)**len(active) < LOW:
            break
        remaining = tuple(child for child in active if child not in children) + (p,)
        search(remaining, pending, p, budget - charge, current_gain * gain(p),
               selected + (p,))

    if pending:
        p = pending[0]
        if p <= top and current_gain * future_leaf_bound * path(p)**len(active) >= LOW:
            search(active + (p,), pending[1:], p, budget - is_charge_leaf(p),
                   current_gain * gain(p), selected + (p,))
    elif current_gain * path(LATE_CUTOFF + 1)**len(active) >= LOW:
        unfinished.append((selected, active, budget, current_gain))


for leaves_tuple in tuples:
    before = nodes
    remains = len(unfinished)
    search((), leaves_tuple, 1, BUDGET - 1, F(1), ())
    print(leaves_tuple, "nodes", nodes-before, "unfinished", len(unfinished)-remains, flush=True)
print("Cutoff", LATE_CUTOFF, "gap bits", GAP_BITS, "nodes", nodes, "unfinished", len(unfinished))
for state in sorted(unfinished, key=lambda value: value[-1], reverse=True)[:10]:
    print(state, "gap", float(R - state[-1]))
if unfinished:
    sys.exit(1)
