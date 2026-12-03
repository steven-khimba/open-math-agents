from fractions import Fraction
from functools import cache
from math import isqrt, prod


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * ((limit - start) // prime + 1)
    return tuple(value for value, prime in enumerate(sieve) if prime)


MAX_DEPTH = 38
TRIAL_PRIMES = primes_through(2 ** (MAX_DEPTH // 2))


@cache
def is_prime(value):
    assert 0 < value < 2 ** MAX_DEPTH
    if value == 1:
        return False
    for prime in TRIAL_PRIMES:
        if prime * prime > value:
            return True
        if value % prime == 0:
            return False
    return True


@cache
def mantissa_intervals(q, exponent, depth, isolated_three):
    assert exponent <= depth <= MAX_DEPTH
    leaf = 2 ** exponent - 1
    intervals = [(leaf - 1, leaf)]
    for position in range(exponent + 1, depth + 1):
        refined = []
        for lower, upper in intervals:
            for ceiling in range(2 * lower + 1, 2 * upper + 1):
                if ceiling % 2:
                    if ceiling == q or (isolated_three and ceiling % 3 != 1):
                        continue
                    if not is_prime(ceiling):
                        continue
                if refined and refined[-1][1] == ceiling - 1:
                    refined[-1] = (refined[-1][0], ceiling)
                else:
                    refined.append((ceiling - 1, ceiling))
        intervals = refined
    return [(Fraction(lower, 2 ** depth), Fraction(upper, 2 ** depth)) for lower, upper in intervals]


def merge(intervals):
    merged = []
    for lower, upper in sorted(intervals):
        if merged and lower <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(upper, merged[-1][1]))
        else:
            merged.append((lower, upper))
    return merged


def interval_counts(q, w, depth, high_cutoff, isolated_three=False):
    assert 4 <= high_cutoff <= depth <= MAX_DEPTH
    assert not isolated_three or q != 3
    q_power = q ** w
    target = Fraction(2 ** (q_power.bit_length() - 1), q_power)
    budget = Fraction(1, 2 ** (high_cutoff - 3))
    upper_target = target / (1 - budget)
    cut_initial = Fraction(3, 4) if isolated_three else Fraction(1)
    intervals = [(cut_initial, cut_initial)]
    possible_k = [
        k for k in range(3 if isolated_three else 2, high_cutoff)
        if 2 ** k - 1 != q and is_prime(2 ** k - 1)
    ]
    first_bounds = {k: 1 - Fraction(1, 2 ** (k - 1)) for k in possible_k}
    remaining_lower_bound = prod(first_bounds.values())
    counts = [len(intervals)]
    for k in possible_k:
        remaining_lower_bound /= first_bounds[k]
        options = [(Fraction(1), Fraction(1))] + mantissa_intervals(q, k, depth, isolated_three)
        intervals = merge(
            (lower * option_lower, upper * option_upper)
            for lower, upper in intervals
            for option_lower, option_upper in options
            if upper * option_upper >= target
            and lower * option_lower * remaining_lower_bound <= upper_target
        )
        counts.append(len(intervals))
        if not intervals:
            break
    return counts


CERTIFIED_ROWS = [
    (3, range(1, 12), 20, 20, False),
    (5, [1, 3, 4], 20, 20, False),
    (5, [2], 38, 36, False),
    (11, [1, 3, 5, 7], 20, 20, False),
    (11, [2, 4, 6], 38, 36, False),
    (17, [31], 20, 20, False),
    (17, [22], 38, 36, False),
    (23, [1, 2, 3, 4, 5, 6, 8], 20, 20, False),
    (23, [7], 38, 36, False),
    (53, [26, 37, 48, 78, 89], 38, 36, False),
    (5, [1, 4], 12, 4, True),
    (5, [2], 12, 10, True),
    (5, [3], 12, 7, True),
    (17, [22], 12, 7, True),
    (17, [31], 12, 10, True),
    (53, [26, 37, 48], 12, 7, True),
    (53, [78], 20, 18, True),
    (53, [82], 30, 22, True),
    (53, [89], 38, 33, True),
]


if __name__ == "__main__":
    total = 0
    for q, charge_lanes, depth, high_cutoff, isolated_three in CERTIFIED_ROWS:
        for w in charge_lanes:
            history = interval_counts(q, w, depth, high_cutoff, isolated_three)
            assert history[-1] == 0, (q, w, depth, high_cutoff, isolated_three, history)
            print(q, w, depth, high_cutoff, int(isolated_three), history)
            total += 1
    print(f"{total} exact interval exclusions verified")
