"""Exact replay for the odd repeated bridge into q=225503."""

from sympy import isprime, n_order


def valuation(number, prime):
    value = 0
    while number % prime == 0:
        number //= prime
        value += 1
    return value


def replay():
    q = 225503
    p = 13
    exponent = 823
    saturated = (3, 5, 29, 271, 16493, 17, 2749, 11, 521)

    assert isprime(q) and isprime(p)
    assert q - 1 == 2 * 137 * 823
    assert isprime(137) and isprime(823)
    assert n_order(p, q) == 2 * exponent
    assert pow(p, exponent, q) == q - 1
    assert pow(p, exponent, q**2) != q**2 - 1
    assert valuation(p**exponent + 1, q) == 1
    assert valuation(p**exponent + 1, 2) == 1
    assert p % 3 == 1 and exponent % 2 == 1
    assert all(pow(p, exponent, base) != base - 1 for base in saturated)
    assert n_order(2, p) == 12
    for binary_exponent in (8, 16, 24, 6120):
        assert binary_exponent % 8 == 0
        assert pow(2, binary_exponent, p) != p - 1

    cofactor = (p**exponent + 1) // (2 * q)
    assert cofactor.bit_length() == 3027

    print(
        "odd bridge: 13^823 pays q=225503 exactly once, cost one, "
        "and avoids every saturated reciprocal-block base"
    )


if __name__ == "__main__":
    replay()
