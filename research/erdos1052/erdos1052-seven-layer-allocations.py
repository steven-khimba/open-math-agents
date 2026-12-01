"""Check dyadic scale and abundance constraints for small powers-of-seven transfers."""

from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


CAP = Fraction(591, 500)
CENTRES = {'positive': Fraction(4, 5), 'negative': Fraction(5, 4), 'prime_index': Fraction(5, 4),
           'positive_at_three': Fraction(13, 16), 'negative_at_three': Fraction(16, 13),
           'nonsquarefree': Fraction(1)}
TAIL = Fraction(1, 15 * 4**51)
SPLIT_ERROR = Fraction(1, 1 << 24)


def binary_scale(exponent):
    value = 7**exponent
    bits = value.bit_length()
    return bits, Fraction(value, 1 << (bits - 1))


def multiplicities(budget, prefix=(), divisor_count=1):
    if prefix:
        yield prefix
    largest = prefix[-1] if prefix else budget
    distinct = len(prefix) + 1
    for exponent in range(1, largest + 1):
        count = divisor_count * (exponent + 1)
        minimum = 5 * count + 2 * 2**distinct - 8 - 5 * min(2, 2**distinct - 1)
        if minimum > budget:
            break
        yield from multiplicities(budget, (*prefix, exponent), count)


@cache
def layer_options(exponent, centre, error, shifts):
    bits, mantissa = binary_scale(exponent)
    options = []
    for shift in shifts:
        nominal = mantissa * centre * Fraction(2)**shift
        lower = max(Fraction(1), nominal * (1 - error))
        if nominal / (1 - error) >= 1 and lower < CAP:
            options.append((bits - 1 - shift, lower))
    return options


def squarefree_layers(distinct, has_three):
    if has_three:
        half = 1 << (distinct - 2)
        return (['positive'] * (half - 1) + ['negative'] * (half - distinct + 1)
                + ['prime_index'] * (distinct - 1)
                + ['positive_at_three'] * half + ['negative_at_three'] * (half - 1))
    half = 1 << (distinct - 1)
    return ['positive'] * (half - 1) + ['negative'] * (half - distinct) + ['prime_index'] * distinct


def possible_allocation(exponent, profile, has_three):
    bits, mantissa = binary_scale(exponent)
    upper = min(CAP, Fraction(5, 8) * mantissa)
    if upper <= 1:
        return False
    distinct = len(profile)
    if has_three and 1 not in profile:
        return False
    if has_three and distinct == 1:
        return exponent == 1

    kinds = squarefree_layers(distinct, has_three)
    kinds += ['nonsquarefree'] * (prod(a + 1 for a in profile) - 2**distinct)
    states = {(1, 3, 0): Fraction(14, 13)} if has_three else {(0, 0, 0): Fraction(1)}
    for kind in kinds:
        successors = {}
        minimum = 6 if kind == 'prime_index' else 1
        choices = [(h, scale, lower) for h in range(minimum, exponent + 1)
                   if not (has_three and kind == 'negative' and h == 1)
                   for scale, lower in layer_options(h, CENTRES[kind], TAIL, (-1, 0, 1))
                   if lower < upper]
        for (used, scale, cheap), weight in states.items():
            for h, layer_scale, lower in choices:
                needs_thirteen = int(kind == 'negative' and h == 1)
                if used + h > exponent or scale + layer_scale > bits or cheap + needs_thirteen > 1:
                    continue
                key = (used + h, scale + layer_scale, cheap + needs_thirteen)
                new_weight = weight * lower
                if new_weight < successors.get(key, upper):
                    successors[key] = new_weight
        states = successors
        if not states:
            return False
    return any(used == exponent and scale == bits for used, scale, _ in states)


def split_returns(exponent):
    bits, mantissa = binary_scale(exponent)
    upper = min(CAP, Fraction(5, 8) * mantissa)
    candidates = []
    for high in range(exponent + 1):
        low = exponent - high
        for b1, a1 in layer_options(high, Fraction(1, 2), SPLIT_ERROR, (-2, -1, 0, 1, 2)):
            for b2, a2 in layer_options(low, Fraction(5, 2), SPLIT_ERROR, (-2, -1, 0, 1, 2)):
                if b1 + b2 == bits and a1 * a2 < upper:
                    candidates.append((high, low, b1, b2))
    return candidates


