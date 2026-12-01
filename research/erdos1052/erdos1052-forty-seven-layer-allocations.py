"""Verify powers-of-47 exclusions from split cyclotomic abundance gaps."""

from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
from runpy import run_path


SUPPORT = (47,)
TAIL = Fraction(1, 15 * 4**51)
SPLIT_ERROR = Fraction(1, 1 << 24)
HIGH_HALF = Fraction(1, 2)
LOW_HALF = Fraction(5, 2)
CENTRES = {'positive': Fraction(4, 5), 'negative': Fraction(5, 4), 'nonsquarefree': Fraction(1)}
NARROW_GAPS = (
    (20, 110, HIGH_HALF, 8), (4, 21, HIGH_HALF, 8), (13, 71, HIGH_HALF, 8),
    (22, 121, HIGH_HALF, 5), (31, 171, HIGH_HALF, 1),
    (7, 40, LOW_HALF, 56), (16, 90, LOW_HALF, 33),
)
EXPECTED = (7, 16, 25, 27, 34, 36, 45, 54, 63, 72, 81, 90, 99, 108, 117, 126, 135, 144)


def interval(exponent, scale, centre, error):
    nominal = 47**exponent * Fraction(2)**(-scale) * centre
    return nominal * (1 - error), nominal / (1 - error)


def in_gap(lower, upper, gaps):
    return any(left <= lower and upper <= right for left, right in gaps)


def gap_options(gaps):
    @cache
    def ordinary(exponent, centre, error, shifts):
        base_scale = (47**exponent).bit_length() - 1
        options = []
        for shift in shifts:
            scale = base_scale - shift
            lower, upper = interval(exponent, scale, centre, error)
            if upper >= 1 and lower < Fraction(16, 13) and not in_gap(lower, upper, gaps):
                options.append((scale, max(Fraction(1), lower)))
        return options

    @cache
    def split(exponent):
        options = {}
        for left in range(1, exponent):
            for b1, a1 in ordinary(left, HIGH_HALF, SPLIT_ERROR, (-2, -1, 0, 1, 2)):
                for b2, a2 in ordinary(exponent - left, LOW_HALF, SPLIT_ERROR, (-2, -1, 0, 1, 2)):
                    scale = b1 + b2
                    lower, upper = interval(exponent, scale, CENTRES['negative'], TAIL)
                    if not in_gap(lower, upper, gaps):
                        options[scale] = min(options.get(scale, Fraction(16, 13)), a1 * a2)
        return tuple(sorted(options.items()))

    return ordinary, split


def multiplicities(budget, prefix=(), divisor_count=1):
    if prefix:
        yield prefix
    for exponent in range(1, (prefix[-1] if prefix else budget) + 1):
        count = divisor_count * (exponent + 1)
        if count + len(prefix) > budget:
            break
        yield from multiplicities(budget, (*prefix, exponent), count)


def possible_profile(exponent, full_scale, upper, profile, allowed):
    distinct = len(profile)
    half = 1 << (distinct - 1)
    counts = {'prime': distinct, 'negative': half - distinct, 'positive': half - 1,
              'nonsquarefree': prod(e + 1 for e in profile) - 2**distinct}
    used = [(kind, count) for kind, count in counts.items() if count]
    if any(not allowed[kind] for kind, _ in used):
        return False
    if sum(count * min(h for h, _, _ in allowed[kind]) for kind, count in used) > exponent:
        return False
    if prod(min(a for _, _, a in allowed[kind])**count for kind, count in used) >= upper:
        return False

    states = {(0, 0): Fraction(1)}
    for kind, count in used:
        for _ in range(count):
            successors = {}
            for (already, scale), abundance in states.items():
                for h, b, weight in allowed[kind]:
                    if already + h > exponent or scale + b > full_scale:
                        continue
                    key = (already + h, scale + b)
                    product = abundance * weight
                    if product < successors.get(key, upper):
                        successors[key] = product
            states = successors
            if not states:
                return False
    return (exponent, full_scale) in states


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    source = Path(__file__).with_name('erdos1052-uncapped-terminal-tail.py')
    check = run_path(str(source))['verifier']()(SUPPORT)
    assert check(Fraction(1321, 1000), Fraction(3, 2), omit_three=True) == 40
    assert Fraction(4, 3) * Fraction(1321, 1000) * Fraction(129, 128) < Fraction(9, 5)
    assert Fraction(4, 3) * Fraction(1321, 1000) * Fraction(130, 129) * Fraction(2**64 + 1, 2**64) < Fraction(9, 5)
    assert Fraction(5, 4) * (1 - SPLIT_ERROR) > Fraction(16, 13)
    assert 2 * CENTRES['positive'] * (1 - TAIL) > Fraction(16, 13)
    assert max(CENTRES.values()) * 2 / (4 * (1 - TAIL)) < 1
    assert min(CENTRES.values()) * 4 * (1 - TAIL) > Fraction(16, 13)
    assert LOW_HALF * 2 / (8 * (1 - SPLIT_ERROR)) < 1
    assert HIGH_HALF * 8 * (1 - SPLIT_ERROR) > Fraction(16, 13)

    broad = (Fraction(1066, 1000), Fraction(1141, 1000))
    assert check(*broad, omit_three=True) == 8
    gaps = [broad]
    for exponent, scale, centre, expected in NARROW_GAPS:
        bounds = interval(exponent, scale, centre, SPLIT_ERROR)
        assert check(*bounds, omit_three=True) == expected, (exponent, scale, centre)
        gaps.append(bounds)

    ordinary, split = gap_options(tuple(gaps))
    checked = []
    for exponent in range(1, 145):
        transfer = 47**exponent
        full_scale = transfer.bit_length()
        mantissa = Fraction(transfer, 1 << (full_scale - 1))
        if not Fraction(9, 5) <= mantissa < Fraction(128, 65):
            continue
        assert transfer > 65
        upper = Fraction(5, 8) * mantissa
        allowed = {kind: [(h, b, a) for h in range(1, exponent + 1)
                          for b, a in ordinary(h, centre, TAIL, (-1, 0, 1)) if a < upper]
                   for kind, centre in CENTRES.items()}
        allowed['prime'] = [(h, b, a) for h in range(2, exponent + 1) for b, a in split(h) if a < upper]
        assert not any(possible_profile(exponent, full_scale, upper, profile, allowed)
                       for profile in multiplicities(exponent)), exponent
        checked.append(exponent)

    assert tuple(checked) == EXPECTED
    print(f'Excluded {len(checked)} powers of 47 without a terminal cap: {checked}.', flush=True)


if __name__ == '__main__':
    verify()
