"""Exclude a repeated first optional component at the 109,157,138577 residual."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


def verify_first_optional_simple():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    residual = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    phases = run_path(str(directory / 'erdos1052-residual-65537-109-phases.py'))
    phases['verify']()

    q, prefix = residual['TRANSFER'], residual['NARROW_PREFIX']
    factor, abundance = binary['factor_counts'], residual['abundance']
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    available_returns = set(prefix) - {3, 5, 7}
    received = Counter({q: 1})
    for value in prefix:
        received.update(factor(value + 1))
    assert all(received[p] == 1 for p in (3, 5, 7))
    assert all(received[p] == 0 for p in available_returns)

    # Earlier phase exclusions leave the 65537 exponent divisible by 128,
    # and phase at least four at 6299. Every odd factor of the successor
    # of 65537 is 1 mod 256 and lies outside all known bases. Their powers
    # fill at most three optional slots, so one component exceeds q^40.
    initial_floors = {q: 128, 11: 10, 79: 6, 6299: 16}
    known = set(prefix) | initial_floors.keys()
    assert all((p - 1) % 256 for p in known - {q})
    assert (q**128 + 1) // 2 > (q**40)**3
    huge = q**40

    for p, exponent, new in (
        (11, 10, (61, 212601841)),
        (11, 12, (7321, 10657, 20113)),
        (11, 14, (29, 61, 1933, 55527473)),
        (11, 16, (51329, 447600088289)),
        (79, 6, (3121, 3169, 12289)),
        (79, 10, (1601, 3121, 152641, 6207041)),
    ):
        assert factor(p**exponent + 1).keys() == {2, *new}
        assert set(new).isdisjoint(known)
        small = tuple(base for base in new if (base - 1) % 256)
        if len(new) > 3 or len(small) > 2:
            continue
        assert len(small) == 2  # The huge recipient uses the remaining slot.
        minima = []
        for base in small:
            value = base
            while value < low:
                value *= base
            minima.append(value)
        fixed = {**initial_floors, p: exponent}
        maximum = prod(abundance(base**e) for base, e in fixed.items())
        assert maximum * abundance(huge) * prod(map(abundance, minima)) < target

    # Odd exponents at 11 and 79 would oversupply 3 and 5, respectively.
    # The earlier phase check already excludes exponents 8 and 12 at 79.
    assert 11 % 3 == 2 and 79 % 5 == 4
    floors = {q: 128, 11: 18, 79: 14, 6299: 16}
    maximum = abundance(huge) * prod(abundance(p**e) for p, e in floors.items())
    high = floor(2 * target / (target - maximum))
    assert (low, high) == (2_258_799_706, 4_517_599_413)

    tried, fits = check_repeated_first(target, floors, huge, available_returns)
    assert (tried, fits) == (901, 660)
    print(f'{prefix}: the first optional atom must be simple ({tried} repeated candidates).')
    return floors, huge


def check_repeated_first(target, floors, huge, available_returns, *, spent=(3, 5, 7)):
    directory = Path(__file__).resolve().parent
    factor = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))['factor_counts']
    smooth_choices = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))['smooth_choices']
    primes_below = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))['primes_below']

    def abundance(value):
        return Fraction(value + 1, value)

    maximum = abundance(huge) * prod(abundance(p**e) for p, e in floors.items())
    low = ceil(1 / (target - 1))
    high = floor(2 * target / (target - maximum))
    known = floors.keys() | available_returns | set(spent)
    modulus = prod(p for p in spent if p != 3)

    def allowed(value):
        return value % 12 == 1 and gcd(value * (value + 1), modulus) == 1

    def compatible_middle(value, first_base, outgoing):
        if not allowed(value):
            return False
        bases = factor(value)
        if len(bases) != 1 or not bases.keys().isdisjoint(known | {first_base}):
            return False
        successor = factor(value + 1)
        if any(outgoing.get(p, 0) + successor.get(p, 0) > 1 for p in available_returns):
            return False
        outside = (outgoing.keys() | successor.keys()) - known - {first_base, 2} - bases.keys()
        return len(outside) <= 1 and all(p % 256 == 1 for p in outside)

    tried = 0
    fits = 0
    for base in primes_below(isqrt(high) + 1):
        if base in known:
            continue
        power = base**2
        while power < low:
            power *= base
        while power <= high:
            first, power = power, power * base
            if not allowed(first):
                continue
            tried += 1
            outgoing = factor(first + 1)
            new = outgoing.keys() - known - {2}
            if len(new) > 2 or any(outgoing.get(p, 0) > 1 for p in available_returns):
                continue

            relative = target / abundance(first)
            if relative <= 1:
                continue
            assert relative > maximum
            lower = max(first + 2, ceil(1 / (relative - 1)))
            upper = floor(1 / (relative / maximum - 1))
            if upper < lower:
                continue
            fits += 1

            if not new:
                candidates = range(lower + ((1 - lower) % 12), upper + 1, 12)
                assert not any(compatible_middle(w, base, outgoing) for w in candidates)
                continue

            # If the first component names the middle base, its powers
            # form a finite list and the other named base must be huge.
            for middle in new:
                if any(p % 256 != 1 for p in new - {middle}):
                    continue
                value = middle
                while value < lower:
                    value *= middle
                while value <= upper:
                    assert not compatible_middle(value, base, outgoing)
                    value *= middle

            if len(new) == 1:
                [large] = new
                if large % 256 == 1:
                    # Otherwise the first component names only the
                    # huge receiver. The middle successor is smooth.
                    support = [(p, None) for p in floors.keys() | {base, large}]
                    support.extend((p, 1 - outgoing.get(p, 0)) for p in available_returns)
                    candidates = smooth_choices(sorted(support), lower, upper, 1)
                    assert not any(compatible_middle(w, base, outgoing) for w in candidates)

    return tried, fits


if __name__ == '__main__':
    verify_first_optional_simple()