def verify_pure_half_obstruction():
    assert {pow(2, i, 11) for i in range(10)} == set(range(1, 11))
    assert 2**10 % 11 == 1 and 2**10 - 1 > 11
    denominator = (1, -1, 1)
    quotient = (1, 1, 0, -1, -1, -1, 0, 1, 1)
    assert [sum(a * b for j, a in enumerate(denominator) for k, b in enumerate(quotient)
                if j + k == i) for i in range(11)] == [1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1]
    # The pure plus half falls in the global pure-forest gap for primes >=73.
    assert Fraction(2, 1 << 36) + Fraction(1, 1 << 72) < Fraction(1, 20_000_000_000)
    # If simple 5 is present, its abundance already rules out the plus half at primes >=7.
    assert Fraction(6, 5) * Fraction(256, 145) > 2
    assert Fraction(5, 4) * (1 - SPLIT_ERROR) > CAP
    # The small even B exceptional chains contain composite rows too.
    assert 2**(2 + 1) - 1 == 7 and (2 * 2**2 - 2) * 2**2 + 1 == 25
    assert (2 * 2**6 - 2) * 2 + 1 == 11 * 23
    assert 2**(8 + 1) - 1 == 7 * 73


def verify_single_return_half():
    lower = Fraction(35, 32) * (1 - SPLIT_ERROR)
    upper = Fraction(35, 32) / (1 - SPLIT_ERROR)
    assert Fraction(543, 500) < lower
    assert Fraction(14, 13) * Fraction(32, 31) > upper
    assert Fraction(112, 103) * Fraction(128, 127) > upper
    assert 2 * 103 - 1 == 5 * 41 and 8 * 103 - 1 == 823
    assert pow(2, 51, 103) == 1
    assert pow(2, 6, 13) == 12 and pow(2, 4, 13) != 1 and pow(2, 12, 13) == 1
    assert 2 * 127 - 1 == 11 * 23 and 8 * 127 - 1 == 5 * 203
    assert 2 * 13 * 127 - 1 == 3301 and 32 * 127 - 1 >= 3301
    assert 2 * 13 - 1 == 5**2 and 32 * 13 - 1 == 5 * 83
    assert 128 * 13 - 1 == 1663
    assert 37 + 1 == 2 * 19 and 19 + 1 == 4 * 5 and 43 + 1 == 4 * 11 and 11 + 1 == 4 * 3
    assert [p for p in range(31, 67, 6) if all(p % q for q in range(2, isqrt(p) + 1))] == [31, 37, 43, 61]
    assert 2 * 13 * 31 - 1 == 5 * 161 and 2 * 13 * 61 - 1 == 5 * 317
    assert 2 * 13 * 67 - 1 >= 1663 and 8 * 13 * 31 - 1 >= 1663
    assert 2**9 - 1 == 7 * 73 and 2**11 - 1 == 23 * 89
    assert Fraction(112, 103) * Fraction(824, 822) * Fraction(3072, 3071) < lower
    assert (Fraction(14, 13) * Fraction(1664, 1662) * Fraction(128, 127)
            * Fraction(3302, 3300) * Fraction(3072, 3071)) < lower


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    assert max(CENTRES.values()) * 2 / (4 * (1 - TAIL)) < 1
    assert min(CENTRES.values()) * 4 * (1 - TAIL) > CAP
    assert Fraction(5, 2) * 2 / (8 * (1 - SPLIT_ERROR)) < 1
    assert Fraction(1, 2) * 8 * (1 - SPLIT_ERROR) > CAP
    alpha = Fraction(1, 1 << 26)
    assert alpha + alpha**2 / 2 < SPLIT_ERROR
    prime_only = []
    mixed = []
    for exponent in range(2, 81):
        surviving = [shape for shape in multiplicities(exponent)
                     if any(possible_allocation(exponent, shape, has_three) for has_three in (False, True))]
        if surviving == [(1,)]:
            prime_only.append(exponent)
        if any(len(shape) > 1 for shape in surviving):
            mixed.append(exponent)
    assert prime_only == [6, 12, 38]
    assert mixed == [16, 27, 32, 37, 42, 43, 48, 53, 58, 63, 68, 69, 74, 79]

    for exponent in prime_only:
        bits, mantissa = binary_scale(exponent)
        assert Fraction(8, 5) < mantissa < Fraction(9453, 5000)
        expected = [(0, exponent, -1, bits + 1)]
        if exponent == 6:
            expected.append((5, 1, 13, 4))
        assert split_returns(exponent) == expected

    source = Path(__file__).with_name('erdos1052-uncapped-terminal-tail.py')
    by_support = run_path(str(source))['verifier']()
    bits, _ = binary_scale(12)
    low_centre = Fraction(5 * 7**12, 1 << (bits + 2))
    assert by_support((7,))(low_centre * (1 - SPLIT_ERROR), low_centre / (1 - SPLIT_ERROR),
                            omit_three=True) == 1233
    assert by_support((7,), (13,))(Fraction(543, 500), Fraction(3, 2), omit_three=True) == 1194
    verify_pure_half_obstruction()
    verify_single_return_half()
    print('Transfers 7**6, 7**12 and 7**38 excluded without a terminal cap.', flush=True)


if __name__ == '__main__':
    verify()
