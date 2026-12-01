"""Verify the finite data for exponent layers on 5 in the pair (13, 29)."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
PAIR = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-twentynine.py'))
FACTOR = PAIR['FACTOR']


def order(base, prime):
    return next(e for e in range(1, prime) if pow(base, e, prime) == 1)


def verify_saturated_internal_slots():
    abundance = PAIR['ABUNDANCE']
    for seed, power, floor, slots in ((641, 2, 4, 4), (205_441, 1, 2, 3)):
        rows = slots + 3
        input_product = seed**power * 5**4 * 61
        extra = abundance(seed**floor) * abundance(5**32) * abundance(500_000_001**2)**slots
        intervals = [(abundance(61**exponent), extra * abundance(61**exponent))
                     for exponent in range(2, 9)]
        intervals.append((Fraction(1), extra * abundance(61**9)))
        for lower, upper in intervals:
            assert (lower * input_product) // 2**rows == (upper * input_product) // 2**rows


def verify_exponent_horizons():
    target = Fraction(15_695_167_488, 15_664_838_125)
    stages = ((15_664_838_125, target, {5: 246, 6: 497, 7: 1003, 14: 132_512}),
              (7_832_438_125, target / PAIR['ABUNDANCE'](641**2), {5: 239, 6: 484, 13: 64_284}))
    for input_product, bound, expected in stages:
        for width, exponent in expected.items():
            denominator = input_product
            for rows in range(width, 1, -1):
                denominator *= (rows * bound.numerator * denominator) // bound.denominator
            assert 5**exponent <= denominator < 5**(exponent + 1)

    positions = ((15_664_838_125, target, 6, {2: 249}),
                 (15_664_838_125, target, 7, {3: 251, 2: 501}),
                 (7_832_438_125, target / PAIR['ABUNDANCE'](641**2), 6, {2: 242}))
    for input_product, bound, width, expected in positions:
        denominator = input_product
        for rows in range(width, 1, -1):
            limit = (rows * bound.numerator * denominator) // bound.denominator - 1
            if rows in expected:
                exponent = expected[rows]
                assert 5**exponent <= limit < 5**(exponent + 1)
            denominator *= limit + 1

    # In the surviving large-prime phases the row on 5 sends to a
    # fixed base. Restrict the initial source output to its odd multiples.
    stages_with_output = ((15_664_838_125, target, 6, 3, 83, 227, 453),
                          (15_664_838_125, target, 7, 3, 659, 437, 874),
                          (15_664_838_125, target, 7, 13, 2963, 422, 844),
                          (7_832_438_125, target / PAIR['ABUNDANCE'](641**2), 6, 3, 83, 220, 440))
    for source_input, bound, width, recipient, gap, penultimate, last in stages_with_output:
        multiple = source_input // (2**width * recipient) + 1
        multiple += int(multiple % 2 == 0)
        assert 2**width * recipient * multiple - source_input == gap
        denominator = source_input * (width * bound.numerator * source_input // (gap * bound.denominator))
        for rows in range(width - 1, 1, -1):
            limit = (rows * bound.numerator * denominator) // bound.denominator - 1
            if rows == 2:
                assert 5**penultimate <= limit < 5**(penultimate + 1)
            denominator *= limit + 1
        assert 5**last <= denominator < 5**(last + 1)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    assert tuple(order(5, prime) for prime in (3, 7, 11, 13, 29, 61, 641, 205_441)) == (
        2, 6, 5, 4, 14, 30, 64, 4_280,
    )
    assert (5**3 + 1) % (2 * 3**2) == 0
    assert all(max(FACTOR(prime - 1)) < 257 for prime in (61, 641, 205_441))

    successors = []
    for phase in range(5):
        successors.append(FACTOR((5**(2**phase) + 1) // 2))
    arguments = (641, 75_068_993, 241_931_001_601)
    assert prod(arguments) == (5**32 + 1) // 2
    assert all(FACTOR(prime) == {prime: 1} for prime in arguments)
    successors.append({prime: 1 for prime in arguments})
    counts = tuple(map(len, successors))
    assert counts == (1, 1, 1, 2, 2, 3)

    exterior = (2, 1, 0, 0, 0, 0)
    before = tuple(i + o - c + 1 for i, o, c in zip((11, 11, 11, 11, 11, 12), exterior, counts, strict=True))
    after = tuple(i + o - c + 1 for i, o, c in zip((10, 10, 11, 10, 10), exterior[:5], counts[:5], strict=True))
    assert before == (13, 12, 11, 10, 10, 10)
    assert after == (12, 11, 11, 9, 9)
    assert max(*before, *after, 11) < 16
    assert 641 in successors[5]

    block_floor = Fraction(5**256, 2 * 257)
    fixed_output = 3 * 7 * 11**2 * 13 * 29
    source_output_bound = 2**(14 - 5) * fixed_output
    assert source_output_bound < 500_000_000
    assert block_floor > (10**16)**11
    assert block_floor > source_output_bound * (10**41)**4
    assert block_floor > source_output_bound * (10**55)**3
    assert (253 + 3) // 4 == 64 and (253 + 2) // 3 == 85
    verify_saturated_internal_slots()
    verify_exponent_horizons()
    print('The odd part of the exponent on 5 has at most 13 divisors.')
    print('An odd prime divisor at least 257 forces a recipient of value at least 10^16.')
    print('The exponent on 5 is at most 1,003 in a proper source and at most 132,512 overall.')


if __name__ == '__main__':
    verify()
