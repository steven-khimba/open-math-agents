"""Exclude exactly four repeated bases after the residual prefix (73, 877)."""

from fractions import Fraction
from functools import cache
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 877)
FIXED_BASES = (37, 109, 439)
UNKNOWN_BASE_CUTOFF = 20_000
POWER_CHECK_LIMIT = 10**12

EXPECTED_COARSE = {
    11: {37: 16, 109: 32, 439: 16, 11: 4},
    17: {37: 8, 109: 32, 439: 16, 17: 4},
    19: {37: 5, 109: 32, 439: 16, 19: 4},
    41: {37: 16, 109: 32, 439: 16, 41: 2},
    43: {37: 16, 109: 32, 439: 16, 43: 4},
    59: {37: 16, 109: 32, 439: 16, 59: 2},
    61: {37: 16, 109: 32, 439: 16, 61: 2},
    71: {37: 16, 109: 32, 439: 16, 71: 2},
    79: {37: 16, 109: 32, 439: 16, 79: 2},
    89: {37: 16, 109: 32, 439: 16, 89: 2},
    101: {37: 16, 109: 32, 439: 16, 101: 2},
    131: {37: 16, 109: 32, 439: 16, 131: 2},
    139: {37: 16, 109: 32, 439: 16, 139: 2},
    149: {37: 16, 109: 32, 439: 16, 149: 2},
    181: {37: 16, 109: 32, 439: 16, 181: 2},
    691: {37: 16, 109: 32, 439: 16, 691: 2},
    1069: {37: 16, 109: 32, 439: 16, 1069: 2},
    1171: {37: 16, 109: 32, 439: 16, 1171: 2},
    1361: {37: 16, 109: 32, 439: 16, 1361: 2},
    1481: {37: 16, 109: 32, 439: 16, 1481: 2},
    2719: {37: 16, 109: 32, 439: 16, 2719: 2},
    3529: {37: 16, 109: 32, 439: 16, 3529: 2},
    4111: {37: 16, 109: 32, 439: 16, 4111: 2},
}


def abundance(value):
    return Fraction(value + 1, value)


