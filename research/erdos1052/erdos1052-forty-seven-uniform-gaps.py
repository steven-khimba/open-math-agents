"""Verify transfer mantissa gaps at support 47, 97, or both, with no row cap."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    source = Path(__file__).with_name('erdos1052-uncapped-terminal-tail.py')
    by_support = run_path(str(source))['verifier']()
    for support, no_three, three_count, seven_count, other_cap, other_count in (
        ((47,), Fraction(1321, 1000), 40, 6, Fraction(101, 100), 8),
        ((97,), Fraction(1331, 1000), 35, 13, Fraction(127, 125), 5),
        ((47, 97), Fraction(1331, 1000), 59, 20, Fraction(127, 125), 19),
    ):
        assert by_support(support)(no_three, Fraction(3, 2), omit_three=True) == three_count
        assert by_support(support, (7,))(Fraction(107, 100), Fraction(3, 2), omit_three=True) == seven_count
        assert by_support(support, (7, 31))(other_cap, Fraction(3, 2), omit_three=True) == other_count

    five_to_three = Fraction(8, 5)
    mantissa_factor = five_to_three * Fraction(16385, 16384)
    seven_path = Fraction(128, 111)
    assert pow(2, 3, 7) == 1 and pow(2, 111, 223) == 1
    assert 8 * 7 - 1 == 5 * 11 and 32 * 7 - 1 == 223
    assert 2 * 7 * 31 - 1 == 433 and 2 * 7 * 47 - 1 >= 433
    assert 2 * 223 - 1 == 5 * 89 and 8 * 223 - 1 == 1783
    assert 2 * 223 * 31 - 1 >= 1783 and 2 * 223 * 47 - 1 >= 1783
    assert Fraction(8, 7) * Fraction(32, 31) == Fraction(256, 217)
    assert Fraction(8, 7) * Fraction(128, 127) == Fraction(1024, 889)
    assert Fraction(4, 3) * Fraction(1331, 1000) * Fraction(129, 128) < Fraction(9, 5)
    assert Fraction(4, 3) * Fraction(1331, 1000) * Fraction(130, 129) * Fraction(2**64 + 1, 2**64) < Fraction(9, 5)

    assert mantissa_factor * seven_path * Fraction(101, 100) == Fraction(330977, 177600)
    assert mantissa_factor * seven_path * Fraction(127, 125) == Fraction(416179, 222000)
    assert five_to_three * Fraction(256, 217) == Fraction(2048, 1085)

    assert by_support((47,), (7, 31, 127))(Fraction(501, 500), Fraction(3, 2), omit_three=True) == 5
    without_small_terminals = Fraction(8, 7) * Fraction(224, 223) * Fraction(1784, 1782) * Fraction(501, 500)
    assert Fraction(8, 7) * Fraction(434, 432) * Fraction(501, 500) < without_small_terminals
    assert mantissa_factor * without_small_terminals == Fraction(547259, 297000)
    assert five_to_three * Fraction(1024, 889) == Fraction(8192, 4445)
    assert Fraction(547259, 297000) < Fraction(8192, 4445)

    # Allow additional large transfer primes with small reciprocal mass.
    search = by_support((47,))
    next_rows = search.keywords['next_rows']
    tail = search.keywords['terminal_deficit']
    small_terminals = 1 + sum(1 for _ in next_rows((), 3, 4094))
    assert small_terminals == 5
    deficit = Fraction(small_terminals, 4096) + tail(12) + Fraction(47, 23000)
    assert deficit < Fraction(1, 275)
    inflate = Fraction(275, 274)
    assert Fraction(4, 3) * Fraction(1321, 1000) * inflate * Fraction(129, 128) < Fraction(9, 5)
    assert (Fraction(4, 3) * Fraction(1321, 1000) * inflate
            * Fraction(130, 129) * Fraction(2**64 + 1, 2**64)) < Fraction(9, 5)
    assert mantissa_factor * seven_path * Fraction(101, 100) * inflate < Fraction(2048, 1085)
    print('Uniform gaps at 47, 97 and mixed support verified.', flush=True)


if __name__ == '__main__':
    verify()
