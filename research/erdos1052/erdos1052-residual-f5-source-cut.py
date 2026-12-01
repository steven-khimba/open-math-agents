"""Bound the direct 641 outflow of a separate source at 6700417."""

from collections import Counter
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path


SMALL_SEED = 641
LARGE_SEED = 6_700_417
FIRST_SMALL_SUPPLIER = 7_691
FIRST_LARGE_SUPPLIER = 160_810_007


def abundance(value):
    return Fraction(value + 1, value)


def candidate_limit(target, width, minimum, mandatory_floors, origin_missing,
                    return_missing, outflow_missing):
    if len(mandatory_floors) > width:
        return minimum - 1

    origin = (LARGE_SEED**2,) if origin_missing else ()
    option = origin + ((FIRST_LARGE_SUPPLIER,) if return_missing else ())
    option += (FIRST_SMALL_SUPPLIER,) if outflow_missing else ()
    options = [option]
    if return_missing and outflow_missing:
        # A single physical row can supply both seeds.
        options.append(origin + (2 * SMALL_SEED * LARGE_SEED - 1,))
    options = [option for option in options if len(option) <= width]
    if not options:
        return minimum - 1

    def permits(value):
        def upper(floors):
            return abundance(value)**(width - len(floors)) * prod(
                abundance(max(floor, value)) for floor in floors
            )

        return upper(mandatory_floors) >= target and any(upper(option) >= target for option in options)

    lo = minimum
    hi = int(width * target / (target - 1)) + 1
    if lo >= hi or not permits(lo):
        return minimum - 1
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if permits(middle):
            lo = middle
        else:
            hi = middle
    return lo


def exclude_source(cost, output, factor, twos):
    outside = factor(output)
    visited = 0

    def visit(target, width, last, picked, occupied, supplied, outgoing):
        nonlocal visited
        visited += 1
        if target == 1:
            # A fully balanced candidate would contradict the certificate.
            assert width != 0 or supplied != occupied or outgoing != outside, picked
            return
        if target < 1 or width <= 0:
            return
        mandatory = {
            p: max(e, 2 if p == LARGE_SEED else 1)
            for p, e in supplied.items()
            if p not in occupied
        }
        limit = candidate_limit(target, width, last + 2, tuple(p**e for p, e in mandatory.items()),
                                LARGE_SEED not in occupied, supplied[LARGE_SEED] == 1,
                                outgoing[SMALL_SEED] == 0)
        if limit <= last:
            return
        if width == 1:
            unique = 1 / (target - 1)
            candidates = (unique.numerator,) if unique.denominator == 1 else ()
        elif len(mandatory) == width:
            candidates = []
            for prime, exponent in mandatory.items():
                value = prime**exponent
                while value <= limit:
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
            if prime in occupied or (prime == LARGE_SEED and exponent < 2):
                continue
            rest = target / abundance(value)
            if rest < 1 or ((rest == 1) != (dyadic == width)):
                continue
            local = supplied.copy()
            exterior = outgoing.copy()
            for recipient, count in factor((value + 1) >> dyadic).items():
                (exterior if recipient in outside else local)[recipient] += count
            used = occupied | {prime: exponent}
            if any(count > outside[recipient] for recipient, count in exterior.items()):
                continue
            if any(local[recipient] > count for recipient, count in used.items()):
                continue
            visit(rest, width - dyadic, value, (*picked, value), used, local, exterior)

    visit(Fraction((1 << cost) * output, LARGE_SEED), cost, 1, (), {}, Counter({LARGE_SEED: 1}),
          Counter())
    return visited


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    binary = run_path(str(Path(__file__).with_name('erdos1052-small-binary-transfer.py')))
    factor = binary['factor_counts']
    assert factor((1 << 32) + 1) == {SMALL_SEED: 1, LARGE_SEED: 1}
    for seed, first in ((SMALL_SEED, FIRST_SMALL_SUPPLIER), (LARGE_SEED, FIRST_LARGE_SUPPLIER)):
        assert (first + 1) % (2 * seed) == 0
        assert all(len(factor(value)) > 1 for value in range(2 * seed - 1, first, 2 * seed))

    results = []
    for cost in range(1, 5):
        outputs = [output for output in range(SMALL_SEED, LARGE_SEED, 2 * SMALL_SEED)
                   if LARGE_SEED < (1 << cost) * output < 2 * LARGE_SEED]
        states = sum(exclude_source(cost, output, factor, binary['twos']) for output in outputs)
        results.append((len(outputs), states))
        print(f'Cost {cost}: {len(outputs):,} output products, {states:,} states, no components.')
    assert results == [(2614, 2614), (1306, 1306), (654, 654), (326, 885)]

    # A squared output forces cost at most five; the only additional
    # target above has cost five and output exactly 641 squared.
    assert SMALL_SEED**3 > LARGE_SEED and (1 << 6) * SMALL_SEED**2 > 2 * LARGE_SEED
    squared_outputs = [output for output in range(SMALL_SEED**2, LARGE_SEED, 2 * SMALL_SEED**2)
                       if LARGE_SEED < (1 << 5) * output < 2 * LARGE_SEED]
    assert squared_outputs == [SMALL_SEED**2]
    states = exclude_source(5, SMALL_SEED**2, factor, binary['twos'])
    assert states == 2
    print('Cost 5 and output 641 squared: two states, no components.')


if __name__ == '__main__':
    verify()
