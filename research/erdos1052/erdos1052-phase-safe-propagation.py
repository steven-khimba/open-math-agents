"""Replay exponent-floor false overshoots using exact small factorizations."""

from collections import Counter
from math import gcd, prod


def factor(value):
    factors = Counter()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] += 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        factors[value] += 1
    return factors


def v2(value):
    return (value & -value).bit_length() - 1


def incoming(seed, rows):
    needs = seed.copy()
    for prime, exponent in rows.items():
        for recipient, multiplicity in factor(prime**exponent + 1).items():
            if recipient != 2:
                needs[recipient] += multiplicity
    return needs


def replay_floors(seed, actual, budget, include_seed_each_round):
    floors = seed.copy()
    first_false_floor = None
    for round_number in range(10):
        cost = sum(v2(p**e + 1) for p, e in floors.items())
        broken = sorted((p, e) for p, e in floors.items() if e > actual[p])
        if broken and first_false_floor is None:
            first_false_floor = (round_number, broken)
        if cost > budget:
            return first_false_floor, (round_number, cost)
        base = seed if include_seed_each_round else Counter()
        floors |= incoming(base, floors)
    raise AssertionError("Expected the documented false overshoot")


def main():
    wall = 146361946186458562560000
    actual = factor(wall)
    assert prod(p**e for p, e in actual.items()) == wall
    assert prod(p**e + 1 for p, e in actual.items()) == 2 * wall
    a = actual.pop(2)
    budget = a + 1
    seed = factor(2**a + 1)
    assert seed == Counter({5: 1, 13: 1, 37: 1, 109: 1})
    assert incoming(seed, actual) == actual
    assert sum(v2(p**e + 1) for p, e in actual.items()) == budget == 19

    first_false_floor, overshoot = replay_floors(seed, actual, budget, True)
    assert first_false_floor == (2, [(13, 2)])
    assert overshoot == (6, 20)
    assert replay_floors(seed, actual, budget, False)[1] == (8, 21)
    print("The seed-floor cascade falsely rejects Wall's number in both variants.")

    for p in (3, 5, 7, 37):
        for lower in range(1, 60):
            offsets = (0, 1, 4, 7)
            domains = [[lower + k for k in offsets]]
            domains += [[2**t * (2 * (lower + k) + 1) for k in offsets] for t in range(4)]
            for domain in domains:
                expected = p**gcd(*domain) + 1 if len({v2(e) for e in domain}) == 1 else 2
                assert gcd(*(p**e + 1 for e in domain)) == expected

    # This replay is given the phases of the known solution as extra input.
    phases = {p: v2(e) for p, e in actual.items()}
    forced = seed.copy()
    while True:
        rows = {p: 2**phases[p] for p in forced}
        updated = forced | incoming(seed, rows)
        assert all(e <= actual[p] for p, e in updated.items())
        if updated == forced:
            break
        forced = updated
    assert forced == actual
    print("With the known phases as input, the guaranteed-factor replay recovers Wall's rows.")


if __name__ == "__main__":
    main()
