"""Replay the first unresolved denominator in the a=55 simple-5 phase.

This is a checkpoint and a certified negative count-prune result, not an
exclusion of the phase.
"""

from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run


DIRECTORY = Path(__file__).resolve().parent
GENERIC = run_path(str(DIRECTORY / "erdos1052-fixed-exponent-abundance.py"))
ABUNDANCE = GENERIC["abundance"]
DYADIC_COST = GENERIC["dyadic_cost"]

BINARY_EXPONENT = 55

# The fixed simple row 5 followed by the accepted tail at the first hard
# denominator in the simple-5 search.
PREFIX = (
    5, 7, 13, 17, 19, 23, 31, 37, 43, 47, 53, 61, 71, 1_297, 183_361,
    991_721_677, 53_681_578_990_427_251,
    22_650_191_808_103_744_518_078_542_605_351,
    31_821_683_207_738_780_445_140_143_019_160_707_736_408_722_977_920_688_323_797_821,
    6_332_154_143_694_424_013_286_019_158_130_854_850_058_561_675_916_743_238_156_190_016_243_705_856_304_075_334_161_420_602_314_653_462_059_012_774_577_733_378_161,
)

# Proved prime-power decompositions of the physical prefix rows.  In
# particular, the final row is 11^116, so it already discharges the phase
# minimum at base 11.
PREFIX_FACTORS = (
    (5, 1), (7, 1), (13, 1), (17, 1), (19, 1), (23, 1), (31, 1),
    (37, 1), (43, 1), (47, 1), (53, 1), (61, 1), (71, 1),
    (1_297, 1), (183_361, 1), (991_721_677, 1),
    (53_681_578_990_427_251, 1),
    (22_650_191_808_103_744_518_078_542_605_351, 1),
    (31_821_683_207_738_780_445_140_143_019_160_707_736_408_722_977_920_688_323_797_821, 1),
    (11, 116),
)

DENOMINATOR = int(
    "408448825265731354115336258008040308562023797751462116057761872525376678"
    "522581218489789908062519806226399803179715833675804791911459514306886621"
    "690706876638682969732574554500825628391113336969807631072364891501268955"
    "275309106073024001394254565509649967478102567"
)

COFACTOR = int(
    "196171686870134509398589554143233857678749885558202096931998546174978962"
    "665913585260413153923798529691699904496170660392406899666281948782564461"
    "364498880792667437557867603050472984649993489802352856434786258796599"
)

KNOWN_FACTORS = (
    (3, 11), (29, 1), (59, 2), (227, 1), (233, 1), (331, 1),
    (683, 1), (2_971, 1), (4_999, 1), (5_393, 1), (7_321, 1),
    (13_241, 1), (25_391, 1), (49_391, 1),
)


