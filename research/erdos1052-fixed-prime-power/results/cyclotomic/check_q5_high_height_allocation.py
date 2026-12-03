from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt, prod

from check_high_height_gain_allocation import (
    BINARY_NORMALIZATION,
    NEUTRAL_TAIL,
    could_reach,
    normalized_power,
)
from check_isolated_three_charge_cap import TRIAL_PRIMES, allowed_charge_starts


@cache
def factors(n):
    factorization = {}
    for prime in TRIAL_PRIMES:
        if prime * prime > n:
            break
        while n % prime == 0:
            n //= prime
            factorization[prime] = factorization.get(prime, 0) + 1
    if n > 1:
        factorization[n] = 1
    return factorization


@cache
def closure(p):
    ordinary_children = [r for r in factors(p + 1) if r not in (2, 5)]
    return frozenset({p}.union(*(closure(r) for r in ordinary_children)))


@cache
def gain(roots):
    return prod(F(p + 1, p) for p in roots)


@cache
def path_cap(p, depth):
    generic = F(p + 1, p - 1)
    if depth == 0:
        return generic
    continuation = F(14 * p, 14 * p - 2)
    for multiplier in (2, 8):
        supplier = multiplier * p - 1
        if supplier != 5 and all(supplier % d for d in range(2, isqrt(supplier) + 1)):
            continuation = max(continuation, path_cap(supplier, depth - 1))
    return min(generic, F(p + 1, p) * continuation)


def options(first):
    controls = [7, 31, 127] + list(first)
    boxes = {p: closure(p) for p in controls}
    caps = {p: path_cap(p, 6) for p in controls}
    profiles = set()
    for flags in product(range(3), repeat=len(controls)):
        owner = dict(zip(controls, flags))
        selected = [p for p in controls if owner[p]]
        if any(owner[r] != owner[p] for p in selected for r in boxes[p] if r in owner):
            continue
        if any(
            boxes[p] & boxes[r] and p not in boxes[r] and r not in boxes[p]
            for p in selected for r in selected if p < r
        ):
            continue
        labels = [frozenset(), frozenset()]
        cap = [F(1), F(4, 3)]
        cost = [0, 0]
        for p in selected:
            packet = owner[p] - 1
            labels[packet] |= boxes[p]
            cap[packet] *= caps[p]
            charge_base = 2 if packet == 0 else 5
            cost[packet] += factors(p + 1).get(charge_base, 0)
        height_one = None
        height_two = None
        if owner[7] == 1:
            height_one = (gain(labels[0] | {13}), cost[0] + (13 not in labels[0]))
        if owner[79] == 1:
            extra = {157, 313}
            height_two = (
                gain(labels[0] | extra),
                cost[0] + len(extra - labels[0]),
            )
        profiles.add((
            tuple(cap), gain(labels[0]), F(4, 3) * gain(labels[1]),
            tuple(cost), height_one, height_two,
        ))
    return profiles


def cases(prefix_length=6):
    starts = allowed_charge_starts(5, 1_000_000)
    profiles = options(starts[:prefix_length])
    assert len(profiles) == 2835
    print("options", len(profiles), flush=True)
    tail = [NEUTRAL_TAIL]
    for p in starts[prefix_length:]:
        tail.append(tail[-1] * F(p + 1, p - 1))
    assert len(tail) > normalized_power(5, 180)[1]
    result = [[], [], []]
    for w in range(1, 181):
        R, core_span, power = normalized_power(5, w)
        if R <= 1 + F(1, 256):
            continue
        core_lower = 2/R / (1 + F(1, power))
        binary_lower = R / BINARY_NORMALIZATION
        core_upper = 2/R
        survived = [False, False, False]
        for (core_cap, binary_cap), core_floor, binary_floor, (spent_core, spent_binary), s1, s2 in profiles:
            if spent_core > core_span or spent_binary > w:
                continue
            if core_floor >= core_upper or binary_floor >= R:
                continue
            if not could_reach(binary_cap, tail[w-spent_binary], binary_lower):
                continue
            if not could_reach(core_cap, tail[core_span-spent_core], core_lower):
                continue
            survived[0] = True
            for index, restricted in enumerate((s1, s2), 1):
                if restricted is None:
                    continue
                floor, spent = restricted
                if floor < core_upper and spent <= core_span:
                    if could_reach(core_cap, tail[core_span-spent], core_lower):
                        survived[index] = True
            if all(survived):
                break
        for index, possible in enumerate(survived):
            if not possible:
                result[index].append(w)
    return result


if __name__ == "__main__":
    result = cases()
    assert [len(row) for row in result] == [74, 127, 82]
    for mode, excluded in zip(("any", "core-height-1", "core-height-2"), result):
        print(mode, len(excluded), excluded, flush=True)
    R, _, _ = normalized_power(5, 146)
    assert 1 + F(1, 2**12) < R < F(4, 3)
    for height, root, path in [
        (1, 13, (13, 7)),
        (2, 313, (313, 157, 79)),
        (3, 17, (17,)),
        (4, 2593, (2593, 1297, 11)),
        (5, 641, (641,)),
        (6, 769, (769, 11)),
        (7, 257, (257,)),
    ]:
        assert pow(5, 2**height, root) == root-1
        assert all(all(p%d for d in range(2, isqrt(p)+1)) for p in path)
        assert all((parent+1)%child==0 for parent,child in zip(path,path[1:]))
        if height >= 3:
            assert (path[-1]+1)%3==0
    print("q5 near-one lane and seven inherited core paths verified")
