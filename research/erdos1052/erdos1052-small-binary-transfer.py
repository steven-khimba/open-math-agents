"""Classify unitary perfect numbers with repeated odd primes and binary transfer at most 113."""

from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


def load_helpers():
    path = Path(__file__).with_name("erdos1052-small-sole-core.py")
    spec = spec_from_file_location("small_sole_core", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


helpers = load_helpers()
primary = run_path(str(Path(__file__).with_name("erdos1052-primary-chain-terminal-probe.py")))
MAX_HORIZON = 10**13
MAX_A = 40
MAX_TRANSFER = 113


def twos(n):
    return (n & -n).bit_length() - 1


@cache
def factor_counts(n):
    factors = dict(primary["odd_valuations"](n))
    if n % 2 == 0:
        factors[2] = twos(n)
    return factors


def prime_power_base(n):
    primary_row = primary["primary_factor"](n)
    return primary_row[0] if primary_row else None


def divisors_through_sqrt(value, bases):
    limit = isqrt(value)
    divisors = [1]
    for p in sorted(bases):
        extensions = []
        power = p
        while value % power == 0 and power <= limit:
            extensions.extend(d * power for d in divisors if d * power <= limit)
            power *= p
        divisors.extend(extensions)
    return divisors


def residual_values(target, width, last, required, factor_bases):
    if width <= 2:
        single = 1 / (target - 1)
        if single.denominator == 1:
            yield single.numerator
        if width == 2:
            numerator, denominator = target.as_integer_ratio()
            delta = numerator - denominator
            product_of_factors = numerator * denominator
            # For two increasing components x,y, (delta*x-D)(delta*y-D)=N*D.
            for divisor in divisors_through_sqrt(product_of_factors, factor_bases):
                x, remainder_x = divmod(divisor + denominator, delta)
                y, remainder_y = divmod(product_of_factors // divisor + denominator, delta)
                if remainder_x or remainder_y or x <= last or y <= x or x % 4 != 1 or y % 4 != 1:
                    continue
                if gcd(x, y) != 1 or any(x % p and y % p for p in required):
                    continue
                yield x
        return

    numerator, denominator = target.as_integer_ratio()
    minimums = {}
    for prime in sorted(required):
        rest, power = denominator, 1
        while rest % prime == 0:
            rest //= prime
            power *= prime
        minimums[prime] = max(prime, power)

    # Each mandatory base gives one factor with an independent row minimum.
    low, maximum = last + 2, int(width * target / (target - 1))
    while low <= maximum:
        candidate = (low + maximum) // 2
        rows = [max(candidate, minimum) for minimum in minimums.values()]
        rows.extend([candidate] * (width - len(required)))
        if numerator * prod(rows) <= denominator * prod(row + 1 for row in rows):
            low = candidate + 1
        else:
            maximum = candidate - 1

    if len(required) < width - 1:
        yield from range(last + 2, maximum + 1, 2)
        return

    for prime, value in minimums.items():
        while value <= maximum:
            if value > last:
                yield value
            value *= prime
    if len(required) == width:
        return

    # A row outside the mandatory bases uses the one spare dyadic unit.
    # Any new odd prime in its successor must cancel from the numerator.
    limit = (maximum + 1) // 2
    products = [1]
    for prime in sorted((required | factor_bases) - {2}):
        additions = []
        power = prime
        while power <= limit and (prime in required or numerator % power == 0):
            additions.extend(value * power for value in products if value * power <= limit)
            power *= prime
        products.extend(additions)
    for odd_part in products:
        row = 2 * odd_part - 1
        if row > last and all(row % prime for prime in required):
            yield row


def residual_components(transfer):
    """Enumerate the components not descended from the binary origin."""
    required = set(factor_counts(transfer))
    width = transfer.bit_length()
    solutions = []
    visited = 0

    def visit(target, width_left, last, picked, occupied, missing, denominator_primes, numerator_primes):
        nonlocal visited
        visited += 1
        if target == 1:
            if width_left == 0 and not missing:
                solutions.append(picked)
            return
        still_required = missing | denominator_primes
        if target < 1 or width_left == 0 or len(still_required) > width_left:
            return
        for value in residual_values(target, width_left, last, still_required, numerator_primes | denominator_primes):
            if value <= last or value % 2 == 0:
                continue
            cost = twos(value + 1)
            if cost > width_left:
                continue
            if target * Fraction(value, value + 1) == 1:
                p = next(iter(denominator_primes)) if len(denominator_primes) == 1 else None
            else:
                p = prime_power_base(value)
            if p is None or p in occupied or (p in missing and value == p):
                continue
            revised = target * Fraction(value, value + 1)
            new_occupied = occupied | {p}
            if any(revised.denominator % q == 0 for q in new_occupied):
                continue  # no remaining component can provide this factor in its denominator
            possible = denominator_primes | factor_counts((value + 1) >> cost).keys()
            new_denominator_primes = {q for q in possible if revised.denominator % q == 0}
            new_numerator_primes = {q for q in numerator_primes | {p} if revised.numerator % q == 0}
            visit(
                revised, width_left - cost, value, picked + (value,),
                new_occupied, missing - {p}, new_denominator_primes, new_numerator_primes,
            )

    visit(Fraction(2**width, transfer), width, 1, (), set(), required, required, {2})
    return solutions, visited


def binary_forest_bound(transfer, unavailable):
    """Bound a using the binary group's simple-prime forest."""
    factors = factor_counts(transfer)
    bases = tuple(factors)
    target = Fraction(transfer, 2**(transfer.bit_length() - 1))
    stack = [(2, Fraction(1), (), tuple(factors.values()))]
    upper = Fraction(0)
    visited = greatest_horizon = 0
    while stack:
        last, abundance, roots, remaining = stack.pop()
        tail_cost = 2 * len(roots) + 8 + 2 * sum(remaining)
        horizon = int(2 * tail_cost / (1 - abundance / target)) + 1
        assert horizon <= MAX_HORIZON, (transfer, unavailable, last, horizon)
        greatest_horizon = max(greatest_horizon, horizon)
        upper = max(upper, abundance / (1 - Fraction(tail_cost, horizon)))
        visited += 1
        if horizon <= last:
            continue
        for size in range(len(roots) + 1):
            for children in combinations(roots, size):
                children_product = prod(children)
                for charge in product(*(range(count + 1) for count in remaining)):
                    odd_part = children_product * prod(p**e for p, e in zip(bases, charge))
                    if 2 * odd_part > horizon + 1:
                        continue
                    first_shift = max(1, ((last + 1) // odd_part).bit_length())
                    successor = odd_part << first_shift
                    while successor <= horizon + 1:
                        p = successor - 1
                        successor *= 2
                        if p in unavailable or not helpers.could_be_prime(p):
                            continue
                        weight = abundance * Fraction(p + 1, p)
                        if weight < target:
                            new_roots = tuple(q for q in roots if q not in children) + (p,)
                            new_remaining = tuple(count - spent for count, spent in zip(remaining, charge))
                            stack.append((p, weight, new_roots, new_remaining))

    ratio = upper / (target - upper)
    max_a = (ratio.numerator // ratio.denominator).bit_length() - 1
    assert max_a <= MAX_A, (transfer, unavailable, max_a)
    return max_a, visited, greatest_horizon


def binary_group(a, transfer, unavailable):
    """Follow the entire seed, stopping when it transfers to a residual prime."""
    remaining = factor_counts(transfer).copy()
    simple = set()
    frontier = [2**a + 1]
    width = 0
    while frontier:
        factors = factor_counts(frontier.pop())
        width += factors.get(2, 0)
        for p, e in factors.items():
            if p == 2:
                continue
            if p in remaining:
                remaining[p] -= e
                if remaining[p] < 0:
                    return None
            elif e != 1 or p in unavailable or p in simple:
                return None
            else:
                simple.add(p)
                frontier.append(p + 1)
    if any(remaining.values()) or width != a - (transfer.bit_length() - 1):
        return None
    return simple


def upper_abundance(width, forced_repeated, forced_simple, unavailable, forbid_simple):
    """Allow each remaining prime maximum abundance for its 2-adic cost."""
    spare = width - len(forced_repeated) - sum(twos(p + 1) for p in forced_simple)
    weights = [Fraction(1)] + [Fraction(0)] * spare
    cutoff = 200
    for p in range(3, cutoff + 1, 2):
        if p in forced_repeated or p in forced_simple or p in unavailable:
            continue
        if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)):
            continue
        options = [(1, Fraction(p*p + 1, p*p))]
        if not forbid_simple(p):
            options.append((twos(p + 1), Fraction(p + 1, p)))
        updated = weights.copy()
        for spent, abundance in enumerate(weights):
            for cost, factor in options:
                if spent + cost <= spare:
                    updated[spent + cost] = max(updated[spent + cost], abundance * factor)
        weights = updated
    upper = max(
        abundance * Fraction(cutoff + 1, cutoff)**(spare - spent)
        for spent, abundance in enumerate(weights)
    )
    upper *= prod(Fraction(p**e + 1, p**e) for p, e in forced_repeated.items())
    return upper * prod(Fraction(p + 1, p) for p in forced_simple)


def verify_low_exponents():
    expected_groups = {7: [(129, set())],
                       8: [(129, {257}), (257, set())],
                       9: [(135, {19}), (513, set())]}
    for a, expected in expected_groups.items():
        groups = [
            (transfer, group) for transfer in range(MAX_TRANSFER + 2, 2**a + 2, 2)
            if (group := binary_group(a, transfer, set())) is not None
        ]
        assert groups == expected

    # Transfer 129 forces repeated 3 and 43 with six cost units left.
    per_unit = Fraction(14, 13)
    assert Fraction(8, 7) < per_unit**3 and Fraction(12, 11) < per_unit**2
    assert Fraction(10, 9) * Fraction(1850, 1849) * Fraction(6, 5) * per_unit**5 < Fraction(256, 129)

    # Transfer 257 at a=8 first forces simple 3 and 5.
    target = Fraction(512, 257)
    for blocked in (3, 5):
        assert upper_abundance(9, {257: 2}, set(), set(), lambda p: p == blocked) < target
    # Once 5 supplies 3, no second simple prime can be 2 mod 3.
    for blocked in (7, 13):
        assert upper_abundance(
            9, {257: 2}, {3, 5}, set(), lambda p: p % 3 == 2 or p == blocked
        ) < target
    # Simple 3, 5, 7, 13 and repeated 257 leave room for at most one component.
    # Its required value is 257*(257^e+1)/(3*257^e-257), decreasing with e>=2.
    assert Fraction(257, 3) > 85
    assert Fraction(257 * (257**2 + 1), 3 * 257**2 - 257) < 86
    assert Fraction(128, 65) * Fraction(257**2 + 1, 257**2) < target

    assert upper_abundance(8, {3: 3, 5: 2}, set(), {19}, lambda p: False) < Fraction(256, 135)
    assert upper_abundance(10, {3: 3, 19: 2}, set(), set(), lambda p: False) < Fraction(1024, 513)


def verify():
    all_solutions = []
    component_states = forest_states = max_horizon = seed_checks = 0
    for transfer in range(3, MAX_TRANSFER + 1, 2):
        candidates, visited = residual_components(transfer)
        component_states += visited
        for residual in candidates:
            unavailable = {prime_power_base(w) for w in residual}
            if residual == (7, 13, 25):
                # The separate sole-core certificate excludes 5^2 for every a.
                closure = helpers.forced_closure(5, 2)
                assert closure is not None
                assert all(helpers.exact_solution(5, 2, a) is None for a in range(1, 4))
                assert helpers.exclude_large_a(5, 2, closure)[0] > 0
                continue
            max_a, visited, horizon = binary_forest_bound(transfer, unavailable)
            forest_states += visited
            max_horizon = max(max_horizon, horizon)
            for a in range(transfer.bit_length() - 1, max_a + 1):
                seed_checks += 1
                simple = binary_group(a, transfer, unavailable)
                if simple is None:
                    continue
                n = 2**a * prod(simple) * prod(residual)
                numerator = (2**a + 1) * prod(p + 1 for p in simple) * prod(w + 1 for w in residual)
                assert numerator == 2 * n
                all_solutions.append((transfer, n))
    assert all_solutions == [(3, 90)], all_solutions
    print(f"Residual enumeration: {component_states} states for all {(MAX_TRANSFER - 1) // 2} transfers.")
    print(f"Binary forest enumeration: {forest_states} states; greatest horizon {max_horizon}.")
    print(f"Checked {seed_checks} full seeds. Solutions by transfer: {all_solutions}.")
    verify_low_exponents()
    print("No other solutions with a <= 9 and a repeated odd prime.")


if __name__ == "__main__":
    verify()
