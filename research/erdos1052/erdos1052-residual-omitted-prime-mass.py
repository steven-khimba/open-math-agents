"""Check the finite constants in the residual bound with omitted Fermat factors."""

from fractions import Fraction
from math import isqrt, prod


def prime(value):
    return value == 2 or (value > 2 and value % 2 == 1 and
                          all(value % d for d in range(3, isqrt(value) + 1, 2)))


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    fermat_factors = {1: (5,), 2: (17,), 3: (257,), 4: (65537,), 5: (641, 6700417)}
    for level, factors in fermat_factors.items():
        assert prod(factors) == (1 << (1 << level)) + 1
        assert all(prime(q) for q in factors)
    early = tuple(q for factors in fermat_factors.values() for q in factors if q % 3 == 2)
    assert early == (5, 17, 257, 65537, 641)

    first_level = 6
    fermat_tail = Fraction(first_level + 5, 1 << (first_level + 3))
    assert fermat_tail == Fraction(11, 512)
    fermat_cap = prod(Fraction(q + 1, q) for q in early) / (1 - fermat_tail)
    assert fermat_cap == Fraction(200087694360576, 153254454675955) < Fraction(200, 153)

    # Optional Fermat factors are accounted for separately. Among the mandatory
    # bases, 3, 5 and 17 can be omitted from this upper bound on square factors.
    last = 101
    mandatory_small = tuple(q for q in range(7, last + 1, 2) if q != 17 and prime(q))
    first_odd_tail = last + 2
    square_tail = Fraction(1, first_odd_tail**2) + Fraction(1, 2 * first_odd_tail)
    square_cap = prod(Fraction(q*q + 1, q*q) for q in mandatory_small) / (1 - square_tail)
    assert fermat_cap * square_cap < Fraction(40, 29)
    assert Fraction(153, 100) * Fraction(6, 5) == Fraction(459, 250)
    assert Fraction(29, 20) * Fraction(6, 5) == Fraction(87, 50)

    # An effective block of 26 transfers with multiplier 7^j, 0 <= j <= 25.
    powers = [7**j for j in range(26)]
    assert powers[-1] < 2**71
    mantissas = sorted(Fraction(t, 1 << (t.bit_length()-1)) for t in powers)
    gap = max(right / left for left, right in zip(mantissas, [*mantissas[1:], 2]))
    assert gap == Fraction(576460752303423488, 558545864083284007) < Fraction(21, 20)
    tail_reciprocals = Fraction(2 * 9, 576) + Fraction(3, 1 << 9)
    assert tail_reciprocals == Fraction(19, 512)
    assert fermat_cap * square_cap / (1 - tail_reciprocals) < Fraction(10, 7)
    print('Fermat omission caps and effective mantissa interval verified.')


if __name__ == '__main__':
    verify()
