#!/usr/bin/env python3
"""Certify the support exclusion at the timed-out a=55 simple-5 state."""

from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run

from sympy import primerange


DIRECTORY = Path(__file__).resolve().parent
GENERIC = run_path(str(DIRECTORY / "erdos1052-fixed-exponent-abundance.py"))
ABUNDANCE = GENERIC["abundance"]
DYADIC_COST = GENERIC["dyadic_cost"]

BINARY_EXPONENT = 55

PREFIX_FACTORS = (
    (5, 1), (7, 1), (13, 1), (17, 1), (19, 1), (23, 1), (31, 1),
    (37, 1), (43, 1), (47, 1), (53, 1), (61, 1), (71, 1),
    (1_297, 1), (183_361, 1), (991_721_677, 1),
    (53_681_578_990_427_251, 1),
    (22_650_191_808_103_744_518_078_542_605_351, 1),
    (31_821_683_207_738_780_445_140_143_019_160_707_736_408_722_977_920_688_323_798_373, 1),
    (
        1_292_844_467_790_299_908_899_631_121_673_968_306_109_885_124_136_371_524_084_787_355_656_408_398_105_107_568_654_289_974_056_161_234_220_715_241_603_559_902_637,
        1,
    ),
    (29, 84),
)

PREFIX = tuple(base**exponent for base, exponent in PREFIX_FACTORS)

RESIDUAL_NUMERATOR = int(
    "503859007709007054082585576269691016342305398063900013862292412588970044"
    "049877600254058253577742125536111416040216088831698096324544482754086850"
    "382655651523832319591448268461159194322350151595976197860417277185815179"
    "128954750947738549175850919914682842053017423165938935238194877156458865"
    "892317843760859782599409426767061215484911803999165299074024940784597478"
    "995884539849988250927104"
)

RESIDUAL_DENOMINATOR = int(
    "503859007709007054082585576269691016342305398063900013862292412588970044"
    "049877600254058253577742125536111416040216088831696625458870735554044398"
    "287314334896522412637222912943960082153399220092898254653431758656202149"
    "485168431119437066561187771112889969246112264175139356469623378651259250"
    "780529849550347898601295142048494495770954667968710847378517488084852735"
    "573824168748662867413701"
)

SUPPORT_BLOCKS = (
    2_088_595_827_392_656_793_085_408_064_780_643_444_068_898_148_936_888_424_953_199_350_267,
    27_680_149_049_219_827_234_040_845_032_752_615_876_276_219_551_518_008_056_540_691,
    3_481, 227, 331, 683, 2_971, 4_999, 5_393, 9_001, 25_391, 49_391,
    41_275_621,
    43_566_774_524_335_144_948_371_487,
    15_910_841_603_869_390_222_570_071_509_580_353_868_204_361_488_960_344_161_899_187,
    38_557_695_222_044_763_619_470_651_584_950_821_967_566_245_715_613_503_481_602_276_867_980_339_182_661_913_405_364_919_286_222_416_046_979_121_949_171_769_441,
    48_912_491,
)

COMPOSITE_NONPOWERS = (SUPPORT_BLOCKS[14], SUPPORT_BLOCKS[15])


def split_prime_support(blocks, probe):
    result = []
    for block in blocks:
        selected = 1
        remaining = block
        while True:
            common = gcd(remaining, probe)
            if common == 1:
                break
            selected *= common
            remaining //= common
        if selected > 1:
            result.append(selected)
        if remaining > 1:
            result.append(remaining)
    assert prod(result) == prod(blocks)
    assert all(
        gcd(left, right) == 1
        for index, left in enumerate(result)
        for right in result[index + 1:]
    )
    return result


def support_blocks(value, rows):
    blocks = [value]
    for probe in (*primerange(3, 65_537), *(row + 1 for row in rows)):
        blocks = split_prime_support(blocks, probe)
    return tuple(blocks)


def gp_certify():
    primes = ",".join(str(base) for base, _ in PREFIX_FACTORS)
    composites = ",".join(str(value) for value in COMPOSITE_NONPOWERS)
    program = (
        f"v=[{primes}];bad=0;for(i=1,#v,if(!isprime(v[i]),bad=1));print(1-bad);"
        f"w=[{composites}];for(i=1,#w,print([ispseudoprime(w[i]),ispower(w[i])]))\n"
    )
    result = run(
        ["gp", "-q", "-f"], input=program, text=True,
        stdout=PIPE, stderr=PIPE, check=True,
    )
    if result.stderr.strip():
        raise ArithmeticError(result.stderr.strip())
    output = tuple(line.strip().replace(" ", "") for line in result.stdout.splitlines())
    assert output == ("1", "[0,0]", "[0,0]"), output


def main():
    gp_certify()
    assert PREFIX[-1] == 29**84
    assert tuple(sorted(PREFIX)) == PREFIX

    residual = Fraction(2 * 2**BINARY_EXPONENT, 2**BINARY_EXPONENT + 1)
    for row in PREFIX:
        residual /= ABUNDANCE(row)
    budget = BINARY_EXPONENT + 1 - sum(map(DYADIC_COST, PREFIX))
    assert residual == Fraction(RESIDUAL_NUMERATOR, RESIDUAL_DENOMINATOR)
    assert budget == 17
    prefix_bases = tuple(base for base, _ in PREFIX_FACTORS)
    assert len(set(prefix_bases)) == len(prefix_bases)
    assert gcd(residual.denominator, prod(prefix_bases)) == 1

    blocks = support_blocks(residual.denominator, PREFIX)
    assert blocks == SUPPORT_BLOCKS
    assert len(blocks) == 17
    assert all(block > 1 for block in blocks)
    assert all(
        gcd(left, right) == 1
        for index, left in enumerate(blocks)
        for right in blocks[index + 1:]
    )

    # Each block contributes a distinct prime. Each certified composite
    # non-power contributes at least two: a composite supported on one prime
    # would be a prime power.
    distinct_base_lower_bound = len(blocks) + len(COMPOSITE_NONPOWERS)
    assert distinct_base_lower_bound == 19
    assert distinct_base_lower_bound > budget

    print(f"timed state prefix rows={len(PREFIX)}, budget={budget}")
    print(f"pairwise-coprime blocks={len(blocks)}")
    print(f"certified future-base lower bound={distinct_base_lower_bound} > {budget}")
    print("timed simple-5 state excluded without factoring its denominator")


if __name__ == "__main__":
    main()
