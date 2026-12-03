from fractions import Fraction
from functools import cache
from math import factorial, isqrt, prod

from check_isolated_three_charge_cap import allowed_charge_starts


NEUTRAL_CAP = Fraction(4, 3) * Fraction(56, 45) * Fraction(224, 213) * Fraction(112, 111)
NEUTRAL_CAP /= 1 - Fraction(8, 3 * (2**13 - 2))
SMALL_SIEVE = (5, 7, 11, 13, 17, 19, 23, 29, 31)
CUTOFF = 100_000


def is_prime(value):
    return value > 1 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def order_of_two(q):
    return next(order for order in range(1, q) if pow(2, order, q) == 1)


@cache
def charged_path_cap(q, p, depth):
    generic = Fraction(p + 1, p - 1)
    if depth == 0:
        return generic
    continuation = 1 + Fraction(2, 14 * p - 2)
    for multiplier in (2, 8):
        supplier = multiplier * p - 1
        if supplier == q or (supplier + 1) % q == 0:
            continue
        if all(supplier % divisor for divisor in range(2, min(101, isqrt(supplier)) + 1)):
            continuation = max(continuation, charged_path_cap(q, supplier, depth - 1))
    return min(generic, Fraction(p + 1, p) * continuation)


def positive_pool_cap(q):
    count = 180 + (q**180).bit_length() - 1
    first = 2 * q - 1 if q % 3 == 1 else 4 * q - 1
    step = 6 * q
    label = first + step * ((CUTOFF - first) // step + 1)
    early = [charged_path_cap(q, p, 6) for p in allowed_charge_starts(q, CUTOFF)]
    tail = []
    while len(tail) < count:
        if all(label % divisor or label == divisor for divisor in SMALL_SIEVE):
            tail.append(Fraction(label + 1, label - 1))
        label += step
    return NEUTRAL_CAP * prod(sorted(early + tail, reverse=True)[:count])


def full_gain_lower(q):
    return 2 / ((1 + Fraction(1, 256)) * (1 + Fraction(1, q**2)))


if __name__ == '__main__':
    exceptional_small = [q for q in range(7, 73) if q % 3 == 2 and is_prime(q) and order_of_two(q) % 8 == 0]
    exceptional_middle = [q for q in range(73, 500) if q % 3 == 2 and is_prime(q) and order_of_two(q) % 8 == 0]
    assert exceptional_small == [17]
    assert exceptional_middle == [257, 353, 401, 449]

    assert Fraction(8, 7)**4 < 2 / ((1 + Fraction(1, 16)) * (1 + Fraction(1, 17**2)))
    assert Fraction(4, 3) * Fraction(6, 5) * Fraction(170, 169) < Fraction(8, 7)**4
    assert positive_pool_cap(17) * Fraction(16, 15) < full_gain_lower(17)
    assert 17**2 + 1 == 2 * 5 * 29
    print('q=17: a=4 excluded; for remaining witnesses the internal supplier is 5 or 11.')

    # A supplier r=11 either has parent 43 or has parent at least 307.
    # After 43, the next label is at least 601, since 85 and 343 are composite.
    internal_eleven = max(Fraction(12, 11) * Fraction(308, 306),
                          Fraction(12, 11) * Fraction(44, 43) * Fraction(602, 600))
    assert internal_eleven == Fraction(28, 25)
    assert Fraction(28, 25) > Fraction(16, 15)
    for q in exceptional_middle:
        assert positive_pool_cap(q) * internal_eleven < full_gain_lower(q)
        print(q, 'internal supplier must be 5')

    # The integral bound at q=500 uses log(11500) < 10.
    assert sum(Fraction(10**j, factorial(j)) for j in range(22)) > 11_500
    assert Fraction(1, 1500) < Fraction(55, 12 * 499)
    assert NEUTRAL_CAP * internal_eleven / (1 - Fraction(55, 12 * 499)) < full_gain_lower(500)
    print('q >= 500: integral bound forces the internal supplier to be 5.')
