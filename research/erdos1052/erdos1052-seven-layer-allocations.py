"""Check dyadic scale and abundance constraints for small powers-of-seven transfers."""

from fractions import Fraction
from functools import cache
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


CAP = Fraction(591, 500)
CENTRES = {'positive': Fraction(4, 5), 'negative': Fraction(5, 4),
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
        return (['positive'] * (half - 1) + ['negative'] * half
                + ['positive_at_three'] * half + ['negative_at_three'] * (half - 1))
    half = 1 << (distinct - 1)
    return ['positive'] * (half - 1) + ['negative'] * half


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
        choices = [(h, scale, lower) for h in range(1, exponent + 1)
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


def primitive_two(prime):
    if any(prime % d == 0 for d in range(2, isqrt(prime) + 1)):
        return False
    order = prime - 1
    # A proper divisor of prime - 1 cannot be greater than half of it.
    return all(pow(2, d, prime) != 1 for d in range(1, order // 2 + 1) if order % d == 0)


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
    assert prime_only == [12, 38]
    assert mixed == [16, 27, 32, 37, 42, 43, 48, 53, 58, 63, 68, 69, 74, 79]

    for exponent in prime_only:
        bits, mantissa = binary_scale(exponent)
        assert Fraction(8, 5) < mantissa < Fraction(9453, 5000)
        assert split_returns(exponent) == [(0, exponent, -1, bits + 1)]

    source = Path(__file__).with_name('erdos1052-uncapped-terminal-tail.py')
    by_support = run_path(str(source))['verifier']()
    bits, _ = binary_scale(12)
    low_centre = Fraction(5 * 7**12, 1 << (bits + 2))
    assert by_support((7,))(low_centre * (1 - SPLIT_ERROR), low_centre / (1 - SPLIT_ERROR),
                            omit_three=True) == 1233

    lower = 26
    for cutoff, expected in ((28, 180), (182, 1664044143054192900), (10000, None)):
        assert cutoff <= lower + 2 and cutoff < 2**27 - 1
        lower = lcm(*(p - 1 for p in range(3, cutoff + 1, 2) if primitive_two(p)))
        if expected is not None:
            assert lower == expected
    assert lower > 10**524
    print('Transfer 7**12 excluded. At 7**38 the pure half forces m > 10**524.', flush=True)


if __name__ == '__main__':
    verify()
