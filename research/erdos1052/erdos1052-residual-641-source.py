"""Exclude a source component of repeated origins with external input 641."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path


SEED = 641
FIRST_POSSIBLE_RETURN = 7691


def abundance(value):
    return Fraction(value + 1, value)


def next_bound(target, width, minimum, mandatory_floors, seed_missing, return_missing):
    if max(len(mandatory_floors), seed_missing + return_missing) > width:
        return minimum - 1

    # One bound reserves every currently required base, the other
    # reserves a distinct row supplying the still-unseen self input.
    # Keep these bounds separate: that row can use a required base.
    def permits(value):
        odds = abundance(value)
        by_base = odds ** (width - len(mandatory_floors)) * prod(
            abundance(max(floor, value)) for floor in mandatory_floors
        )
        return_floors = ((SEED**2,) if seed_missing else ()) + (
            (FIRST_POSSIBLE_RETURN,) if return_missing else ()
        )
        by_return = odds ** (width - len(return_floors)) * prod(
            abundance(max(floor, value)) for floor in return_floors
        )
        return min(by_base, by_return) >= target

    lo = minimum
    hi = int(width * target / (target - 1)) + 1
    if hi <= lo or not permits(lo):
        return minimum - 1
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if permits(mid):
            lo = mid
        else:
            hi = mid
    return lo


def enumerate_source(cost, output, factor, twos):
    output_factors = factor(output)
    found = []
    visited = 0

    def visit(target, width, last, picked, occupied, supplied, outgoing, has_return):
        nonlocal visited
        visited += 1
        if target == 1:
            if width == 0 and supplied == occupied and outgoing == output_factors and has_return:
                found.append(picked)
            return
        if target < 1 or width <= 0:
            return

        mandatory = {
            prime: max(2 if prime == SEED else 1, count)
            for prime, count in supplied.items()
            if prime not in occupied
        }
        limit = next_bound(target, width, last + 2,
                           tuple(prime**count for prime, count in mandatory.items()),
                           SEED not in occupied, not has_return)
        if limit <= last:
            return
        if width == 1:
            unique = 1 / (target - 1)
            candidates = (unique.numerator,) if unique.denominator == 1 else ()
        elif len(mandatory) == width:
            candidates = []
            for prime, count in mandatory.items():
                value = prime**count
                while value <= limit:
                    if value > last:
                        candidates.append(value)
                    value *= prime
        else:
            candidates = range(last + 2, limit + 1, 2)

        for value in candidates:
            if not last < value <= limit or value % 2 == 0 or gcd(value, output) > 1:
                continue
            dyadic = twos(value + 1)
            if dyadic > width:
                continue
            bases = factor(value)
            if len(bases) != 1:
                continue
            ((prime, exponent),) = bases.items()
            if prime in occupied or (prime == SEED and exponent < 2):
                continue
            rest = target / abundance(value)
            if rest < 1 or ((rest == 1) != (dyadic == width)):
                continue
            successors = factor((value + 1) >> dyadic)
            local = supplied.copy()
            exterior = outgoing.copy()
            for recipient, count in successors.items():
                (exterior if recipient in output_factors else local)[recipient] += count
            used = occupied | {prime: exponent}
            if any(count > output_factors[recipient] for recipient, count in exterior.items()):
                continue
            if any(local[recipient] > count for recipient, count in used.items()):
                continue
            visit(rest, width - dyadic, value, (*picked, value), used, local, exterior,
                  has_return or SEED in successors)

    visit(Fraction((1 << cost) * output, SEED), cost, 1, (), {}, Counter({SEED: 1}),
          Counter(), False)
    return found, visited


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor = cache(binary['factor_counts'])
    assert factor((1 << 32) + 1) == {SEED: 1, 6_700_417: 1}
    assert FIRST_POSSIBLE_RETURN == 2 * SEED * 6 - 1
    assert all(len(factor(2 * SEED * step - 1)) > 1 for step in range(1, 6))

    counts = []
    for cost in range(1, 11):
        cases = visited = 0
        for output in range(1, SEED, 2):
            if not SEED < (1 << cost) * output < 2 * SEED:
                continue
            found, count = enumerate_source(cost, output, factor, binary['twos'])
            assert not found, (cost, output, found)
            cases += 1
            visited += count
        counts.append((cases, visited))
        if cases:
            print(f'Cost {cost}: {cases} output products, {visited:,} states, no components.')
    assert counts == [(160, 160), (80, 80), (40, 40), (20, 57), (10, 95), (5, 1204),
                      (2, 108), (2, 262), (0, 0), (1, 433)]


if __name__ == '__main__':
    verify()
