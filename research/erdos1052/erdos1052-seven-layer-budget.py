"""Check the exact small return budgets in the dyadic-part-two branch."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


CAP = Fraction(591, 500)
CHEAP = Fraction(343, 320)
POSITIVE = (Fraction(4, 5), Fraction(48, 59))
NEGATIVE = (Fraction(59, 48), Fraction(5, 4))
NONSQUAREFREE = (Fraction(59, 60), Fraction(60, 59))


def admissible_scales(return_exponent, correction):
    value = 7**return_exponent
    mantissa = Fraction(value, 1 << (value.bit_length() - 1))
    low, high = correction
    return [(mantissa * Fraction(2)**shift * low, mantissa * Fraction(2)**shift * high)
            for shift in (-1, 0, 1)
            if mantissa * Fraction(2)**shift * low < CAP
            and mantissa * Fraction(2)**shift * high >= 1]


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    source = Path(__file__).with_name('erdos1052-uncapped-terminal-tail.py')
    by_support = run_path(str(source))['verifier']()
    assert by_support((7,))(CAP, Fraction(3, 2), omit_three=True) == 8685
    assert by_support((7,), (13,))(Fraction(543, 500), Fraction(3, 2), omit_three=True) == 1194

    # No other dyadic scale can land in [1, CAP).
    for low, high in (POSITIVE, NEGATIVE, NONSQUAREFREE):
        assert high * 2 / 4 < 1 and low * 4 > CAP

    assert [h for h in range(8) if admissible_scales(h, POSITIVE)] == [3]
    assert [h for h in range(6) if admissible_scales(h, NEGATIVE)] == [1]
    assert [h for h in range(10) if admissible_scales(h, NONSQUAREFREE)] == [0, 4, 5]
    assert admissible_scales(3, POSITIVE)[0][0] == CHEAP
    assert admissible_scales(1, NEGATIVE)[0][0] > CHEAP
    assert CHEAP**3 > CAP

    four_unit_weight = admissible_scales(4, NONSQUAREFREE)[0][0]
    assert four_unit_weight > CHEAP
    assert four_unit_weight * CHEAP > CAP and four_unit_weight**2 > CAP
    assert Fraction(35, 32) * Fraction(959, 960) > Fraction(543, 500)

    # Odd binary exponent: first squarefree corrections have opposite signs.
    odd_positive = (Fraction(2, 3), Fraction(4, 5))
    odd_negative = (Fraction(5, 4), Fraction(3, 2))
    odd_nonsquarefree = (Fraction(8, 9), Fraction(9, 8))
    assert admissible_scales(1, odd_positive)[0][0] == Fraction(7, 6)
    assert admissible_scales(1, odd_negative)[0][0] == Fraction(35, 32)
    assert Fraction(35, 32)**2 > CAP
    assert all(not admissible_scales(h, odd_nonsquarefree) for h in (1, 2, 3))

    for r, expected in ((2, 10), (3, 38), (4, 94), (5, 206)):
        minimum_divisors = 2**r
        assert 5 * minimum_divisors + 2 * 2**r - 18 == expected
    print('Exact layer budgets at 7 verified, together with the two abundance caps.', flush=True)


if __name__ == '__main__':
    verify()
