"""Check residual parity caps and the finite 2-adic row ratios."""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


def prime(value):
    return value == 2 or (value > 2 and value % 2 == 1 and
                          all(value % d for d in range(3, isqrt(value) + 1, 2)))


def square_product_cap(primes, first_tail, step):
    tail = Fraction(1, first_tail**2) + Fraction(1, step * first_tail)
    return prod(Fraction(q*q + 1, q*q) for q in primes) / (1 - tail)


def verify_caps():
    primes = tuple(q for q in range(5, 102, 2) if prime(q))
    all_cap = square_product_cap(primes, 103, 2)
    congruence_cap = square_product_cap((q for q in primes if q % 3 == 2), 107, 6)
    assert all_cap < Fraction(100, 91)
    assert congruence_cap < Fraction(50, 47)

    forced_even_classes = (11, 17, 19, 23, 29)
    assert tuple(q for q in (1, 7, 11, 13, 17, 19, 23, 29)
                 if q % 3 == 2 or q % 5 == 4) == forced_even_classes
    first_tails = tuple(next(q for q in range(102, 132) if q % 30 == residue)
                        for residue in forced_even_classes)
    tail = sum(Fraction(1, q*q) + Fraction(1, 30*q) for q in first_tails)
    part_two_cap = prod(Fraction(q*q + 1, q*q) for q in primes
                       if q % 30 in forced_even_classes) / (1 - tail)
    assert part_two_cap < Fraction(400, 391)

    early_fermat = (5, 17, 257, 65537, 641)
    first_level = 6
    fermat_tail = Fraction(3 * first_level + 13, 9 * 4**(first_level + 2))
    assert fermat_tail == Fraction(31, 589824)
    fermat_cap = prod(Fraction(q*q + 1, q*q) for q in early_fermat) / (1 - fermat_tail)
    assert fermat_cap == Fraction(20735610674886220494982348800, 19867941703128276704510288897)
    assert fermat_cap < Fraction(200, 191)

    for cap, mantissa, part_two in (
        (all_cap, Fraction(91, 50), Fraction(1183, 625)),
        (congruence_cap, Fraction(47, 25), Fraction(1222, 625)),
        (fermat_cap, Fraction(191, 100), Fraction(2483, 1250)),
    ):
        assert part_two == mantissa * Fraction(26, 25)
        assert cap * Fraction(25, 26) < 2 / part_two
    print('Even-exponent caps and mantissa thresholds checked.')


def verify_row_ratios():
    for base, cost, surplus_parity in ((7, 3, 0), (19, 2, 1)):
        assert base % 3 == 1 and ((cost - 1) % 2) == surplus_parity
        assert (base + 1) % (1 << (cost + 1)) == 1 << cost
        assert (base*base - 1) % (1 << (cost + 2)) == 1 << (cost + 1)
        for precision in range(1, 11):
            modulus = 1 << precision
            ratios = set()
            for index in range(modulus // 2):
                row = pow(base, 2*index + 1, modulus << cost)
                odd_successor, remainder = divmod(row + 1, 1 << cost)
                assert remainder == 0 and odd_successor % 2 == 1
                ratios.add(((1 << cost) - pow(odd_successor, -1, modulus)) % modulus)
            assert ratios == set(range(1, modulus, 2))
    print('A single row at 7 or 19 realizes all odd ratios through ten bits.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    previous = Path(__file__).with_name('erdos1052-residual-omitted-prime-mass.py')
    run_path(str(previous))['verify']()
    verify_caps()
    verify_row_ratios()
