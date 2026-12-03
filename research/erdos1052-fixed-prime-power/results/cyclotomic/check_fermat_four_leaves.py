"""Exact positive-lane search for 3^11 Fermat packets with at most four leaves."""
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


neutral_tail = 1 / (1 - F(8, 3 * (2**13 - 2)))
assert F(3, 2) * path(154)**5 * neutral_tail < LOW
assert F(27, 17) * path(1223)**5 * neutral_tail < LOW

assert gain(5) * leaf_path_upper(19, 2) * leaf_path_upper(11, 2) <= F(3, 2)
assert leaf_path_upper(23, 1) <= F(18, 17)
assert leaf_path_upper(31, 2) <= F(18, 17)
assert path(37) <= F(18, 17)
assert F(27, 17) < LOW

candidates = set()
for charge in range(6):
    for binary in range(1, 12):
        p = 2**binary * 3**charge - 1
        if 19 < p < 1223 and p not in CORE and prime(p):
            candidates.add(p)
base = gain(5) * leaf_path_upper(19, 3) * leaf_path_upper(11, 3)
pairs = [(p, q) for p, q in combinations(sorted(candidates), 2)
         if base * leaf_path_upper(p, 3) * leaf_path_upper(q, 3) >= LOW]
assert pairs == [(23, 31)]
print("Four-leaf candidate pair:", pairs[0], flush=True)

nodes = 0
unfinished = []


@lru_cache(None)
def candidates_after(active, last, budget):
    result = []
    for size in range(1, len(active) + 1):
        for children in combinations(active, size):
            ordinary_product = prod(children)
            for charge in range(budget + 1):
                value = ordinary_product * 3**charge * 2
                while value - 1 <= LATE_CUTOFF:
                    p = value - 1
                    if p > last and p not in CORE and prime(p):
                        result.append((p, charge, children))
                    value *= 2
    return tuple(sorted(result))


def search(active, last, budget, current_gain, selected):
    global nodes
    nodes += 1
    if current_gain >= R:
        return

    options = candidates_after(active, last, budget)
    # A held child can next be supplied jointly with an unseen
    # sibling, even if the candidates for immediate insertion
    # use only current open slots.
    first_by_child = {
        child: min(LATE_CUTOFF + 1, 2 * child * (last + 2) - 1)
        for child in active
    }
    for p, charge, children in options:
        for child in children:
            if p < first_by_child[child]:
                first_by_child[child] = p
    if current_gain * prod(path(p) for p in first_by_child.values()) < LOW:
        return

    for p, charge, children in options:
        if current_gain * path(p)**len(active) < LOW:
            break
        remaining = tuple(child for child in active if child not in children) + (p,)
        search(remaining, p, budget - charge, current_gain * gain(p),
               selected + (p,))

    if current_gain * path(LATE_CUTOFF + 1)**len(active) >= LOW:
        unfinished.append((selected, active, budget, current_gain))


initial = (5, 11, 19, 23, 31)
search((11, 19, 23, 31), 31, 4, prod(gain(p) for p in initial), initial)
print("Cutoff", LATE_CUTOFF, "gap bits", GAP_BITS, "nodes", nodes, "unfinished", len(unfinished))
for state in sorted(unfinished, key=lambda value: value[-1], reverse=True)[:10]:
    print(state, "gap", float(R - state[-1]))
if unfinished:
    sys.exit(1)
