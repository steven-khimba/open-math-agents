#!/usr/bin/env python3
"""Exclude the third cached a=55 timeout state by its forced successor."""

from fractions import Fraction
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run


DIRECTORY = Path(__file__).resolve().parent
GENERIC_PATH = DIRECTORY / "erdos1052-fixed-exponent-abundance.py"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"
GENERIC = run_path(str(GENERIC_PATH))
ABUNDANCE = GENERIC["abundance"]
DYADIC_COST = GENERIC["dyadic_cost"]

BINARY_EXPONENT = 55
PREFIX = (
    5, 7, 13, 17, 19, 23, 31, 37, 43, 47, 53, 61, 71, 1_297,
    183_361, 991_721_677, 53_681_578_990_427_251,
    22_650_191_808_103_744_518_078_542_605_351,
    31_821_683_207_738_780_445_140_143_019_160_707_736_408_722_977_920_688_323_798_373,
    1_646_372_969_050_781_248_338_016_081_552_137_490_866_066_852_238_011_721_811_055_004_925_925_905_611_716_783_217_269_426_854_581_240_081_492_530_923_324_981_297,
)
RESIDUAL_NUMERATOR = int(
    "155483798012452031478381543684891011725702003686746077696097024691877387"
    "596876993098847943258409737145535905150295216513346263618536737759199021"
    "722023828340531723047920523189536598983105202205712339909241877546093793"
    "0921245724310321950413367696764050082915689955328"
)
RESIDUAL_DENOMINATOR = int(
    "155483798012452031478381543684891011725702003686746077696097024691877387"
    "596876993098847943258409737145535905150295216513319761040487385725684210"
    "432787390036957459127021101978196487047968864741446993310404836025806981"
    "0969229799807929028417074338835079139709757060171"
)

# These exact prime powers recompose the denominator.  The replay certifies
# every base as prime and never asks PARI to factor the full denominator.
SUPPORT_FACTORS = (
    (3, 161), (11, 42), (29, 7), (59, 2), (227, 1), (331, 1),
    (683, 1), (2_971, 1), (4_999, 1), (5_393, 1), (25_391, 1),
    (49_391, 1), (41_275_621, 1), (48_912_491, 1),
    (7_241_830_529, 1), (56_089_752_671_707_511, 1),
    (43_566_774_524_335_144_948_371_487, 1),
    (39_170_694_337_062_518_001_758_950_746_875_173, 1),
)

MINIMUM = int(
    "586674238720913733607621900013386014800101346814864394093783087073255838"
    "1392731158278160084747290675168802352308757548645"
)
FORCED_ROW = 11**116
MAXIMUM = FORCED_ROW
NEW_BLOCK = (FORCED_ROW + 1) // 2


def gp_certify_primes():
    values = (*PREFIX, *(base for base, _ in SUPPORT_FACTORS))
    program = (
        f"v=[{','.join(map(str, values))}];bad=0;"
        "for(i=1,#v,if(!isprime(v[i]),bad=1));print(1-bad)\n"
    )
    result = run(
        ["gp", "-q", "-f"], input=program, text=True,
        stdout=PIPE, stderr=PIPE, check=True,
    )
    if result.stderr.strip():
        raise ArithmeticError(result.stderr.strip())
    assert result.stdout.strip() == "1", result.stdout


def exact_next_row_interval(residual, bases):
    """Replay the hash-pinned enumerator's exact lower and abundance bounds."""
    assert sha256(GENERIC_PATH.read_bytes()).hexdigest() == GENERIC_SHA256
    required = SUPPORT_FACTORS
    minimum = max(
        PREFIX[-1] + 2,
        (residual.numerator - 1) // (residual.numerator - residual.denominator),
    ) | 1
    saturated = tuple(sorted(base for base in bases if residual.numerator % base))
    forbidden = prod(saturated)
    unavailable = prod(bases) * prod(base for base, _ in required)
    small_saturated = tuple(base for base in saturated if base <= 13)
    parity = (
        int(residual.numerator % 3 != residual.denominator % 3)
        if 3 in saturated else None
    )
    unpaid = max(
        (base for base in bases if residual.numerator % base == 0), default=0,
    )
    if 2 * unpaid - 1 <= minimum:
        unpaid = 0

    def bound(lower):
        return GENERIC["upper_bound"](
            required, 18, lower, small_saturated, unavailable, forbidden,
            unpaid, parity, False,
        )

    assert bound(minimum) >= residual
    maximum = GENERIC["last_possible_row"](residual, bound, minimum)
    return minimum, maximum, forbidden


def eligible_cost_one_rows(minimum, maximum, forbidden):
    rows = []
    for base, exponent in SUPPORT_FACTORS:
        row = GENERIC["first_eligible_power"](base, exponent, minimum)
        while row <= maximum:
            if DYADIC_COST(row) == 1 and gcd(row + 1, forbidden) == 1:
                rows.append((row, base))
            row *= base
    return tuple(sorted(rows))


def main():
    gp_certify_primes()
    assert tuple(sorted(PREFIX)) == PREFIX and len(set(PREFIX)) == len(PREFIX)

    residual = Fraction(2 * 2**BINARY_EXPONENT, 2**BINARY_EXPONENT + 1)
    for row in PREFIX:
        residual /= ABUNDANCE(row)
    budget = BINARY_EXPONENT + 1 - sum(map(DYADIC_COST, PREFIX))
    assert residual == Fraction(RESIDUAL_NUMERATOR, RESIDUAL_DENOMINATOR)
    assert budget == 18
    assert gcd(residual.denominator, prod(PREFIX)) == 1

    support_bases = tuple(base for base, _ in SUPPORT_FACTORS)
    assert len(set(support_bases)) == 18
    assert prod(base**exponent for base, exponent in SUPPORT_FACTORS) \
        == residual.denominator

    minimum, maximum, forbidden = exact_next_row_interval(residual, set(PREFIX))
    assert minimum == MINIMUM and maximum == MAXIMUM
    assert eligible_cost_one_rows(minimum, maximum, forbidden) \
        == ((FORCED_ROW, 11),)

    # Eighteen required support bases consume the whole budget, so the first
    # future row must cost one and use a required base.  The exact interval
    # enumeration above leaves only 11^116.
    assert DYADIC_COST(FORCED_ROW) == 1
    next_residual = residual / ABUNDANCE(FORCED_ROW)
    assert budget - DYADIC_COST(FORCED_ROW) == 17
    assert gcd(FORCED_ROW + 1, residual.numerator) == 2

    remaining = tuple(
        (base, exponent) for base, exponent in SUPPORT_FACTORS if base != 11
    )
    assert next_residual.denominator \
        == prod(base**exponent for base, exponent in remaining) * NEW_BLOCK
    assert NEW_BLOCK > 1
    assert gcd(NEW_BLOCK, prod(base for base, _ in remaining)) == 1
    assert gcd(NEW_BLOCK, prod((*PREFIX, 11))) == 1

    # Seventeen old prime-power blocks remain and NEW_BLOCK supplies at least
    # one new prime: at least 18 unused bases are required, but budget is 17.
    assert len(remaining) + 1 == 18 > 17
    print("third cached timeout prefix rows=20, budget=18")
    print("exact denominator support bases=18")
    print("forced next row=11^116, remaining budget=17")
    print("new coprime successor block forces at least 18 bases > 17")
    print("third cached timeout state excluded without factoring its denominator")


if __name__ == "__main__":
    main()
