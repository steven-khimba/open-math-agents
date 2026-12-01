"""Exclude a repeated first optional component at the 73,541,27361 residual."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


def verify_first_optional_simple():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    bounds = run_path(str(directory / 'erdos1052-residual-65537-73-27361.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    prime_search = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    factor_counts = binary['factor_counts']
    smooth_choices = replay['smooth_choices']
    prefix = bounds['PREFIX']
    transfer = bounds['TRANSFER']
    floors, minimum_optional_repeats = bounds['verify_prefix_floors']()
    assert minimum_optional_repeats == 1

    def abundance(value):
        return Fraction(value + 1, value)

    def eligible(value):
        return value % 12 == 1 and gcd(value * (value + 1), 7) == 1

    target = Fraction(131072, transfer) / prod(map(abundance, prefix))
    # One optional base receiving the 65537 successor is 1 mod 64
    # and has a power greater than 65537^10. Account for it here.
    maximum_mandatory = prod(abundance(p**e) for p, e in floors.items()) * abundance(transfer**10)
    low = ceil(1 / (target - 1))
    high = floor(2 * target / (target - maximum_mandatory))
    assert (low, high) == (181_472_427, 362_945_023)
    known = set(prefix) | floors.keys()
    returns = [(p, 1) for p in (5, 13, 73, 541, 27361)]
    counts = Counter()

    for p in prime_search['primes_below'](isqrt(high) + 1):
        if p in known:
            continue
        w = p**2
        while w < low:
            w *= p
        while w <= high:
            first = w
            w *= p
            if not eligible(first):
                continue
            counts['first repeated'] += 1
            new_bases = factor_counts(first + 1).keys() - known - {2}
            if len(new_bases) > 2:
                continue
            counts['fits support'] += 1

            relative = target / abundance(first)
            if relative <= 1:
                continue
            assert relative > maximum_mandatory
            low_second = max(first + 2, ceil(1 / (relative - 1)))
            high_second = floor(1 / (relative / maximum_mandatory - 1))
            if high_second < low_second:
                continue
            assert new_bases

            # If the other non-huge optional component has a base
            # named by the first, enumerate all powers of that base.
            for base in new_bases:
                if any(other % 64 != 1 for other in new_bases - {base}):
                    continue
                value = base
                while value < low_second:
                    value *= base
                while value <= high_second:
                    assert not eligible(value), (first, value)
                    value *= base

            # Otherwise every new base must be the designated huge
            # supplier, so the middle successor uses the fixed support.
            if len(new_bases) == 1:
                [large_base] = new_bases
                if large_base % 64 == 1:
                    counts['forced huge base'] += 1
                    support = [(q, None) for q in floors.keys() | {p, large_base}] + returns
                    assert not any(
                        eligible(value) and len(factor_counts(value)) == 1
                        for value in smooth_choices(support, low_second, high_second, 1)
                    ), first

    assert counts == {'first repeated': 573, 'fits support': 475, 'forced huge base': 9}
    print(f'{prefix}: the first optional atom must be simple (573 repeated candidates).')

    # If its successor names no new base, the first prime is smooth
    # over the known support and the middle component lies in a tight
    # interval. Any new base then has to be the huge receiver.
    support = [(p, None) for p in floors] + returns
    simple_with_known_successor = {
        w for w in smooth_choices(support, low, high, 1)
        if eligible(w) and factor_counts(w) == {w: 1}
    }
    assert simple_with_known_successor == {278267677}
    [first] = simple_with_known_successor
    relative = target / abundance(first)
    low_second = max(first + 2, ceil(1 / (relative - 1)))
    high_second = floor(1 / (relative / maximum_mandatory - 1))
    assert (low_second, high_second) == (521_698_230, 521_698_925)
    tested = 0
    for middle in range(low_second, high_second + 1):
        if not eligible(middle) or len(factor_counts(middle)) != 1:
            continue
        tested += 1
        new_bases = factor_counts(middle + 1).keys() - known - {2, first}
        assert len(new_bases) > 1 or any(p % 64 != 1 for p in new_bases)
    assert tested == 8
    print('The first optional prime must also name a new repeated base.')


if __name__ == '__main__':
    verify_first_optional_simple()
