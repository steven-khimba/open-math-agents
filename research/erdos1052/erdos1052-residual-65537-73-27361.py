"""Restrict the residual prefix (3, 5, 7, 13, 73, 541, 27361)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541, 27361)
TRANSFER = 65537


def verify_prefix_floors():
    """Return exponent floors and the required number of optional repeats."""
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    q_certificate = run_path(str(directory / 'erdos1052-residual-65537.py'))
    q_certificate['verify_odd_exponent']()
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    factor_counts = binary['factor_counts']
    smooth_choices = replay['smooth_choices']

    def abundance(value):
        return Fraction(value + 1, value)

    def odd_successors(value):
        return Counter({p: e for p, e in factor_counts(value + 1).items() if p != 2})

    supplied = Counter({TRANSFER: 1})
    for value in PREFIX:
        assert factor_counts(value) == {value: 1}
        supplied.update(odd_successors(value))
    assert supplied == {TRANSFER: 1, 3: 1, 7: 1, 37: 1, 271: 1, 13681: 1}
    available_return = set(PREFIX) - supplied.keys()
    assert available_return == {5, 13, 73, 541, 27361}
    assert 17 - sum(binary['twos'](value + 1) for value in PREFIX) == 7
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == 1 and target.denominator % 3 == 2

    # Every remaining component is 1 modulo 3 and not -1 modulo 7,
    # because both 3 and 7 are already saturated. The number of
    # components is therefore odd. Four compulsory bases leave one
    # or three optional slots, with all costs one in the latter case.
    low = ceil(1 / (target - 1))
    assert low == 181_472_427
    mandatory = {37, 271, TRANSFER, 13681}
    known = mandatory | set(PREFIX)
    assert 37**5 < low <= 37**6 and 271**3 < low <= 271**4
    assert 13681 < low <= 13681**2 and pow(13681, 3, 7) == 6
    # An odd exponent at 271 costs four and would leave room for
    # at most four total components.
    assert binary['twos'](271 + 1) == 4

    def cap(required):
        return prod(abundance(p**e) for p, e in required.items())

    def support(required, returns):
        return [(p, None) for p in required] + [(p, 1) for p in returns]

    def eligible(value):
        return gcd(value * (value + 1), 21) == 1 and value % 3 == 1

    def candidate_atoms(required, remaining, returns, cost=1):
        low = ceil(1 / (remaining - 1))
        lower_target = remaining / cap(required)
        assert lower_target > 1
        high = floor(1 / (lower_target - 1))
        options = {
            value for value in smooth_choices(support(required, returns), low, high, cost)
            if eligible(value) and len(factor_counts(value)) == 1
        }
        return options

    def extra_factors(value, present):
        return odd_successors(value).keys() - present

    # If 13681² occurs, raise the minima and fill all but one slot
    # with compulsory bases. A remaining component must then be
    # at least 5,961,761,847.
    assert odd_successors(13681**2) == {13: 1, 17: 1, 423461: 1}
    remaining = target / abundance(13681**2)
    assert ceil(1 / (remaining - 1)) == 5_961_761_847
    assert max(37**6, 271**4, TRANSFER**2) < ceil(1 / (remaining - 1))
    present = known | {17, 423461}
    for base, exponent in ((37, 7), (271, 6), (17, 8), (423461, 2)):
        assert len(extra_factors(base**exponent, present)) > 1
    assert pow(17, 10, 25) == 24
    assert not candidate_atoms(
        {37: 8, 271: 8, TRANSFER: 4, 17: 12, 423461: 3},
        remaining, (available_return - {13}) | {13681},
    )

    # The 2-adic exponent phases 1 and 2 at 65537 each add two
    # compulsory bases. The phase determines divisibility by the
    # displayed small successor regardless of the odd multiplier.
    assert odd_successors(TRANSFER**2) == {5: 1, 8681: 1, 49477: 1}
    present = known | {8681, 49477}
    for base, exponents in ((37, range(6, 10)), (271, (4,)), (49477, (2,))):
        for exponent in exponents:
            assert len(extra_factors(base**exponent, present)) > 1
    assert 8681 % 3 == 2 and 8681**2 < low
    assert not candidate_atoms(
        {37: 10, 271: 6, TRANSFER: 2, 13681: 4, 8681: 4, 49477: 3},
        target, available_return - {5},
    )

    auxiliary = 149389981207781
    large = 542584411746660593
    assert factor_counts(auxiliary - 1) == {2: 2, 5: 1, 83: 1, 70621: 1, 1274323: 1}
    assert pow(10, auxiliary - 1, auxiliary) == 1
    assert all(gcd(pow(10, (auxiliary - 1) // p, auxiliary) - 1, auxiliary) == 1
               for p in (2, 5, 83, 70621, 1274323))
    assert (large - 1) % auxiliary == 0 and auxiliary > isqrt(large)
    assert pow(2, large - 1, large) == 1
    assert gcd(pow(2, (large - 1) // auxiliary, large) - 1, large) == 1
    assert TRANSFER**4 + 1 == 2 * 17 * large
    present = known | {17, large}
    for base, exponent in ((37, 6), (37, 7), (271, 4), (17, 8)):
        assert len(extra_factors(base**exponent, present)) > 1
    assert 17 % 3 == 2 and 17**6 < low and pow(17, 10, 25) == 24
    assert not candidate_atoms(
        {37: 8, 271: 6, TRANSFER: 4, 13681: 4, 17: 12, large: 1},
        target, available_return,
    )

    # Now 65537 has exponent divisible by eight. The lowest power
    # of 271 names every optional base, and even the relaxed maximum
    # is below target. Use the resulting floor at 271 in the 37 cases.
    assert odd_successors(271**4) == {241: 1, 2609: 1, 4289: 1}
    assert 241**3 < low and 2609**2 < low and 4289**2 < low
    assert 2609 % 3 == 4289 % 3 == 2
    assert cap({37: 6, 271: 4, TRANSFER: 8, 13681: 4, 241: 4, 2609: 4, 4289: 4}) < target

    assert odd_successors(37**6) == {5: 1, 13: 1, 137: 1, 144061: 1}
    present = known | {137, 144061}
    assert len(extra_factors(137**4, present)) > 1 and len(extra_factors(144061**2, present)) > 1
    assert 137 % 3 == 2 and 137**2 < low
    assert not candidate_atoms(
        {37: 6, 271: 6, TRANSFER: 8, 13681: 4, 137: 6, 144061: 3},
        target, available_return - {5, 13},
    )

    assert odd_successors(37**7) == {19: 1, 2498207293: 1}
    present = known | {19, 2498207293}
    assert len(extra_factors(19**8, present)) > 1
    assert 19**6 < low and binary['twos'](19 + 1) > 1
    required = {271: 6, TRANSFER: 8, 13681: 4, 19: 10, 2498207293: 1}
    assert candidate_atoms(required | {37: 7}, target, available_return) == {185683237}
    smaller_target = target / abundance(37**7) / abundance(185683237)
    assert 2498207293 < ceil(1 / (smaller_target - 1))
    assert cap(required | {2498207293: 2}) < smaller_target

    assert odd_successors(37**8) == {17: 1, 103308219233: 1}
    present = known | {17, 103308219233}
    assert len(extra_factors(17**8, present)) > 1
    assert not candidate_atoms(
        {37: 8, 271: 6, TRANSFER: 8, 13681: 4, 17: 12, 103308219233: 1},
        target, available_return,
    )
    assert len(extra_factors(37**9, known)) > 3 and pow(37, 10, 25) == 24

    # Each of the next two 2-adic phases sends to at least five
    # fresh bases, one per pairwise coprime divisor. Only three
    # optional components are available.
    for exponent, factors in (
        (8, (257, 311537, 70569649, 73870129, 407692659264049)),
        (16, (4365089, 58689313, 38899171806337, 731762088686190817,
              7941317009635833532183463618657)),
    ):
        assert 2 * prod(factors) == TRANSFER**exponent + 1
        for index, value in enumerate(factors):
            assert value > 1 and gcd(value, prod(known)) == 1
            assert gcd(value, prod(factors[:index])) == 1

    floors = {37: 11, 271: 6, TRANSFER: 32, 13681: 4}
    assert not candidate_atoms(floors, target, available_return, cost=3)

    # In the three-optional phase, if all are simple, the odd part
    # of each successor uses only known or earlier simple primes.
    def simple_candidates(support, low, high):
        return (value for value in set(smooth_choices(support, low, high, 1))
                if eligible(value) and factor_counts(value) == {value: 1})

    initial_support = support(floors, available_return)
    cap_known = cap(floors)
    counts = [0, 0]
    for first in simple_candidates(initial_support, low, floor(3 * target / (target - cap_known))):
        counts[0] += 1
        after_first = target / abundance(first)
        if after_first <= 1:
            continue
        assert after_first > cap_known
        for second in simple_candidates(
            initial_support + [(first, 1)],
            max(first + 2, ceil(1 / (after_first - 1))),
            floor(2 * after_first / (after_first - cap_known)),
        ):
            counts[1] += 1
            after_second = after_first / abundance(second)
            if after_second <= 1:
                continue
            assert after_second > cap_known
            assert not tuple(simple_candidates(
                initial_support + [(first, 1), (second, 1)],
                max(second + 2, ceil(1 / (after_second - 1))),
                floor(1 / (after_second / cap_known - 1)),
            ))
    assert counts == [2, 2]

    # Every prime divisor of 65537^e + 1 other than two has an
    # order of exact 2-part 2^(v2(e)+1), divisible by 64 here.
    # No known base can receive it, including 65537 itself.
    # The entire odd part therefore divides the product of the
    # three optional atoms, forcing at least one above 65537^10.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30
    cap_with_large = cap_known * abundance(TRANSFER**10)
    first_optional_cap = floor(2 * target / (target - cap_with_large))
    assert first_optional_cap == 362_945_023
    print(f'{PREFIX}: floors {floors}, three optional cost-one atoms including a repeat.')
    print(f'One optional atom exceeds {TRANSFER}^10, and the least is at most {first_optional_cap}.')
    return floors, 1


if __name__ == '__main__':
    verify_prefix_floors()
