"""Ordered residual replay for the simple pair (17, 37) at input 641²."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
TWO_SIMPLE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-two-simple.py'))
ONE_SIMPLE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-sixteen.py'))
SEED = 641
FIXED = {17: 1, 37: 1, 3: 2, 5: 2, 11: 2}
TARGET = Fraction(2**19, SEED**2)
ABUNDANCE = TWO_SIMPLE['abundance']


@cache
def prime_sieve(binary_size):
    limit = 1 << binary_size
    sieve = bytearray(b'\x01') * limit
    sieve[0:2] = b'\x00\x00'
    for prime in range(2, isqrt(limit - 1) + 1):
        if sieve[prime]:
            start = prime**2
            sieve[start::prime] = b'\x00' * (((limit - 1 - start) // prime) + 1)
    return tuple(p for p in range(3, limit, 2) if sieve[p])


def tail_candidates(target, width, last, required, prime_support):
    if width == 1:
        value = 1 / (target - 1)
        if value.denominator == 1:
            yield value.numerator
        return

    # For two rows x<y and target N/M, (x(N-M)-M)(y(N-M)-M)=NM.
    numerator, denominator = target.as_integer_ratio()
    delta = numerator - denominator
    product = numerator * denominator
    limit = isqrt(product)
    divisors = [1]
    for prime in sorted(prime_support):
        new_divisors = []
        power = prime
        while product % power == 0 and power <= limit:
            new_divisors.extend(d * power for d in divisors if d * power <= limit)
            power *= prime
        divisors.extend(new_divisors)
    for divisor in divisors:
        left, r = divmod(divisor + denominator, delta)
        right, s = divmod(product // divisor + denominator, delta)
        if r or s or not last < left < right or left % 4 != 1 or right % 4 != 1:
            continue
        if gcd(left, right) == 1 and all(left % p == 0 or right % p == 0 for p in required):
            yield left


def bounded_successor_factors(value, known, new_places):
    result = Counter()
    for prime in known:
        while value % prime == 0:
            value //= prime
            result[prime] += 1
    if value == 1:
        return result
    if new_places == 0:
        return None

    for prime in prime_sieve(isqrt(value).bit_length()):
        if prime**2 > value:
            break
        if value % prime:
            continue
        new_places -= 1
        while value % prime == 0:
            value //= prime
            result[prime] += 1
        if value == 1:
            return result
        if new_places == 0:
            return None
    result[value] += 1
    return result


def least_five_mod_eight_row(last, forbidden, incoming, floors):
    lower_bound = max(last + 1, 61**3)
    for prime in (5, 13, 29, 37, 53):
        if prime in forbidden:
            continue
        exponent = max(3, floors.get(prime, 2), incoming[prime])
        exponent += 1 - exponent % 2
        value = prime**exponent
        while value <= last:
            value *= prime**2
        lower_bound = min(lower_bound, value)
    return lower_bound


def visible_row_bounds(starts, last, occupied, incoming, exponent_floors, baseline_floor, missing_parity):
    row_floors = {p: p**e for p, e in starts.items()}
    if baseline_floor is None and not missing_parity:
        return tuple(row_floors.values())
    obligations = []
    if baseline_floor is not None:
        obligations.append((1, baseline_floor))
    if missing_parity:
        obligations.append((5, least_five_mod_eight_row(last, occupied, incoming, exponent_floors)))
    optional_floors = []
    for residue, floor in obligations:
        matching = (p for p in row_floors if p % 8 == residue)
        prime = max(matching, key=row_floors.__getitem__, default=None)
        if prime is None:
            optional_floors.append(floor)
        else:
            row_floors[prime] = max(row_floors[prime], floor)
    return (*row_floors.values(), *optional_floors)


def branch(fixed, exponent_floors, factor, first_exponent=ONE_SIMPLE['first_exponent'],
           relaxed_row=None, known_successor=None, anonymous_row=None, discrete_relaxation=False,
           *, anonymous_minimum_prime=1, relaxed_return_floors=None,
           visible_one_mod_eight_floor=None, visible_parity=False, anonymous_prime_filter=None,
           additional_relaxed_rows=None, required_visible_floor=None):
    assert relaxed_row is not None or (known_successor is None and anonymous_row is None)
    assert not discrete_relaxation or (relaxed_row is not None and anonymous_row is None)
    assert anonymous_row is not None or anonymous_minimum_prime == 1
    assert anonymous_row is not None or anonymous_prime_filter is None
    additional_relaxed_rows = additional_relaxed_rows or {}
    assert not additional_relaxed_rows or (relaxed_row is not None and not discrete_relaxation)
    if relaxed_return_floors is not None:
        assert relaxed_row is not None and anonymous_row is None
        minimum_total, first_return, second_return = relaxed_return_floors
        assert 0 < minimum_total <= relaxed_row[1] and 0 < first_return <= second_return
    supplied = Counter(TWO_SIMPLE['incoming_for'](fixed, factor)) + Counter(known_successor or {})
    target = TARGET / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    if visible_parity:
        assert relaxed_row is None or relaxed_row[0] % 8 == 1
        assert anonymous_row is None or anonymous_row[1] % 8 == 0
        assert all(p % 8 == 1 for p in additional_relaxed_rows)
        odd_numerator, remainder = divmod(target.numerator, 2**(19 - len(fixed)))
        assert remainder == 0 and odd_numerator % 2 == target.denominator % 2 == 1
        target_odd_parity = odd_numerator * target.denominator % 4 == 3

    def eligible_anonymous_base(prime):
        return (prime >= anonymous_minimum_prime and prime % anonymous_row[1] == 1
                and (anonymous_prime_filter is None or anonymous_prime_filter(prime)))
    ratio = Fraction(1)
    if relaxed_row is not None:
        # Consume this base's place, retaining only certified outgoing
        # supplies, and vary its contribution between 1 and its abundance cap.
        prime, minimum_exponent = relaxed_row
        assert prime not in fixed
        ratio = ABUNDANCE(prime**minimum_exponent)
        assert not additional_relaxed_rows.keys() & (fixed.keys() | {prime})
        ratio *= prod(ABUNDANCE(p**e) for p, e in additional_relaxed_rows.items())
        if anonymous_row is not None:
            minimum_value, _ = anonymous_row
            assert all(not eligible_anonymous_base(p) for p in
                       (supplied.keys() - fixed.keys() - {prime}) | additional_relaxed_rows.keys())
            assert all(p**e < minimum_value or not eligible_anonymous_base(p)
                       for p, e in fixed.items())
            ratio *= ABUNDANCE(minimum_value)
        target /= ratio
        fixed = fixed | {p: float('inf') for p in additional_relaxed_rows.keys() | {prime}}
    visits = largest_limit = 0

    def visit(remaining, width, last, occupied, incoming, chosen, numerator_primes, denominator_primes,
              anonymous_prime, ratio, one_mod_eight_seen):
        nonlocal visits, largest_limit
        visits += 1
        missing_returns = (minimum_total - incoming[relaxed_row[0]] if relaxed_return_floors is not None else 0)
        # A nonzero callback result requires one remaining visible row of at
        # least that value. A nonzero result with no remaining row rejects.
        extra_floor = (required_visible_floor(anonymous_prime, incoming, width)
                       if required_visible_floor is not None else 0)
        missing_baseline = visible_one_mod_eight_floor is not None and not one_mod_eight_seen
        missing_parity = visible_parity and sum(value % 8 == 5 for value in chosen) % 2 != target_odd_parity
        if missing_baseline + missing_parity > width:
            return
        if width == 0 and (missing_returns > 0 or extra_floor):
            return
        if discrete_relaxation:
            upper = remaining * ratio
            if upper <= 1:
                return
            if width == 0:
                if remaining > 1:
                    return
                omitted = 1 / (upper - 1)
                if omitted.denominator != 1:
                    return
                value = omitted.numerator
                while value % relaxed_row[0] == 0:
                    value //= relaxed_row[0]
                assert value != 1, (remaining, upper, chosen, omitted)
                return
            if remaining <= 1:
                # With other rows still needed, the omitted contribution is
                # strictly below the upper endpoint. Raise its exponent floor
                # until its largest permitted contribution is below that bound.
                value = (1 / (ratio - 1)).numerator
                while ratio >= upper:
                    value *= relaxed_row[0]
                    ratio = ABUNDANCE(value)
                remaining = upper / ratio
        elif relaxed_row is not None:
            if width == 0:
                assert not remaining <= 1 <= remaining * ratio, chosen
                return
            # The next-value bound needs a lower endpoint above 1. Treat
            # a wider interval here as an inconclusive replay.
            assert remaining > 1, (remaining, width, chosen)
        elif remaining == 1:
            assert width != 0 or incoming != occupied, chosen
            return
        if remaining < 1 or width <= 0:
            return

        mandatory = {p: e for p, e in incoming.items() if p not in occupied}
        optional_count = width - len(mandatory)
        if optional_count < 0:
            return
        saturated = {p for p, e in occupied.items() if incoming[p] == e}
        modulus = prod(p for p in saturated if p in (3, 5, 13))

        def least_exponent(prime):
            floor = max(exponent_floors.get(prime, 2), mandatory.get(prime, 2))
            return first_exponent(prime, floor, modulus)

        starts = {p: least_exponent(p) for p in mandatory}
        if None in starts.values():
            return
        row_floors = visible_row_bounds(starts, last, occupied, incoming, exponent_floors,
                                       visible_one_mod_eight_floor if missing_baseline else None, missing_parity)
        if len(row_floors) > width:
            return
        limit = ONE_SIMPLE['next_limit'](remaining, width, last, row_floors)
        largest_limit = max(largest_limit, limit)
        if missing_returns > 0:
            patterns = ((first_return,),) if missing_returns == 1 else ((second_return,), (first_return, first_return))
            bound = max(ONE_SIMPLE['next_limit'](remaining, width, last, pattern)
                        for pattern in patterns if len(pattern) <= width)
            limit = min(limit, bound)
        if extra_floor:
            limit = min(limit, ONE_SIMPLE['next_limit'](remaining, width, last, (extra_floor,)))
        if limit <= last:
            return
        possible_recipients = (mandatory.keys() | occupied.keys()) - saturated
        anonymous_open = anonymous_row is not None and anonymous_prime is None

        def try_value(value, prime, exponent):
            if not last < value <= limit or value % 4 != 1 or prime in occupied:
                return
            if exponent < max(2, incoming[prime], exponent_floors.get(prime, 2)):
                return
            successor = (value + 1) // 2
            if any(successor % p == 0 for p in saturated):
                return
            rest = remaining / ABUNDANCE(value)
            if relaxed_row is not None:
                if rest * ratio < 1:
                    return
            elif rest < 1 or ((rest == 1) != (width == 1)):
                return
            # With no unassigned base slot, the successor has to factor
            # entirely over nonsaturated known recipients. More generally
            # stop factoring as soon as the remaining places are all used.
            successors = bounded_successor_factors(successor, possible_recipients,
                                                   optional_count - (prime not in mandatory) + anonymous_open)
            if successors is None:
                return
            extra = incoming + successors
            occupied_next = occupied | {prime: exponent}
            if any(extra[p] > e for p, e in occupied_next.items()):
                return
            designations = (anonymous_prime,)
            if anonymous_open:
                # If a tried row supplies the anonymous base, designate it
                # at its first appearance among the visible successors.
                designations += tuple(p for p in successors if p not in possible_recipients
                                      and p not in occupied_next and eligible_anonymous_base(p))
            for designation in designations:
                next_rows = occupied_next if designation is None else occupied_next | {designation: float('inf')}
                if len(extra.keys() - next_rows.keys()) > width - 1:
                    continue
                visit(rest, width - 1, value, next_rows, extra, (*chosen, value),
                      {p for p in numerator_primes | {prime} if rest.numerator % p == 0},
                      {p for p in denominator_primes | successors.keys() if rest.denominator % p == 0},
                      designation, ratio, one_mod_eight_seen or (visible_one_mod_eight_floor is not None
                                                                 and prime % 8 == 1
                                                                 and value >= visible_one_mod_eight_floor))

        if relaxed_row is None and width <= 2:
            for value in tail_candidates(remaining, width, last, mandatory, numerator_primes | denominator_primes):
                powers = factor(value)
                if len(powers) == 1:
                    ((prime, exponent),) = powers.items()
                    try_value(value, prime, exponent)
            return

        if optional_count:
            primes = (p for p in prime_sieve(isqrt(limit).bit_length()) if p <= isqrt(limit) and p not in occupied)
            candidates = ((p, least_exponent(p)) for p in primes)
        else:
            candidates = starts.items()
        for prime, exponent in candidates:
            if exponent is None:
                continue
            step = 2 if prime % 4 == 3 else 1
            value = prime**exponent
            while value <= limit:
                try_value(value, prime, exponent)
                exponent += step
                value *= prime**step

    numerator_primes = set(factor(target.numerator)) if relaxed_row is None else set()
    denominator_primes = set(factor(target.denominator)) if relaxed_row is None else set()
    visit(target, 19 - len(fixed) - (anonymous_row is not None), 1, fixed, supplied, (),
          numerator_primes, denominator_primes, None, ratio, False)
    return visits, largest_limit


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    binary = run_path(str(DIRECTORY / 'erdos1052-small-binary-transfer.py'))
    TWO_SIMPLE['verify']()
    print('Checking the branch without 13 squared.', flush=True)
    visits, limit = branch(FIXED | {19: 2}, {7: 4, 13: 3}, binary['factor_counts'])
    assert visits == 369 and limit == 183_595_588
    print(f'No residual when 13 is not squared: {visits} states, largest bound {limit:,}.')
    print('Checking the branch with 13 squared.', flush=True)
    visits, limit = branch(FIXED | {13: 2}, {7: 4}, binary['factor_counts'])
    assert visits == 353_532 and limit == 37_712_643_526_508
    print(f'No residual when 13 is squared: {visits:,} states, largest bound {limit:,}.')


if __name__ == '__main__':
    verify()
