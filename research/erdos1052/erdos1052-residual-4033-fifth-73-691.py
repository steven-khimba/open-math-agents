"""Exclude exactly four repeated bases after the residual prefix (73, 691)."""

from fractions import Fraction
from functools import cache
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 691)
FIXED_BASES = (37, 109, 173)
UNKNOWN_BASE_CUTOFF = 10_000
POWER_CHECK_LIMIT = 10**12

EXPECTED_COARSE = {
    11: {37: 16, 109: 32, 173: 16, 11: 4},
    17: {37: 8, 109: 32, 173: 8, 17: 4},
    19: {37: 5, 109: 32, 173: 16, 19: 4},
    29: {37: 16, 109: 32, 173: 16, 29: 2},
    31: {37: 16, 109: 32, 173: 16, 31: 4},
    41: {37: 16, 109: 32, 173: 16, 41: 2},
    43: {37: 16, 109: 32, 173: 16, 43: 4},
    59: {37: 16, 109: 32, 173: 16, 59: 2},
    61: {37: 16, 109: 32, 173: 16, 61: 2},
    67: {37: 16, 109: 32, 173: 16, 67: 3},
    71: {37: 16, 109: 32, 173: 16, 71: 2},
    79: {37: 16, 109: 32, 173: 16, 79: 2},
    89: {37: 16, 109: 32, 173: 16, 89: 2},
    101: {37: 16, 109: 32, 173: 16, 101: 2},
    131: {37: 16, 109: 32, 173: 16, 131: 2},
    139: {37: 16, 109: 32, 173: 16, 139: 2},
    149: {37: 16, 109: 32, 173: 16, 149: 2},
    179: {37: 16, 109: 32, 173: 16, 179: 2},
    181: {37: 16, 109: 32, 173: 16, 181: 2},
    191: {37: 16, 109: 32, 173: 16, 191: 2},
    199: {37: 16, 109: 32, 173: 16, 199: 2},
    331: {37: 16, 109: 32, 173: 16, 331: 2},
    349: {37: 16, 109: 32, 173: 16, 349: 2},
    1171: {37: 16, 109: 32, 173: 16, 1171: 2},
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
    # additional repeated bases 37 and 173 and spends three simple cost units.
    assert residual["TRANSFER"] == 4033 and residual["COST"] == 12
    assert reserved == frozenset((3, 5, 7, 13))
    assert binary["binary_group"](18, residual["TRANSFER"], set()) == reserved
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(691) == {691: 1} and factor_counts(692) == {2: 2, 173: 1}
    prefix_cost = sum(residual["twos"](p + 1) for p in PREFIX)
    assert prefix_cost == 3
    residual["verify_mandatory_exponents"]()
    residual["verify_extra_successors"](factor_counts)

    # Every residual component w is 1 modulo 3. Thus the product of the
    # abundance factors is product((w+1)/w) = (-1)^N modulo 3. The target is
    # 4096/4033 = 1 modulo 3, so the total component count N is even.
    # Four repeated components leave an even number of simple components. The
    # dyadic budget permits at most five beyond this two-component prefix, so
    # there are in fact at most four additional simple vertices.
    assert [value for value in range(3) if gcd(value * (value + 1), 3) == 1] == [1]
    assert residual["TRANSFER"] % 3 == (1 << residual["COST"]) % 3 == 1
    simple_cost_after_prefix = residual["COST"] - 4 - prefix_cost
    assert simple_cost_after_prefix == 5
    max_additional_simple = simple_cost_after_prefix - simple_cost_after_prefix % 2
    assert max_additional_simple == 4

    # Conservative low exponent phases for the newly forced base 173.
    assert (173 + 1) % 3 == 0 and (173**2 + 1) % 5 == 0
    assert factor_counts(173**4 + 1) == {2: 1, 769: 1, 582409: 1}
    assert (769 + 1) % 5 == 0 and (582409 + 1) % 5 == 0
    assert pow(173, 8, 17) == 16 and 17 < PREFIX[0]
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 31 < 43 < PREFIX[0]
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    assert (1721441 + 1) % 3 == 0

    # If the fourth repeated base is at least the cutoff, remove its component
    # and every simple supplier/ancestor. Modulo 3 limits the number of removed
    # non-prefix simple vertices to four; each is at least twice the base minus
    # one. The repeated component itself is at least the square of the base.
    large_states = 0
    large_results = []
    repeated = abundance(37**16) * abundance(109**32) * abundance(173**16)
    for removed in range(max_additional_simple + 1):
        loss = abundance(UNKNOWN_BASE_CUTOFF**2) * abundance(2 * UNKNOWN_BASE_CUTOFF - 1)**removed
        checked, possible = forest(FIXED_BASES, repeated * loss, removed)
        large_states += checked
        large_results.append(possible)
    assert large_states == 46 and large_results == [False] * 5

    coarse_states = 0
    survivors = {}
    unavailable = {2, *reserved, *PREFIX, *FIXED_BASES}
    for extra in primes_below(UNKNOWN_BASE_CUTOFF):
        if extra in unavailable:
            continue
        minima = {
            37: 5 if extra == 19 else 8 if extra == 17 else 16,
            109: 16 if extra == 1601 else 32,
            173: 4 if extra == 769 else 8 if extra == 17 else 16,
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
    assert coarse_states == 26_929
    assert survivors == EXPECTED_COARSE

    # Check every phase in which a repeated component could return to 109.
    # The exact chains below force a reserved successor, a fifth repeated base,
    # a simple factor strictly inside the ordered prefix (73, 691), or (for
    # 181) more dyadic cost than exists.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(base):
        return tuple(
            exponent for exponent in range(period)
            if pow(base, exponent, 109) == 108 and admissible(base**exponent)
        )

    assert period == 108
    assert not return_phases(37) and not return_phases(173)
    returners = {base for base in survivors if return_phases(base)}
    assert returners == {79, 101, 139, 179, 181, 199, 331}
    assert all(
        exponent % 4 == 2
        for base in returners - {331}
        for exponent in return_phases(base)
    )
    assert all(exponent % 2 == 1 for exponent in return_phases(331))

    assert factor_counts(79**2 + 1) == {2: 1, 3121: 1} and (3121 + 1) % 7 == 0
    assert factor_counts(101**2 + 1) == {2: 1, 5101: 1}
    assert factor_counts(5101 + 1) == {2: 1, 2551: 1}
    assert factor_counts(2551 + 1) == {2: 3, 11: 1, 29: 1}
    assert factor_counts(139**2 + 1) == {2: 1, 9661: 1}
    assert factor_counts(9661 + 1) == {2: 1, 4831: 1}
    assert factor_counts(4831 + 1) == {2: 5, 151: 1}
    assert factor_counts(179**2 + 1) == {2: 1, 37: 1, 433: 1}
    assert factor_counts(181**2 + 1) == {2: 1, 16381: 1}
    assert factor_counts(16381 + 1) == {2: 1, 8191: 1}
    assert residual["twos"](8191 + 1) == 13 > residual["COST"]
    assert factor_counts(199**2 + 1) == {2: 1, 19801: 1}
    assert factor_counts(19801 + 1) == {2: 1, 9901: 1}
    assert factor_counts(9901 + 1) == {2: 1, 4951: 1}
    assert factor_counts(4951 + 1) == {2: 3, 619: 1}
    assert factor_counts(331 + 1) == {2: 2, 83: 1}
    assert 11 < 29 < PREFIX[0] < 83 < 151 < 433 < 619 < PREFIX[-1]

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
                    or residual["twos"](prime + 1) > residual["COST"]):
                return False
            seen.add(prime)
            pending.extend(
                (child, count) for child, count in factor_counts(prime + 1).items()
                if child != 2 and child not in support
            )
        return True

    # No repeated component can return to 109. The seed supplies one copy, so
    # at least 31 further copies come from at most four non-prefix simple
    # vertices. One supplies at least eight copies. Delete it and its zero to
    # three simple ancestors; every removed vertex is at least 2*109^8-1.
    assert 74 % 109 and 692 % 109
    assert all(minima[109] >= 32 for minima in survivors.values())
    horizon = 2 * 109**8 - 1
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
        for removed in range(1, max_additional_simple + 1):
            checked, possible = forest(minima, repeated_upper * abundance(horizon)**removed, removed)
            refined_states += checked
            if possible:
                refined_survivors.append((extra, removed, minima))
    assert refined_states == 926
    assert refined_survivors == []

    print(
        "(73, 691) requires at least five repeated bases "
        f"({large_states:,} large, {coarse_states:,} coarse, "
        f"{refined_states:,} refined forest states).",
        flush=True,
    )


if __name__ == "__main__":
    verify()
