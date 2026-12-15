#!/usr/bin/env python3
"""Certify the factor-support exclusion at the a=55 simple-5 frontier.

This is a certificate for one exact search frontier.  It does not by itself
prove that every simple-5 branch has been exhausted.
"""

from math import gcd, prod
from pathlib import Path
from runpy import run_path
from fractions import Fraction


DIRECTORY = Path(__file__).resolve().parent
CHECKPOINT = run_path(str(DIRECTORY / "erdos1052-a55-simple5-partial-checkpoint.py"))

DENOMINATOR = CHECKPOINT["DENOMINATOR"]
OLD_COFACTOR = CHECKPOINT["COFACTOR"]
OLD_KNOWN_FACTORS = CHECKPOINT["KNOWN_FACTORS"]
PREFIX_FACTORS = CHECKPOINT["PREFIX_FACTORS"]
PREFIX = CHECKPOINT["PREFIX"]
ABUNDANCE = CHECKPOINT["ABUNDANCE"]
DYADIC_COST = CHECKPOINT["DYADIC_COST"]
GP_CERTIFY = CHECKPOINT["gp_certify"]

SUPPORT_BLOCKS = (
    41_275_621,
    43_566_774_524_335_144_948_371_487,
    1_201_634_438_778_747_090_293_034_628_017_548_060_433_831_394_076_002_126_871,
    int(
        "185607343437756633228241033880747982025326686060874421402719732588998367"
        "8061779868413523974572135500045730277524217"
    ),
    48_912_491,
)


def main() -> None:
    old_known_product = prod(base**exponent for base, exponent in OLD_KNOWN_FACTORS)
    prefix_bases = tuple(base for base, _ in PREFIX_FACTORS)

    residual = Fraction(2 * 2**55, 2**55 + 1)
    for row in PREFIX:
        residual /= ABUNDANCE(row)
    remaining_dyadic_budget = 56 - sum(map(DYADIC_COST, PREFIX))
    assert residual.denominator == DENOMINATOR
    assert remaining_dyadic_budget == 18
    assert tuple(base**exponent for base, exponent in PREFIX_FACTORS) == PREFIX
    GP_CERTIFY()

    assert old_known_product * OLD_COFACTOR == DENOMINATOR
    assert all(base > 1 and exponent >= 1 for base, exponent in OLD_KNOWN_FACTORS)
    assert len({base for base, _ in OLD_KNOWN_FACTORS}) == len(OLD_KNOWN_FACTORS)
    assert all(
        gcd(left, right) == 1
        for index, (left, _) in enumerate(OLD_KNOWN_FACTORS)
        for right, _ in OLD_KNOWN_FACTORS[index + 1:]
    )
    assert prod(SUPPORT_BLOCKS) == OLD_COFACTOR
    remaining = OLD_COFACTOR
    extracted = []
    for row in PREFIX[-4:]:
        block = gcd(remaining, row + 1)
        assert block > 1
        extracted.append(block)
        remaining //= block
    extracted.append(remaining)
    assert tuple(extracted) == SUPPORT_BLOCKS
    assert all(block > 1 for block in SUPPORT_BLOCKS)
    assert all(
        gcd(left, right) == 1
        for index, left in enumerate(SUPPORT_BLOCKS)
        for right in SUPPORT_BLOCKS[index + 1:]
    )
    assert all(gcd(block, old_known_product) == 1 for block in SUPPORT_BLOCKS)
    assert gcd(DENOMINATOR, prod(prefix_bases)) == 1

    # Each nontrivial pairwise-coprime block contains a prime divisor, and
    # those divisors are distinct across blocks.  No primality or complete
    # factorisation of a block is needed.
    forced_distinct_bases = len(OLD_KNOWN_FACTORS) + len(SUPPORT_BLOCKS)
    assert forced_distinct_bases == 19
    assert forced_distinct_bases > remaining_dyadic_budget

    print(f"certified future-base lower bound={forced_distinct_bases}")
    print(f"remaining dyadic budget={remaining_dyadic_budget}")
    print("simple-5 frontier excluded by distinct-base cost")


if __name__ == "__main__":
    main()
