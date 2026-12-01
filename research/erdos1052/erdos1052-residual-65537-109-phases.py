"""Screen higher exponent phases at the narrow 109 branch of transfer 65537."""

from fractions import Fraction
from math import ceil, floor, isqrt, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 65537
PREFIX = (3, 5, 7, 13, 109, 157, 138577)
CASES = (
    (5, 1409, 2_260_095_086, 30_217),
    (9, 70657, 2_258_799_816, 3),
    (12, 4513793, 2_258_799_816, 3),
    (15, 3604481, 2_259_192_592, 9_238),
    (17, 786433, 2_258_799_826, 3),
)


def abundance(value):
    return Fraction(value + 1, value)


def verify_case(phase, forced, high, count, target, binary, primes_below, shared):
    factor = binary['factor_counts']
    low = ceil(1 / (target - 1))
    assert low == 2_258_799_706
    assert factor(forced) == {forced: 1} and forced < low
    assert pow(TRANSFER, 1 << phase, forced) == forced - 1
    assert pow(TRANSFER, 1 << phase, forced**2) != forced**2 - 1
    known = {*PREFIX, TRANSFER, 11, 79, 6299, forced}
    small_extras = (61, 7321, 3121)
    return_phase = shared['transfer_phase']
    assert all(return_phase(p) != phase for p in (known - {forced}) | set(small_extras))

    spent = (3, 5, 7)
    exponent = 2
    while (forced**exponent < low or forced**exponent % 4 != 1
           or any((forced**exponent + 1) % p == 0 for p in spent)):
        exponent += 1
    minimum_value = forced**exponent
    remainder_lower = TRANSFER**32 // (2 * forced)

    # The known new base uses one optional slot. If 11 or 79 has a
    # phase below four, its compulsory factor occupies a second.
    # Then the rest of the 65537 cyclotomic factor must lie on the
    # sole remaining optional base, forcing a very large component.
    for p in small_extras:
        extra_value = p
        while extra_value < low:
            extra_value *= p
        values = (TRANSFER**32, 11**10, 79**6, 6299**4, minimum_value, extra_value, remainder_lower)
        assert prod(map(abundance, values)) < target

    # All three fixed bases therefore have phases at least four.
    # The cyclotomic quotient can use at most two other bases, so
    # the larger of those components is at least its square root.
    values = (TRANSFER**32, 11**16, 79**16, 6299**16, minimum_value, isqrt(remainder_lower))
    cap = prod(map(abundance, values))
    assert cap < target and high == floor(1 / (target / cap - 1))
    candidates = tuple(shared['candidate_powers'](low, high, primes_below))
    assert len(candidates) == count
    for value, p in candidates:
        if p in known or any((value + 1) % r == 0 for r in spent):
            continue
        outside = factor(value + 1).keys() - known - {2}
        assert len(outside) > 1 or (outside and return_phase(next(iter(outside))) != phase)
    print(f'{PREFIX}: phase {phase} at 65537 excluded after checking {count:,} prime powers.')


def verify():
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    prefix_proof = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    shared = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    source_target = Fraction(1 << 17, TRANSFER)
    assert prefix_proof['NARROW_PREFIX'] == PREFIX
    prefix_proof['verify_short_continuation'](replay, binary, source_target)
    target = source_target / prod(map(abundance, PREFIX))
    for case in CASES:
        verify_case(*case, target, binary, gaps['primes_below'], shared)


if __name__ == '__main__':
    verify()
