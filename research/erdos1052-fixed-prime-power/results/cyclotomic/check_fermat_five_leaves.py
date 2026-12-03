"""Exact positive-lane search for 3^11 Fermat packets with five leaves."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod
import sys

CORE = frozenset((7, 17, 67, 83, 331, 661))
R = F(6561, 4096)
GAP_BITS = int(sys.argv[2]) if len(sys.argv) > 2 else 128
LOW = R - F(1, 2**GAP_BITS)
LATE_CUTOFF = int(sys.argv[1]) if len(sys.argv) > 1 else 10**14
assert 31 < LATE_CUTOFF < 2**95


@lru_cache(None)
def prime(p):
    if p < 2:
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



TOP_LEAF = 2**44
assert LATE_CUTOFF > TOP_LEAF
base = gain(5) * leaf_path_upper(19, 3) * leaf_path_upper(11, 3)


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
    for b in range(1, 45)
    for j in range(6)
    if 19 < 2**b * 3**j - 1 <= TOP_LEAF
    and 2**b * 3**j - 1 not in CORE
    and prime(2**b * 3**j - 1)
})
triples = [
    c for c in combinations(leaves, 3)
    if c[0] < 154 and c[1] < 1223
    and base * prod(leaf_path_upper(p, 3) for p in c) >= LOW
    and sum(is_charge_leaf(p) for p in c) <= 5
]
print("Candidate leaves", len(leaves), "triples", len(triples), flush=True)
if len(sys.argv) > 3:
    requested = tuple(map(int, sys.argv[3].split(",")))
    assert requested in triples
    triples = [requested]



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
    state = (active, pending, budget, current_gain)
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


initial = (5, 11, 19)
for triple in triples:
    before = nodes
    remains = len(unfinished)
    search((11, 19), triple, 19, 5, prod(gain(p) for p in initial), initial)
    print(triple, "nodes", nodes-before, "unfinished", len(unfinished)-remains, flush=True)
print("Cutoff", LATE_CUTOFF, "gap bits", GAP_BITS, "nodes", nodes, "unfinished", len(unfinished))
for state in sorted(unfinished, key=lambda value: value[-1], reverse=True)[:10]:
    print(state, "gap", float(R - state[-1]))
if unfinished:
    sys.exit(1)