def gp_certify():
    primes = ",".join(
        str(base) for base in sorted(
            {base for base, _ in KNOWN_FACTORS} |
            {base for base, _ in PREFIX_FACTORS}
        )
    )
    program = (
        f"v=[{primes}];bad=0;for(i=1,#v,if(!isprime(v[i]),bad=1));"
        f"print(1-bad);n={COFACTOR};print(ispseudoprime(n));print(ispower(n))\n"
    )
    result = run(
        ["gp", "-q", "-f"], input=program, text=True,
        stdout=PIPE, stderr=PIPE, check=True,
    )
    if result.stderr.strip():
        raise ArithmeticError(result.stderr.strip())
    output = tuple(line.strip() for line in result.stdout.splitlines() if line.strip())
    assert output == ("1", "0", "0"), output


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def main():
    residual = Fraction(2 * 2**BINARY_EXPONENT, 2**BINARY_EXPONENT + 1)
    for row in PREFIX:
        residual /= ABUNDANCE(row)
    budget = BINARY_EXPONENT + 1 - sum(map(DYADIC_COST, PREFIX))

    assert residual.denominator == DENOMINATOR
    assert budget == 18
    assert tuple(sorted(PREFIX)) == PREFIX
    assert tuple(base**exponent for base, exponent in PREFIX_FACTORS) == PREFIX

    known_product = prod(base**exponent for base, exponent in KNOWN_FACTORS)
    assert known_product * COFACTOR == DENOMINATOR
    assert gcd(known_product, COFACTOR) == 1
    gp_certify()

    # The non-prime-power composite cofactor has at least two distinct prime
    # divisors.  Base 11 is already present as the final prefix row, so it is
    # not an additional future base.
    compulsory_rows = len(KNOWN_FACTORS) + 2
    assert compulsory_rows == 16
    assert compulsory_rows <= budget

    # The outstanding 3-column does not by itself raise the local cost bound.
    # At this checkpoint the six saturated prefix *bases* are exactly these.
    prefix_bases = tuple(base for base, _ in PREFIX_FACTORS)
    assert gcd(residual.denominator, prod(prefix_bases)) == 1
    saturated = tuple(base for base in prefix_bases if residual.numerator % base)
    assert saturated == (5, 7, 13, 17, 19, 31)
    assert valuation(residual.numerator, 11) == 112

    # A collision-free cost-one 3-row is 3^256.  It needs 245 successor
    # copies of 3 after the residual denominator's 3^11 is taken into
    # account.  The already-compulsory base 13241 can simultaneously supply
    # those copies and the residual numerator's 112 copies of 11 at cost one.
    # The two LTE calculations use exponent 5*3^244*11^111.
    three_exponent = 256
    supplier_exponent = 5 * 3**244 * 11**111
    minimum = max(
        PREFIX[-1] + 2,
        (residual.numerator - 1) // (residual.numerator - residual.denominator) | 1,
    )
    assert 3**three_exponent >= minimum
    assert all(pow(3, three_exponent, prime) != prime - 1 for prime in saturated)
    assert DYADIC_COST(3**three_exponent) == 1
    supplier_floor = 1
    supplier_row_floor = 13_241
    while supplier_row_floor < minimum:
        supplier_row_floor *= 13_241
        supplier_floor += 1
    assert supplier_exponent >= supplier_floor
    assert all(
        pow(13_241, supplier_exponent, prime) != prime - 1
        for prime in saturated
    )
    assert supplier_exponent % 2 == 1 and (13_241 + 1) % 4 == 2
    assert valuation(13_242, 3) == 1
    assert valuation(supplier_exponent, 3) == 244
    assert 1 + 244 == three_exponent - valuation(residual.denominator, 3)
    assert supplier_exponent % 5 == 0 and (supplier_exponent // 5) % 2 == 1
    assert pow(13_241, 5, 11) == 10
    assert valuation(13_241**5 + 1, 11) == 1
    assert valuation(supplier_exponent // 5, 11) == 111
    assert 1 + 111 == valuation(residual.numerator, 11)

    # Across every already-used prefix base, the 3-row successor has no hit
    # and the combined supplier successor hits only 61 and 11.  LTE gives one
    # copy of 61 and 112 copies of 11, exactly their residual-numerator
    # capacities; it does not overfill another physical prefix column.
    assert tuple(
        base for base in prefix_bases
        if pow(3, three_exponent, base) == base - 1
    ) == ()
    assert tuple(
        base for base in prefix_bases
        if pow(13_241, supplier_exponent, base) == base - 1
    ) == (61, 11)
    assert supplier_exponent % 15 == 0 and (supplier_exponent // 15) % 2 == 1
    assert pow(13_241, 15, 61) == 60
    assert valuation(13_241**15 + 1, 61) == 1
    assert valuation(supplier_exponent // 15, 61) == 0
    assert valuation(residual.numerator, 61) == 1

    print(f"simple-5 checkpoint rows={len(PREFIX)}, budget={budget}")
    print(f"residual denominator digits={len(str(DENOMINATOR))}")
    print(f"certified compulsory-row lower bound={compulsory_rows} <= budget={budget}")
    print("the residual 3-, 11- and 61-columns admit one capacity-compatible cost-one supplier")
    print("partial-support count/cost prune: NOT AVAILABLE")


if __name__ == "__main__":
    main()
