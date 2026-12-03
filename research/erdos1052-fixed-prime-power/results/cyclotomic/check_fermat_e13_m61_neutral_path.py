"""Verify first-parent floors for the remaining seven-leaf M61 option."""

from fractions import Fraction as F
from functools import cache
from sys import argv

P = 2**61 - 1
PROFILES = {
    13: (F(19683, 16384), (5, 7, 13, 17, 19, 103, 617, 398581),
         {(11, 23, 31): 1472, (11, 31, 47): 6122}, 2237, 40),
    19: (F(4782969, 4194304), (5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917),
         {(17, 47, 53): 4352, (17, 47, 71): 4352}, 381, 50),
}
profile = int(argv[2]) if len(argv) > 2 else 13
R, core, FLOORS, tuple_count, min_height = PROFILES[profile]
CORE = frozenset(core)
LIMIT = max(FLOORS.values())
assert F(1, 2**128) + R * (F(1, P) + F(2, 18*P - 2)) < F(1, 2**60)
assert LIMIT < 2**(min_height + 2) - 2


def factors(n):
    answer = {}
    trial = 2
    while trial * trial <= n:
        while n % trial == 0:
            answer[trial] = answer.get(trial, 0) + 1
            n //= trial
        trial += 1
    if n > 1:
        answer[n] = 1
    return answer


@cache
def leaf_closure(q):
    if q in CORE:
        return None
    ordinary = {p: power for p, power in factors(q + 1).items() if p > 3}
    if not ordinary:
        return frozenset((q,))
    if max(ordinary.values()) > 1:
        return None
    return siblings(ordinary)


def siblings(children):
    leaves = frozenset()
    for q in children:
        new = leaf_closure(q)
        if new is None or new & leaves:
            return None
        leaves |= new
    return leaves


def candidate(n):
    # Reject only when a specific base proves compositeness.
    d = n - 1
    power = 0
    while d % 2 == 0:
        power += 1
        d //= 2
    for base in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        res = pow(base, d, n)
        if res in (1, n - 1):
            continue
        for _ in range(power - 1):
            res = res * res % n
            if res == n - 1:
                break
        else:
            return False
    return True


if profile == 19:
    # Any smaller parent is composite or would demand a fixed-core prime.
    for multiplier in range(2, 18, 2):
        assert CORE.intersection(factors(multiplier)) or not candidate(multiplier * P - 1)


with open(argv[1]) as source:
    next(source)
    raw = [tuple(map(int, row.split())) for row in source if row.strip()]
shapes = {shape: [frozenset(row[:-1]) for row in raw if row[:3] == shape and row[-1] == P]
          for shape in FLOORS}
assert sum(map(len, shapes.values())) == tuple_count
first = {}
for multiplier in range(2, LIMIT + 1, 2):
    if multiplier % 3 != 2:
        continue
    ordinary = {q: power for q, power in factors(multiplier).items() if q > 3}
    if any(power != 1 for power in ordinary.values()):
        continue
    leaves = siblings(ordinary)
    if leaves is None or not candidate(multiplier * P - 1):
        continue
    for shape, rows in shapes.items():
        if shape not in first and any(leaves <= row for row in rows):
            first[shape] = multiplier
            print(shape, "tuples", len(rows), "first multiplier", multiplier,
                  "sibling leaves", sorted(leaves))
assert first == FLOORS
