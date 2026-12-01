#!/usr/bin/env python3
"""Certify size bounds on repeated rows supplying powers of 641."""


SEED = 641
EXPECTED = (237_169, 33_430_099_921, 11_373_416_453_580_841,
            1_874_898_700_279_093_216_225, 55_823_622_041_966_504_123_939_401)


def least_odd_root(roots, modulus):
    return min(root if root % 2 else modulus + root for root in roots)


def lift(roots, exponent, modulus):
    lifted_modulus = SEED * modulus
    candidates = (root + digit * modulus for root in roots for digit in range(SEED))
    return tuple(value for value in candidates if pow(value, exponent, lifted_modulus) == lifted_modulus - 1)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    assert all(SEED % d for d in range(2, 26))
    assert SEED - 1 == 2**7 * 5
    squares, fifths = (tuple(root for root in range(SEED) if pow(root, e, SEED) == SEED - 1)
                       for e in (2, 5))
    modulus = SEED
    for copies, bound in enumerate(EXPECTED, 1):
        assert len(squares) == 2 and len(fifths) == 5
        assert least_odd_root(squares, modulus)**2 == bound
        # When 5 divides the exponent, use the fifth roots. When 641
        # divides it, even the smallest possible odd base gives 3^641.
        assert least_odd_root(fifths, modulus)**5 >= bound
        assert 3**SEED >= bound
        # Any other odd exponent is invertible modulo phi(modulus).
        # Its base is thus -1 modulo modulus and is at least 2*modulus-1.
        assert (2 * modulus - 1)**3 >= bound
        print(f'{copies} copies require a repeated row of value at least {bound:,}.', flush=True)
        squares, fifths = lift(squares, 2, modulus), lift(fifths, 5, modulus)
        modulus *= SEED
    return EXPECTED


if __name__ == '__main__':
    verify()
