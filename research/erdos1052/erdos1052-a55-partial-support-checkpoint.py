"""Replay the certified partial-factor frontier in the a=55 simple-3 phase.

This is a checkpoint certificate, not a UPN exclusion.  It reconstructs the
exact abundance residual and dyadic budget directly from the accepted prefix,
then checks the known partial factorisation of the denominator.  In particular,
it shows why distinct-factor counting alone cannot prune this frontier.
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
UPPER_BOUND = GENERIC["upper_bound"]

BINARY_EXPONENT = 55

# The fixed simple row 3, followed by the exact accepted tail at the stopped
# frontier.  This is a direct search checkpoint: all later rows must be larger
# than the final entry.
PREFIX = (
    3,
    7,
    13,
    19,
    25,
    31,
    37,
    43,
    61,
    109,
    1_993,
    94_033,
    342_971_917,
    2_186_111_648_566_933,
    86_838_678_267_849_263_090_496_272_473,
    26_916_628_374_450_673_305_742_056_141_277_185_634_021_625_601_558_844_213,
    11_181_882_972_658_848_000_914_380_884_284_498_316_034_300_263_674_898_664_324_775_983_528_590_631_598_032_304_437_164_160_256_928_246_835_405_513,
)

N242 = int(
    "417151373801229614859973559827126773639540121875682501187743155767"
    "632371676371006132018240399122769401207592681441810922212320657235900117"
    "516118654614448676918597232375789692126424270592169907137109914040665161"
    "29157478612047948249934110285513"
)

N133 = int(
    "746120085179247087065387386568603945339762809219337450845623427629"
    "6678480869718007879291784681425046236827594218011650798373341705109"
)

Q106 = int(
    "227366469553860268420381880526321641236972351843735231076144285960321078"
    "3163487658486613290007508793581823"
)

KNOWN_DENOMINATOR_FACTORS = (
    (11, 6),
    (683, 1),
    (997, 1),
    (2_459, 1),
    (2_971, 1),
    (9_787, 1),
    (15_683, 1),
    (47_017, 1),
    (81_031, 1),
    (48_912_491, 1),
    (171_485_959, 1),
    (1_226_304_887, 1),
    (43_839_548_142_520_315_511, 1),
    (403_311_806_328_660_760_983_941, 1),
    (19_574_715_158_164_317_950_614_181_186_239, 1),
)

# All phase minima have now been discharged or occur in the denominator
# support: 25 occurs in PREFIX, and 11, 683 and 48,912,491 occur above.
MISSING_MINIMUM_BASES = set()

# Denominator valuations strengthened by the phase minima.  These are the
# compulsory inputs used by the relaxed abundance certificate below.
REQUIRED_EXPONENTS = dict(KNOWN_DENOMINATOR_FACTORS)
REQUIRED_EXPONENTS[683] = 2
REQUIRED_EXPONENTS[48_912_491] = 2


def gp_certify(primes, composite):
    """Prove the displayed prime claims and classify the unresolved cofactor."""
    vector = ",".join(map(str, primes))
    program = (
        f"v=[{vector}];"
        "bad=0;for(i=1,#v,if(!isprime(v[i]),bad=1));"
        "print(1-bad);"
        f"n={composite};print(ispseudoprime(n));print(ispower(n))\n"
    )
    result = run(
        ["gp", "-q", "-f"], input=program, text=True, stdout=PIPE, stderr=PIPE,
        check=True,
    )
    if result.stderr.strip():
        raise ArithmeticError(result.stderr.strip())
    output = tuple(line.strip() for line in result.stdout.splitlines() if line.strip())
    if output != ("1", "0", "0"):
        raise ArithmeticError(f"Unexpected PARI certificate: {output!r}")


def main():
    binary_row = 2**BINARY_EXPONENT
    residual = Fraction(2 * binary_row, binary_row + 1) / prod(
        map(ABUNDANCE, PREFIX)
    )
    budget = BINARY_EXPONENT + 1 - sum(map(DYADIC_COST, PREFIX))

    assert residual.denominator == N242
    assert budget == 30
    assert tuple(sorted(PREFIX)) == PREFIX

    prefix_bases = tuple(5 if row == 25 else row for row in PREFIX)
    assert len(set(prefix_bases)) == len(PREFIX)
    assert gcd(N242, prod(prefix_bases)) == 1

    known_product = prod(base**exponent for base, exponent in KNOWN_DENOMINATOR_FACTORS)
    assert N242 == N133 * ((PREFIX[-1] + 1) // 2)
    assert (PREFIX[-1] + 1) // 2 == 2_459 * Q106
    assert known_product == N133 * 2_459
    assert known_product * Q106 == N242
    assert gcd(known_product, Q106) == 1
    gp_certify(
        (*prefix_bases, *(base for base, _ in KNOWN_DENOMINATOR_FACTORS)),
        Q106,
    )

    # A composite integer supported on only one prime is a prime power.
    # Since PARI proves that Q106 is composite and ispower(Q106)=0, it has at
    # least two distinct prime divisors, all new by the gcd assertion above.
    denominator_distinct_lower_bound = len(KNOWN_DENOMINATOR_FACTORS) + 2
    required_distinct_lower_bound = (
        denominator_distinct_lower_bound + len(MISSING_MINIMUM_BASES)
    )

    # Every future odd row costs at least one dyadic unit.  The 3-column is
    # saturated and the exact residual requires an even number of future rows;
    # the raw lower bound 17 is therefore raised to 18.
    assert residual.numerator % 3 == residual.denominator % 3
    parity_adjusted_lower_bound = required_distinct_lower_bound
    if parity_adjusted_lower_bound % 2:
        parity_adjusted_lower_bound += 1

    assert denominator_distinct_lower_bound == 17
    assert required_distinct_lower_bound == 17
    assert parity_adjusted_lower_bound == 18
    assert parity_adjusted_lower_bound <= budget

    # A second safe relaxation asks whether abundance alone can prune without
    # knowing the factors of Q106.  The 15 known bases remain compulsory.  The
    # two or more unknown bases are treated merely as unrestricted optional
    # rows; unavailable=1, unpaid=0 and the small forbidden product discard
    # collision and supplier restrictions.  Hence this is an overestimate,
    # suitable only for pruning when it falls below the exact residual.
    minimum = ((residual.numerator - 1) // (
        residual.numerator - residual.denominator
    )) | 1
    relaxed_bound = UPPER_BOUND(
        tuple(sorted(REQUIRED_EXPONENTS.items())),
        budget,
        minimum,
        (3, 5, 7, 13),
        1,
        3 * 5 * 7 * 13,
        0,
        0,
        False,
    )
    excess_ratio = (relaxed_bound - 1) / (residual - 1)
    assert relaxed_bound >= residual

    print(f"checkpoint rows={len(PREFIX)}, budget={budget}")
    print(f"residual numerator={residual.numerator}")
    print(f"residual denominator={residual.denominator}")
    print(
        "certified compulsory-row lower bound="
        f"{parity_adjusted_lower_bound} <= budget={budget}"
    )
    print("partial-support count/cost prune: NOT AVAILABLE")
    print(f"relaxed excess-abundance ratio={float(excess_ratio):.15f}")
    print("partial-support abundance prune: NOT AVAILABLE")


if __name__ == "__main__":
    main()
