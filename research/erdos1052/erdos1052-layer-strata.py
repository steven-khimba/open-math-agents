#!/usr/bin/env python3
"""Replay the exact two-adic valuations of cyclotomic successor layers."""

from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
from runpy import run_path


def v2(value):
    assert value > 0
    return (value & -value).bit_length() - 1


@cache
def mobius_layer(index):
    """Return pairs of divisor and nonzero Möbius sign, totient, and radical."""
    remainder = index
    totient = index
    radical = 1
    terms = [(index, 1)]
    divisor = 3
    while divisor <= remainder:
        if remainder % divisor == 0:
            while remainder % divisor == 0:
                remainder //= divisor
            totient = totient // divisor * (divisor - 1)
            radical *= divisor
            terms += [(value // divisor, -sign) for value, sign in terms]
        divisor += 2
    return terms, totient, radical


def layer_residue(base, phase, terms, modulus):
    result = 1
    for divisor, sign in terms:
        exponent = (1 << phase) * divisor
        if base % 2:
            factor = (pow(base, exponent, 2 * modulus) + 1) // 2
        else:
            factor = (pow(base, exponent, modulus) + 1) % modulus
        result = result * pow(factor, sign, modulus) % modulus
    return result


def check_formulae():
    checked = 0
    for index in range(1, 256, 2):
        terms, totient, radical = mobius_layer(index)
        for phase in range(9):
            binary_valuation = (1 << phase) * (index // radical)
            residue_bit = 1 << binary_valuation
            assert layer_residue(2, phase, terms, 2 * residue_bit) == 1 + residue_bit
            checked += 1
            if phase == 0:
                continue
            for base in range(3, 42, 2):
                predicted = phase + v2(base**2 - 1) - 2 + v2(totient)
                residue_bit = 1 << predicted
                actual = layer_residue(base, phase, terms, 2 * residue_bit)
                assert actual == 1 + residue_bit, (base, phase, index)
                checked += 1
    print(f"Verified {checked} cyclotomic layer valuations.")


def check_examples():
    # The upper endpoint can be attained even if a primitive receiver is not tight.
    assert (3**6 + 1) // (3**2 + 1) == 73 and v2(73 - 1) == 3

    # Both factors have order four, but only 5 is in the guaranteed band.
    assert (13**2 + 1) // 2 == 5 * 17
    assert pow(13, 2, 5) == 4 and pow(13, 2, 17) == 16

    # Removing the imprimitive factor 5 lowers the exact valuation from four to two.
    layer = (3**10 + 1) // (3**2 + 1)
    assert layer == 5 * 1181 and v2(layer - 1) == 4 and v2(1181 - 1) == 2

    # The binary imprimitive factor 5 has the same valuation as its full layer.
    # After removing it the valuation increases, so the odd-source rule is inapplicable.
    layer = (2**10 + 1) // (2**2 + 1)
    assert layer == 5 * 41 and v2(layer - 1) == 2 and v2(41 - 1) == 3

    # In the a=18 seed, the c=3 layer consists of 13 at phase one.
    assert (2**6 + 1) // (2**2 + 1) == 13 and v2(13 - 1) == 2

    # First prime-power layers for the odd a=45,63,99,117 source examples.
    for prime, valuation_bound in ((5, 1), (7, 1), (11, 1), (13, 1)):
        layer = (2**prime + 1) // 3
        assert v2(layer - 1) == valuation_bound
        assert layer % 3 == prime % 3


def check_odd_binary_residues():
    for index in range(3, 512, 2):
        terms, _, radical = mobius_layer(index)
        numerator = prod(2**divisor + 1 for divisor, sign in terms if sign > 0)
        denominator = prod(2**divisor + 1 for divisor, sign in terms if sign < 0)
        layer, remainder = divmod(numerator, denominator)
        assert remainder == 0
        assert layer % 3 == (radical if len(terms) == 2 else 1) % 3
        if index == radical:
            assert layer % 8 == 3
    assert pow(2, 7, 43) == 42 and pow(2, 2, 43) != 1
    assert [p for p in (7, 13, 43) if p % 24 == 19] == [43]
    prior = run_path(str(Path(__file__).with_name('erdos1052-low-three-five-binary-phases.py')))
    seed = 4363953127297
    assert prior['prime'](seed) and pow(2, 49, seed) == seed - 1 and (seed + 1) % 19**2 == 0
    assert 2**7 + 1 == 3 * 43 and 3 + 1 == 4
    upper = prod(Fraction(w + 1, w) for w in (7, 13, 19, 25, 31, 43**2))
    assert upper < Fraction(64, 43)
    print('Verified the odd binary layer residues and the mixed support exclusion.')


if __name__ == "__main__":
    check_formulae()
    check_examples()
    check_odd_binary_residues()
