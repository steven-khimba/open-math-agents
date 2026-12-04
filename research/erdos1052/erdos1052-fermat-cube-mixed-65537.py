"""Sparse exhaustive replay for one prime and one square supplier at p = 65537."""

from argparse import ArgumentParser
from collections import Counter
from math import isqrt
from pathlib import Path
from runpy import run_path


P = 65537
SEED = P**3
DYADIC_BUDGET = 17


def is_prime(value):
    """Deterministic Miller–Rabin with the 64-bit witness set."""
    assert 0 < value < 2**64
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    odd_part = value - 1
    shift = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        shift += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % value == 0:
            continue
        residue = pow(base, odd_part, value)
        if residue in (1, value - 1):
            continue
        for _ in range(shift - 1):
            residue = residue * residue % value
            if residue == value - 1:
                break
        else:
            return False
    return True


def square_suppliers():
    """Prime bases whose squares are below P³ and pay exactly one copy of P."""
    square_root = isqrt(P - 1)
    assert square_root**2 == P - 1 and is_prime(P)
    for root in (square_root, P - square_root):
        first = root if root % 2 else root + P
        for base in range(first, isqrt(SEED - 1) + 1, 2 * P):
            if is_prime(base) and (base**2 + 1) % P**2:
                yield base


def possible_prime_rows(square, square_base, square_output, seed_output):
    """Generate a superset of feasible prime rows, without a full prime scan."""
    # The largest nonseed upper row, if present, must draw from both donors:
    # either donor's odd residual times the largest seed primary is below y.
    for base, exponent in square_output.items():
        if base == P:
            continue
        primary = base ** (exponent + seed_output.get(base, 0))
        required = base
        while primary * required <= square:
            required *= base
        for successor in range(2 * P * required, SEED + 1, 2 * P * required):
            prime_row = successor - 1
            contribution = required
            rest = successor // required
            while rest % base == 0:
                contribution *= base
                rest //= base
            if primary * contribution > max(square, prime_row):
                yield prime_row

    # With no upper nonseed row the larger donor must be the square.
    # At its cutoff the smaller terminal donor occupies one of two slots.
    # Unless it pays the square's base, just one smaller row could pay the
    # whole square, which is impossible.
    for successor in range(2 * P * square_base, square + 1, 2 * P * square_base):
        yield successor - 1


def prime_power_base(row, integer_nth_root):
    """Return the base and exponent of an odd primary, if it is one."""
    if is_prime(row):
        return row, 1
    exponent = 2
    while 3**exponent <= row:
        base = integer_nth_root(row, exponent)
        if base**exponent == row and is_prime(base):
            return base, exponent
        exponent += 1
    return None


def has_possible_prime_parent_chain(
    prime_row, smaller, larger, certificate, checker
):
    """Follow full payments backwards until they reach a possibly split row."""
    dyadic_cost = checker["dyadic_cost"]
    odd_factors = checker["odd_factors"]
    integer_nth_root = checker["integer_nth_root"]
    forced_upper = certificate["forced_upper"]
    forbidden_receivers = {P, *(base for _, base, _ in forced_upper)}
    fixed_exponents = {smaller[1]: smaller[2], larger[1]: larger[2]}
    fixed_cost = sum(
        dyadic_cost(row)
        for row in (SEED, smaller[0], larger[0], *(row for row, _, _ in forced_upper))
    )

    def search(target, demands, chosen, row_cost):
        if demands.get(target, 0) > 0:
            return True

        # If target is a full prime row, its missing payment cannot split.
        # No unlisted supplier may be in the already replayed upper interval.
        for multiplier in range(2, (larger[0] + 1) // target + 1, 2):
            row = multiplier * target - 1
            primary = prime_power_base(row, integer_nth_root)
            if primary is None:
                continue
            base, exponent = primary
            if base in chosen or base in forbidden_receivers:
                continue
            output = Counter(odd_factors(row + 1))
            if forbidden_receivers.intersection(output):
                continue
            next_demands = demands + output
            next_chosen = chosen | {base: exponent}
            if any(
                next_demands.get(prime, 0) > value
                for prime, value in next_chosen.items()
            ):
                continue
            next_cost = row_cost + dyadic_cost(row)
            if next_cost + len(next_demands.keys() - next_chosen.keys()) > DYADIC_BUDGET:
                continue
            if exponent > 1 or search(base, next_demands, next_chosen, next_cost):
                return True
        return False

    return search(
        prime_row, Counter(dict(certificate["available"])), fixed_exponents, fixed_cost
    )


def replay(check_lower_closure=False):
    checker = run_path(
        str(Path(__file__).with_name("erdos1052-fermat-cube-all-suppliers.py"))
    )
    odd_factors = checker["odd_factors"]
    dyadic_cost = checker["dyadic_cost"]
    replay_pair = checker["replay_pair"]
    seed_output = Counter(odd_factors(SEED + 1))
    seed_primary = max(base**exponent for base, exponent in seed_output.items())
    assert seed_primary < P

    square_bases = sorted(square_suppliers())
    assert len(square_bases) == 32
    reasons = Counter()
    orders = Counter()
    generated_pairs = 0
    survivors = []
    for square_base in square_bases:
        assert square_base > seed_primary
        square = square_base**2
        square_output = Counter(odd_factors(square + 1))
        square_donor = (square, square_base, 2, dyadic_cost(square), square_output)
        candidates = set(
            possible_prime_rows(square, square_base, square_output, seed_output)
        )
        generated_pairs += len(candidates)
        for prime_row in sorted(candidates):
            if prime_row == square_base or (prime_row + 1) % P**2 == 0:
                continue
            if not is_prime(prime_row):
                continue
            assert (prime_row + 1) % P == 0
            prime_donor = (
                prime_row,
                prime_row,
                1,
                dyadic_cost(prime_row),
                Counter(odd_factors(prime_row + 1)),
            )
            smaller, larger = sorted((prime_donor, square_donor))
            orders["square larger" if square > prime_row else "prime larger"] += 1
            reason, certificate = replay_pair(
                P, smaller, larger, seed_output, DYADIC_BUDGET, check_lower_closure=False
            )
            if reason is None and not has_possible_prime_parent_chain(
                prime_row, smaller, larger, certificate, checker
            ):
                reason = "no full parent chain for prime donor"
            if reason is None and check_lower_closure:
                reason, certificate = replay_pair(
                    P, smaller, larger, seed_output, DYADIC_BUDGET
                )
            if reason is None:
                survivors.append((smaller[0], larger[0], certificate))
            else:
                reasons[reason] += 1
    return generated_pairs, orders, reasons, survivors


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full-lower-closure",
        action="store_true",
        help="also run the general lower closure on any surviving pairs",
    )
    arguments = parser.parse_args()
    generated, orders, reasons, survivors = replay(arguments.full_lower_closure)
    print(f"Generated row pairs before primality and valuation checks: {generated}")
    print(f"Prime/square pairs replayed by order: {dict(sorted(orders.items()))}")
    print(f"Rejected pairs: {dict(sorted(reasons.items()))}")
    print(f"Survivors: {survivors}")
    assert not survivors
