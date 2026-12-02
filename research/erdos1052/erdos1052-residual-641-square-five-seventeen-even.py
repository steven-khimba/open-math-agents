#!/usr/bin/env python3
"""Verify relaxed full-component even phases after a singleton 641-squared source."""

from functools import cache
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-five-seventeen-source.py'))
Q = SOURCE['CENTER']
HEIGHT = 3609
VALUE_LIMIT = Q**(HEIGHT + 1)
SUPPLY_FLOOR = 3 * 10**17
FACTOR = SOURCE['FACTOR']
ODD_PRIMES = tuple(r for r in range(11, HEIGHT // 4 + 1, 2) if FACTOR(r) == {r: 1})


@cache
def return_cap(prime):
    order = Q - 1
    for divisor in FACTOR(order):
        while order % divisor == 0 and pow(prime, order // divisor, Q) == 1:
            order //= divisor
    if order % 2:
        return 0
    exponent = order // 2
    if (prime.bit_length() - 1) * exponent >= VALUE_LIMIT.bit_length() or prime**exponent >= VALUE_LIMIT:
        return 0
    copies = 0
    modulus = Q
    while pow(prime, exponent, modulus) == modulus - 1:
        copies += 1
        modulus *= Q
    # Every permitted exponent is below Q, so LTE gives this same
    # valuation at any other exponent that returns a factor of Q.
    return copies


def verify_phase(dyadic, baseline, baseline_return):
    assert Q**5 > 2**88 and 89**Q > VALUE_LIMIT
    assert pow(Q, dyadic, baseline) == baseline - 1

    @cache
    def layer_prime(prime):
        for divisor in ODD_PRIMES:
            exponent = dyadic * divisor
            if exponent > HEIGHT:
                break
            if (prime - 1) % (2 * exponent) == 0 and pow(Q, exponent, prime) == prime - 1:
                if pow(Q, dyadic, prime) == prime - 1:
                    continue
                floor_bits = (88 * (exponent - dyadic) // 5 - (2 * divisor).bit_length()) // 12
                floor = max(SUPPLY_FLOOR, 1 << floor_bits)
                modulus = prime
                while modulus < floor:
                    modulus *= prime
                if pow(Q, exponent, modulus) == modulus - 1:
                    return divisor
        return None

    def return_floor(anonymous, incoming, width):
        if anonymous is None:
            return 0
        missing = dyadic * layer_prime(anonymous) - baseline_return - return_cap(anonymous) - incoming[Q]
        if missing <= 0:
            return 0
        if width == 0:
            return SOURCE['FIRST_RETURN']
        copies = (missing + width - 1) // width
        modular_floor = (SOURCE['FIRST_RETURN'] if copies == 1 else 10**21 if copies == 2 else 10**31)
        return max(modular_floor, 2 * Q**copies - 1)

    return SOURCE['SOURCE']['ORDERED']['branch'](
        SOURCE['FIXED'], {3: 6}, FACTOR, SOURCE['THIRTEEN']['first_exponent'],
        relaxed_row=(Q, 11 * dyadic), additional_relaxed_rows={baseline: 2},
        anonymous_row=(SUPPLY_FLOOR, 8), anonymous_minimum_prime=89,
        visible_parity=True, anonymous_prime_filter=lambda p: layer_prime(p) is not None,
        required_visible_floor=return_floor,
    )


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    SOURCE['verify_large_recipients']()
    SOURCE['verify_large_odd_divisor_floor']()
    SOURCE['verify_direct_odd_layer_supply']()
    SOURCE['verify_baseline_return_bounds']()
    SOURCE['verify_first_return']()
    SOURCE['verify_return_floors']()
    print(verify_phase(4, (Q**4 + 1) // 2, 1), flush=True)


if __name__ == '__main__':
    verify()
