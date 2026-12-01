"""Exclude exactly four repeated bases in selected residual prefixes after 73."""

from fractions import Fraction
from itertools import product
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from sys import argv


# Each cutoff bounds the fourth repeated base. The last column gives the
# bases that need a separate exponent-band check below that cutoff.
UNKNOWN_BASE_CASES = {
    733: (10_000, (521,)),
    757: (10_000, (17, 31, 41, 43, 67, 223, 229, 349, 503, 521, 563, 677, 877,
                   937, 967, 997, 1009, 1069, 1531)),
    787: (10_000, ()),
    1051: (5_000, ()),
    1093: (5_000, ()),
    1153: (5_000, ()),
    1201: (5_000, ()),
    1213: (5_000, ()),
    1237: (10_000, (521,)),
}
FIXED_SUPPORT_CASES = (841, 1033)
FIXED_POWER_LIMIT = 1_000_000_000


def abundance(value):
    return Fraction(value + 1, value)


def minimum_seed_exponents(support):
    """Use the repeated successors forced by the exponent classes at the seeds."""
    first = next(exponent for exponent, forced in ((3, {19}), (4, {89, 10529}),
                                                  (8, {17}), (16, set())) if forced <= support)
    second = next(exponent for exponent, forced in ((4, {41}), (8, {17, 97}),
                                                   (16, {1601}), (32, set())) if forced <= support)
    return {37: first, 109: second}


def verify(seconds=(*UNKNOWN_BASE_CASES, *FIXED_SUPPORT_CASES)):
    """Replay the selected certificates using the shared simple-forest bounds."""
    seconds = tuple(seconds)
    directory = Path(__file__).parent
    residual = run_path(str(directory / "erdos1052-residual-4033.py"))
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    gaps = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
    factor_counts, primes_below = binary["factor_counts"], gaps["primes_below"]
    forest_interval, bounds_for_band = residual["forest_interval"], residual["bounds_for_band"]
    target, cost = residual["TARGET"], residual["COST"]
    reserved = residual["RESERVED"]
    reserved_product = prod(reserved)
    seeds = set(residual["BASES"])

    assert seeds == {37, 109} and cost == 12
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    residual["verify_mandatory_exponents"]()
    residual["verify_extra_successors"](factor_counts)
    assert all(second in UNKNOWN_BASE_CASES or second in FIXED_SUPPORT_CASES for second in seconds)

    def admissible(value):
        return value % 3 == 1 and gcd(value * (value + 1), reserved_product) == 1

    for second in seconds:
        [(base, exponent)] = factor_counts(second).items()
        extra = set(factor_counts(second + 1)) - seeds - {2}
        assert 73 not in extra and all(p < second and p != base for p in extra)
        prefix = (73, second) if exponent == 1 else (73,)

        def permits_simple(value):
            return (value in prefix or value > second) and admissible(value)

        def allowed(value):
            return permits_simple(value) and pure["could_be_prime"](value)

        def viable_powers(prime, support, start):
            value = prime**start
            while True:
                if value > second and admissible(value):
                    if value > FIXED_POWER_LIMIT:
                        # Every larger power is covered by this abundance cap.
                        yield value, False
                        return
                    simple_children = factor_counts(value + 1).keys() - support - {2}
                    if all(permits_simple(p) for p in simple_children):
                        yield value, True
                value *= prime

        def coarse_support(support, fixed=None):
            floor = minimum_seed_exponents(support)
            minimum = (next(viable_powers(p, support, floor.get(p, 2)))[0] for p in support - {fixed})
            upper = target
            simple_cost = cost - len(support)
            if fixed is not None:
                upper /= abundance(second)
                simple_cost -= residual["twos"](second + 1) - 1
            lower = upper / prod(abundance(value) for value in minimum)
            return forest_interval(tuple(sorted(support)), lower, upper, simple_cost, set(), allowed,
                                   simple_prefix=prefix)

        if second in FIXED_SUPPORT_CASES:
            fixed = base if exponent > 1 else None
            support = seeds | extra | ({fixed} if fixed is not None else set())
            assert len(support) == 4
            states, possible = coarse_support(support, fixed)
            assert not possible, (second, support)
            print(f"73, {second}: at least five repeated bases ({states:,} simple-forest states).", flush=True)
            continue

        assert exponent == 1 and len(extra) == 1
        [known] = extra
        support = seeds | extra
        cutoff, expected_unresolved = UNKNOWN_BASE_CASES[second]
        # An unknown base at least cutoff cannot supply the small forced
        # repeated successors that rule out the low classes of 37 and 109.
        assert cutoff > 1601 and known not in {17, 19, 41, 89, 97, 10529, 1601}

        # Remove every simple supplier of the large unknown base and its
        # simple ancestors. Each removed prime is at least 2*cutoff-1, and
        # at most six are removed because the two prefix primes stay.
        loss = abundance(cutoff**2) * abundance(2 * cutoff - 1)**6
        repeated_upper = abundance(37**16) * abundance(109**32) * abundance(known**2)
        states, possible = forest_interval(tuple(sorted(support)), target / (loss * repeated_upper), target,
                                           cost - 4, set(), allowed, simple_prefix=prefix)
        assert not possible, (second, cutoff)

        unresolved = []
        for unknown in primes_below(cutoff):
            if unknown in reserved or unknown in support or unknown in prefix:
                continue
            checked, possible = coarse_support(support | {unknown})
            states += checked
            if possible:
                unresolved.append(unknown)
        assert tuple(unresolved) == expected_unresolved, (second, unresolved)

        for unknown in unresolved:
            bases = support | {unknown}
            floor = minimum_seed_exponents(bases)
            for powers in product(*(viable_powers(p, bases, floor.get(p, 2)) for p in sorted(bases))):
                bounds = bounds_for_band(bases, powers, Fraction(1), factor_counts)
                if bounds is None:
                    continue
                lower, upper, simple_cost, required = bounds
                checked, possible = forest_interval(tuple(sorted(bases)), lower, upper, simple_cost,
                                                    required, allowed, simple_prefix=prefix)
                states += checked
                assert not possible, (second, unknown, powers)
        print(f"73, {second}: at least five repeated bases ({states:,} simple-forest states).", flush=True)


if __name__ == "__main__":
    if len(argv) > 1:
        verify(tuple(map(int, argv[1:])))
    else:
        verify()
