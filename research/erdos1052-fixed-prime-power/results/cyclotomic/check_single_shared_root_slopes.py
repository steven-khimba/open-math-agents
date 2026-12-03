"""Exclude width-one commensurate slopes with one unmatched shared root."""

from check_commensurate_prime_rays import (
    branching_components,
    lift_components,
    ratio_graph,
)


CHARGE_CAPS = {5: 8, 11: 8, 17: 8, 19: 8, 47: 7, 53: 7}


def slopes(prime, cap):
    # Either orientation of the charge difference, followed by inversion
    # to put the normalized odd ratio above one.
    pairs = {(prime, 1)}
    for charge in range(1, cap + 1):
        power = 3**charge
        pairs.add((prime * power, 1))
        pairs.add((max(prime, power), min(prime, power)))
    return sorted(pairs)


def closing_prime(numerator, denominator):
    branches = list(branching_components(*ratio_graph(numerator, denominator, ())))
    if not branches:
        return 3
    modulus = 6
    for prime in (5, 7, 11):
        branches = lift_components(numerator, denominator, branches, modulus, prime)
        if not branches:
            return prime
        modulus *= prime
    raise AssertionError((numerator, denominator, [len(c) for c in branches]))


if __name__ == "__main__":
    print("shared root  charge-difference cap  slopes closed  highest sieve used")
    count = 0
    for prime, cap in CHARGE_CAPS.items():
        values = slopes(prime, cap)
        closing_primes = [closing_prime(a, b) for a, b in values]
        print(prime, cap, len(values), max(closing_primes))
        count += len(values)
    print("normalized slopes closed:", count)
