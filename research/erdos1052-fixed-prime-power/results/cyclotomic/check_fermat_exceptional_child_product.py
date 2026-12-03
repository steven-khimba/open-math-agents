"""Lower bounds on the product of exceptional children of charged Fermat roots."""

from functools import cache

from check_fermat_terminal_star import PROFILES, possible_prime


@cache
def possible_mersenne_exponents(precision):
    return [
        k for k in range(3, precision, 2)
        if possible_prime(k) and possible_prime(2**k - 1)
    ]


def smallest_cofactor(precision, core):
    modulus = 2**precision
    exponents = [
        k for k in possible_mersenne_exponents(precision) if 2**k - 1 not in core
    ]

    inverses = [1]
    for k in exponents:
        factor = pow(1 - 2**k, -1, modulus)
        inverses += [product * factor % modulus for product in inverses]

    modulus_inv = pow(modulus, -1, 3)
    minimum = 3 * modulus
    for inverse in inverses:
        for residue in (inverse, modulus - inverse):
            lifts = -residue * modulus_inv % 3
            cofactor = residue + lifts * modulus
            minimum = min(minimum, cofactor)
    return exponents, minimum


if __name__ == "__main__":
    expected = {256: 240, 512: 445, 1024: 521, 2048: 1279, 4096: 2203}
    for precision, lower_bound in expected.items():
        for exponent, (_, core) in PROFILES.items():
            exponents, minimum = smallest_cofactor(precision, core)
            assert minimum % 3 == 0
            assert minimum.bit_length() - 1 == lower_bound
            print(f"precision {precision}, core {exponent}, "
                  f"eligible {exponents}, floor log2 minimum {minimum.bit_length() - 1}",
                  flush=True)