def verify():
    """Replay the coarse support scan and the exact return refinement."""
    directory = Path(__file__).parent
    residual = run_path(str(directory / "erdos1052-residual-4033.py"))
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    gaps = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
    prefixes = run_path(str(directory / "erdos1052-residual-4033-prefix.py"))

    factor_counts = binary["factor_counts"]
    primes_below = gaps["primes_below"]
    target = residual["TARGET"]
    reserved = residual["RESERVED"]
    reserved_product = prod(reserved)

    def admissible(value):
        return gcd(value * (value + 1), reserved_product) == 1

    def possible_simple(value):
        return value > PREFIX[-1] and admissible(value) and pure["could_be_prime"](value)

    def forest(support, repeated_upper, removed=0):
        return residual["forest_interval"](
            tuple(sorted(support)), target / repeated_upper, target, 8 - removed, set(),
            possible_simple, simple_prefix=PREFIX,
        )

    # The binary seed supplies one copy of 109. The prefix supplies the
    # additional repeated bases 37 and 439 and spends two simple cost units.
    assert residual["TRANSFER"] == 4033 and residual["COST"] == 12
    assert reserved == frozenset((3, 5, 7, 13))
    assert binary["binary_group"](18, residual["TRANSFER"], set()) == reserved
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(877) == {877: 1} and factor_counts(878) == {2: 1, 439: 1}
    assert sum(residual["twos"](p + 1) for p in PREFIX) == 2
    residual["verify_mandatory_exponents"]()
    residual["verify_extra_successors"](factor_counts)
    prefixes["verify_strong_connectivity"](residual)

    # These successor factors justify the conservative minimum exponent 16
    # at 439. At valuations one and two there are two unavailable factors.
    # At valuation three, 17 and the coprime cofactor cannot both be the sole
    # unknown repeated base; whichever is simple is forbidden.
    assert factor_counts(439**2 + 1) == {2: 1, 173: 1, 557: 1}
    assert all(p % 3 == 2 for p in (173, 557))
    assert factor_counts(439**4 + 1) == {2: 1, 977: 1, 19007873: 1}
    assert all(p % 3 == 2 for p in (977, 19007873))
    assert (439 + 1) % 5 == 0
    cofactor = (439**8 + 1) // (2 * 17)
    assert 439**8 + 1 == 2 * 17 * cofactor
    assert cofactor % 3 == 2 and gcd(cofactor, prod((*FIXED_BASES, 17))) == 1

    # The exceptional lower phases at 37 and 109 used in the coarse scan.
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 31 < 43 < PREFIX[0]
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    assert (1721441 + 1) % 3 == 0

    # If the fourth repeated base is at least the cutoff, remove its component
    # and every simple supplier/ancestor. At most six non-prefix simple
    # vertices can be removed, and each is at least twice the base minus one.
    large_states = 0
    large_results = []
    repeated = abundance(37**16) * abundance(109**32) * abundance(439**16)
    for removed in range(7):
        loss = abundance(UNKNOWN_BASE_CUTOFF**2) * abundance(2 * UNKNOWN_BASE_CUTOFF - 1)**removed
        checked, possible = forest(FIXED_BASES, repeated * loss, removed)
        large_states += checked
        large_results.append(possible)
    assert large_states == 62 and large_results == [False] * 7

    coarse_states = 0
    survivors = {}
    unavailable = {2, *reserved, *PREFIX, *FIXED_BASES}
    for extra in primes_below(UNKNOWN_BASE_CUTOFF):
        if extra in unavailable:
            continue
        minima = {
            37: 5 if extra == 19 else 8 if extra == 17 else 16,
            109: 16 if extra == 1601 else 32,
            439: 16,
            extra: 2,
        }
        for base, exponent in minima.items():
            while base**exponent <= PREFIX[-1] or not admissible(base**exponent):
                exponent += 1
            minima[base] = exponent
        repeated_upper = prod(abundance(base**exponent) for base, exponent in minima.items())
        checked, possible = forest(minima, repeated_upper)
        coarse_states += checked
        if possible:
            survivors[extra] = minima
    assert coarse_states == 50_280
    assert survivors == EXPECTED_COARSE

    # A repeated return to 109 is possible only in the listed phase classes.
    # Each such class contains q^2+1 and its forced simple chain reaches a
    # reserved prime, an unavailable prime below the prefix, or a Mersenne
    # terminal whose dyadic cost already exceeds the whole residual budget.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(base):
        return tuple(
            exponent for exponent in range(period)
            if pow(base, exponent, 109) == 108 and admissible(base**exponent)
        )

    assert not return_phases(37) and not return_phases(439)
    returners = {base for base in survivors if return_phases(base)}
    assert returners == {79, 101, 139, 181, 1361}
    assert all(exponent % 4 == 2 for base in returners for exponent in return_phases(base))
    assert factor_counts(79**2 + 1) == {2: 1, 3121: 1} and (3121 + 1) % 7 == 0
    assert factor_counts(101**2 + 1) == {2: 1, 5101: 1}
    assert factor_counts(5101 + 1) == {2: 1, 2551: 1}
    assert factor_counts(2551 + 1) == {2: 3, 11: 1, 29: 1}
    assert factor_counts(139**2 + 1) == {2: 1, 9661: 1}
    assert factor_counts(9661 + 1) == {2: 1, 4831: 1}
    assert factor_counts(4831 + 1) == {2: 5, 151: 1}
    assert factor_counts(181**2 + 1) == {2: 1, 16381: 1}
    assert factor_counts(16381 + 1) == {2: 1, 8191: 1} and 8191 + 1 == 2**13
    assert factor_counts(1361**2 + 1) == {2: 1, 926161: 1}
    assert factor_counts(926161 + 1) == {2: 1, 571: 1, 811: 1}
    # With exactly four repeated bases, every displayed outside-support
    # factor would have to be simple. These assertions encode why none is.
    assert 3121 not in (*FIXED_BASES, 79) and (3121 + 1) % 7 == 0
    assert all(p not in (*FIXED_BASES, 101) for p in (5101, 2551, 11, 29))
    assert all(p not in (*FIXED_BASES, 139) for p in (9661, 4831, 151))
    assert 8191 not in (*FIXED_BASES, 181)
    assert all(p not in (*FIXED_BASES, 1361) for p in (926161, 571, 811))
    assert 11 < 29 < PREFIX[0] < 151 < 571 < 811 < PREFIX[-1]
    assert residual["twos"](8191 + 1) == 13 > residual["COST"]

    @cache
    def supported(component, support):
        """Check exact simple closure under the exactly-four-bases hypothesis."""
        pending = [
            (p, exponent) for p, exponent in factor_counts(component + 1).items()
            if p != 2 and p not in support
        ]
        seen = set()
        while pending:
            prime, exponent = pending.pop()
            if (exponent != 1 or prime in seen or not admissible(prime)
                    or (prime <= PREFIX[-1] and prime not in PREFIX)
                    or not (prime & (prime + 1))):
                return False
            seen.add(prime)
            pending.extend(
                (child, count) for child, count in factor_counts(prime + 1).items()
                if child != 2 and child not in support
            )
        return True

    # None of the repeated components can supply 109. The seed supplies one,
    # so at least 31 further copies come from at most six non-prefix simple
    # vertices. One supplies at least six copies. Delete it and its zero to
    # five simple ancestors; every removed vertex is at least 2*109^6-1.
    assert 74 % 109 and 878 % 109
    assert all(minima[109] >= 32 for minima in survivors.values())
    horizon = 2 * 109**6 - 1
    refined_states = 0
    refined_survivors = []
    for extra, coarse_minima in survivors.items():
        minima = dict(coarse_minima)
        support = frozenset(minima)
        for base, exponent in minima.items():
            while (base**exponent <= PREFIX[-1] or not admissible(base**exponent)
                   or (base**exponent <= POWER_CHECK_LIMIT
                       and not supported(base**exponent, support))):
                exponent += 1
            minima[base] = exponent
        repeated_upper = prod(abundance(base**exponent) for base, exponent in minima.items())
        for removed in range(1, 7):
            checked, possible = forest(minima, repeated_upper * abundance(horizon)**removed, removed)
            refined_states += checked
            if possible:
                refined_survivors.append((extra, removed, minima))
    assert refined_states == 1_880
    assert refined_survivors == []

    print(
        "(73, 877) requires at least five repeated bases "
        f"({large_states:,} large, {coarse_states:,} coarse, "
        f"{refined_states:,} refined forest states).",
        flush=True,
    )


if __name__ == "__main__":
    verify()
