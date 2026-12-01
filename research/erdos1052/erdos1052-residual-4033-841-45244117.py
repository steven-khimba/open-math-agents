"""Exclude the smallest power of 27259 at the 45244117 prefix after 73, 841."""

from math import ceil, floor, isqrt, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 841, 1453, 54517, 45244117)


def verify_low_power(prefix, residual, factor_counts, primes_below, could_be_prime):
    """Return the stronger exponent floor after the zero-optional phase is excluded."""
    assert prefix == PREFIX
    helpers = run_path(str(Path(__file__).parent / 'erdos1052-residual-4033-757-prefixes.py'))
    abundance = helpers['abundance']
    allowed = helpers['allowed']
    least_power = helpers['least_power']
    smooth_successors = helpers['smooth_successors']

    # The prefix and initial seeds force 37, 109, 421, 727 and 27259.
    # Those five bases lie below the final prefix atom and hence must repeat.
    # The established structural floors at 37 and 109 apply.
    assert factor_counts(841) == {29: 2}
    assert tuple(factor_counts(value + 1) for value in prefix) == (
        {2: 1, 37: 1}, {2: 1, 421: 1}, {2: 1, 727: 1}, {2: 1, 27259: 1},
        {2: 1, 29: 2, 37: 1, 727: 1},
    )
    mandatory_floors = {37: 3, 109: 4, 421: 2, 727: 2}
    base = 27259
    supplier = 371526541
    assert factor_counts(base**2 + 1) == {2: 1, supplier: 1}
    assert factor_counts(supplier) == {supplier: 1}
    assert factor_counts(supplier + 1) == {2: 1, 4603: 1, 40357: 1}
    known = {*mandatory_floors, base, 29, 73, 1453, 54517, 45244117}
    assert not {4603, 40357} & known
    assert residual['COST'] - len(prefix) == len(mandatory_floors) + 1 + 2

    # With exactly two optional atoms, all components have dyadic cost one.
    # The forced supplier cannot be simple: its successor needs two more
    # optional bases. Its repeated power leaves just one optional component.
    target = residual['TARGET'] / prod(map(abundance, prefix))
    minimum_component = ceil(1 / (target - 1))
    fixed_abundance = abundance(base**2)
    other_floors = mandatory_floors | {supplier: 2}
    abundance_cap = fixed_abundance * prod(
        abundance(least_power(p, exponent, minimum_component))
        for p, exponent in other_floors.items()
    )
    assert 1 < fixed_abundance <= abundance_cap < target
    lower = max(minimum_component, ceil(1 / (target / fixed_abundance - 1)))
    upper = floor(1 / (target / abundance_cap - 1))
    assert (lower, upper) == (207661385, 209661825)

    # Every odd factor of the optional component's successor is already
    # present in the support. A simple component has the form 2m-1 for a
    # smooth m. A repeated component has base at most sqrt(upper).
    support = known | {supplier}
    possible_simple = smooth_successors(residual['smooth_parts'], lower, upper, support)
    assert not any(could_be_prime(value) for value in possible_simple)
    for prime in primes_below(isqrt(upper) + 1):
        if prime in support or prime in residual['RESERVED']:
            continue
        power = least_power(prime, 2, lower)
        while power <= upper:
            if allowed(power):
                assert factor_counts(power + 1).keys() - support - {2}, power
            power *= prime

    print(f'{prefix}: 27259^2 excluded in the two-optional phase, band [{lower}, {upper}].')
    return {base: 3}
