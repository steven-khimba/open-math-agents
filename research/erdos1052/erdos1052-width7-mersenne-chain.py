"""Exact final sieve for the Mersenne chain after the real logarithm bounds."""

from math import isqrt


BITS = 192
EXPONENT_BOUND = 1 << 120
INDICES = (3, 5, 7, 13, 17, 19, 31)
COMPOSITE_WITNESSES = {11: 23, 23: 47, 29: 233, 37: 223, 41: 13367, 43: 431}
EXPECTED_LIFTS = (33, 20, 15, 8, 7, 6, 4)


def prime_by_trial_division(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def odd_exponent_residue(p, index, residue):
    """Solve p**e = residue (mod 2**BITS) for odd e, or return None."""
    modulus = 1 << BITS
    target = residue * pow(p, -1, modulus) % modulus
    if target % (1 << (index + 1)) != 1:
        return None

    # v2(p²−1) = index+1. Therefore (p²)^(2^bit) flips the next bit.
    exponent = 0
    base = p * p
    for bit in range(BITS - index - 1):
        next_modulus = 1 << (index + 2 + bit)
        if pow(base, exponent, next_modulus) != target % next_modulus:
            exponent += 1 << bit
        assert pow(base, exponent, next_modulus) == target % next_modulus
    return 2 * exponent + 1


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimisation')
    assert set(INDICES) | COMPOSITE_WITNESSES.keys() == {
        j for j in range(3, 44) if prime_by_trial_division(j)
    }
    for j, divisor in COMPOSITE_WITNESSES.items():
        assert 1 < divisor < (1 << j) - 1 and pow(2, j, divisor) == 1

    for j, expected in zip(INDICES, EXPECTED_LIFTS, strict=True):
        p = (1 << j) - 1
        # First case: j+c >= BITS. Its power of two vanishes.
        residues = [-p - 2]
        # Second case: j+c < BITS <= j+c+z. Only the smaller power survives.
        residues.extend(-p - 2 - (1 << (j + c)) for c in range(1, BITS - j, 2 * j))
        assert len(residues) == expected
        for residue in residues:
            e = odd_exponent_residue(p, j, residue)
            assert e is None or e < 3 or e >= EXPONENT_BOUND, (j, residue, e)
            assert 1 << (BITS - j) > EXPONENT_BOUND

        # Third case: j+c+z < BITS. The equality forces e < BITS.
        for e in range(3, BITS, 2):
            numerator = p**e + p + 2
            shift = (numerator & -numerator).bit_length() - 1
            r_plus_one = (numerator >> shift) + 1
            if shift > j and r_plus_one.bit_count() == 1:
                z = r_plus_one.bit_length() - 1
                assert shift + z >= BITS, (j, e, shift - j, z)
        print(f'd={j}: {len(residues)} lifts and {(BITS - 2) // 2} small exponents checked')


if __name__ == '__main__':
    verify()
