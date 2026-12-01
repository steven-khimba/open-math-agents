#!/usr/bin/env python3
"""Certify size bounds on repeated rows supplying powers of 641."""


SEED = 641
EXPECTED = (237_169, 33_430_099_921, 11_373_416_453_580_841,
            1_874_898_700_279_093_216_225, 55_823_622_041_966_504_123_939_401)
RESIDUE_FLOORS = (56_844_576_125, 14_983_090_398_057_024_125, 3_946_172_047_898_861_699_519_328_125,
                  1_039_321_964_103_369_225_446_409_864_930_432_125,
                  273_731_132_325_706_323_723_935_180_413_952_466_126_240_125)


def least_odd_root(roots, modulus):
    return min(root if root % 2 else modulus + root for root in roots)


def least_five_mod_eight(roots, modulus):
    return min(root + digit * modulus for root in roots for digit in range(8)
               if (root + digit * modulus) % 8 == 5)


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
        residue_bound = min(least_five_mod_eight(fifths, modulus)**5,
                            least_five_mod_eight((modulus - 1,), modulus)**3,
                            3**SEED)
        assert residue_bound == RESIDUE_FLOORS[copies - 1]
        print(f'{copies} copies require a repeated row of value at least {bound:,}.', flush=True)
        squares, fifths = lift(squares, 2, modulus), lift(fifths, 5, modulus)
        modulus *= SEED
    return EXPECTED


if __name__ == '__main__':
    verify()
