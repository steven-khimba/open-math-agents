"""Replay exact binary exclusions for odd, 3-free transfers of mantissa below 4/3."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
from runpy import run_path


DIRECT_SEED_LIMIT = 32
DEFAULT_LIMIT = 250_000
REPLAY_TOTALS = {DEFAULT_LIMIT: (29_126, 24_279), 1_000_000: (116_508, 96_972)}
ONE_RETURN_GAPS = {
    2: (7, 13, 17, 29, 31, 53, 59, 61),
    4: (17, 31, 61),
    8: (17, 37, 41),
    16: (5, 17, 19, 37),
    32: (17, 37),
}
ONE_RETURN_CUTOFF = 24


@cache
def factor_counts(n):
    factors = {}
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if n > 1:
        factors[n] = 1
    return factors


@cache
def fermat_index(p):
    """Return k if the odd prime p divides 2^k+1 for a power of two k."""
    order = (p - 1) & -(p - 1)
    if pow(2, order, p) != 1:
        return None
    while order > 1 and pow(2, order // 2, p) == 1:
        order //= 2
    return order // 2


def subtract_initial_factors(k, budget):
    remaining = budget.copy()
    captured = 1
    for p, exponent in budget.items():
        if fermat_index(p) != k:
            continue
        residue = pow(2, k, p ** (exponent + 1)) + 1
        while residue % p == 0:
            residue //= p
            remaining[p] -= 1
            captured *= p
        if remaining[p] < 0:
            return None
    # In a valid case the omitted Fermat factors are all 1 modulo 3.
    return remaining if captured % 3 == 2 else None


def seed_closure(seed, budget, mantissa):
    """Check a seed divisor and return its remaining transfer, cost and simple rows."""
    pending = [seed]
    seen = set()
    remaining = budget.copy()
    cost = 0
    abundance = Fraction(1)

    while pending:
        for p, exponent in factor_counts(pending.pop()).items():
            if p == 2:
                cost += exponent
            elif p in budget:
                remaining[p] -= exponent
                if remaining[p] < 0:
                    return None
            else:
                if exponent != 1 or p % 3 != 1 or p in seen:
                    return None
                seen.add(p)
                abundance *= Fraction(p + 1, p)
                if abundance >= mantissa:
                    return None
                pending.append(p + 1)

    return remaining, cost, frozenset(seen)


def close_seed(seed, budget, mantissa):
    """Check a seed divisor and return its remaining transfer and cost."""
    closure = seed_closure(seed, budget, mantissa)
    return None if closure is None else closure[:2]


def deletion_loss(budget, target):
    """Bound deletion loss using distinct eligible suppliers at each repeated base."""
    minimum_vertex = int(1 / (target - 1)) + 1
    loss = Fraction(1)
    for p, exponent in budget.items():
        first = 2 if p % 3 == 1 else 4
        minimum_multiplier = (minimum_vertex + p) // p
        multiplier = first + 6 * max(0, (minimum_multiplier - first + 5) // 6)
        for _ in range(exponent):
            # Skip a bounded number of verified composites. Retaining other
            # composites in this ascending list only weakens the lower bound.
            for _ in range(3):
                vertex = p * multiplier - 1
                if vertex > 10**8 or factor_counts(vertex).get(vertex) == 1:
                    break
                multiplier += 6
            successor = p * multiplier
            loss *= Fraction(successor, successor - 2)
            multiplier += 6
    return loss


def exponent_ceiling(mantissa, inflation, gaps):
    reduced = mantissa / inflation
    bounds = []
    for lower, upper in gaps:
        if reduced > lower and mantissa <= upper:
            power = lower / (reduced - lower)
            # If 2^a < power, this remains a conservative upper bound on a.
            bounds.append(int(power).bit_length() - 1)
    return min(bounds, default=None)


def verify_single_return_gaps(directory):
    pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
    verifier = run_path(str(directory / "erdos1052-semiprime-three-intervals.py"))["verify_gap"]

    def vertices(*args):
        return ((p, children) for p, children in pure["next_vertices"](*args) if p % 3 == 1)

    def possible_prime(p):
        return p % 3 == 1 and pure["could_be_prime"](p)

    for k, primes in ONE_RETURN_GAPS.items():
        for q in primes:
            value = q * ((1 << k) + 1)
            target = Fraction(value, 1 << (value.bit_length() - 1))
            assert 1 < target < Fraction(4, 3)
            lower = target * (1 - Fraction(1, 1 << ONE_RETURN_CUTOFF))
            verifier(lower, target, vertices, possible_prime, base=q)


def survives(transfer, mantissa, gaps):
    budget = factor_counts(transfer)
    width = transfer.bit_length() - 1
    possible_indices = {fermat_index(p) for p in budget if p % 3 == 2}
    for k in sorted(possible_indices - {None}):
        direct_remaining = subtract_initial_factors(k, budget)
        if direct_remaining is None:
            continue
        minimum_a = width
        layer_remaining = direct_remaining
        layer_ceiling = None
        if k <= DIRECT_SEED_LIMIT:
            initial = close_seed((1 << k) + 1, budget, mantissa)
            if initial is None:
                continue
            layer_remaining, cost = initial
            minimum_a += cost
            initial_transfer = prod(p ** (budget[p] - e) for p, e in layer_remaining.items())
            initial_abundance = Fraction(initial_transfer << cost, (1 << k) + 1)
            outside_target = mantissa / initial_abundance
            layer_ceiling = exponent_ceiling(
                outside_target, deletion_loss(layer_remaining, outside_target), gaps
            )
            remaining_primes = [p for p, e in layer_remaining.items() if e]
            if len(remaining_primes) == 1:
                q = remaining_primes[0]
                if layer_remaining[q] == 1 and q in ONE_RETURN_GAPS.get(k, ()):
                    upper = ONE_RETURN_CUTOFF - 1
                    layer_ceiling = upper if layer_ceiling is None else min(upper, layer_ceiling)

        multiplier = max(1, (minimum_a + k - 1) // k)
        minimum_a = k * (multiplier | 1)
        # Direct charges do not require deletion. Indirect charges discovered in
        # the initial closure still require deletion and must remain in this bound.
        maximum_a = exponent_ceiling(mantissa, deletion_loss(direct_remaining, mantissa), gaps)
        if layer_ceiling is not None:
            maximum_a = layer_ceiling if maximum_a is None else min(maximum_a, layer_ceiling)
        if k >= 4 and not any(layer_remaining.values()):
            # Every prime-index layer must spend a unit beyond the initial layer.
            maximum_a = k if maximum_a is None else min(k, maximum_a)
        if maximum_a is None:
            return True
        if maximum_a < minimum_a:
            continue
        if maximum_a > DIRECT_SEED_LIMIT:
            return True
        for a in range(minimum_a, maximum_a + 1, 2 * k):
            closed = close_seed((1 << a) + 1, budget, mantissa)
            if closed is not None:
                unspent, cost = closed
                if not any(unspent.values()) and cost == a - width:
                    return True
    return False


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    args = parser.parse_args()
    directory = Path(__file__).parent
    intervals = run_path(str(directory / "erdos1052-prime-transfer-intervals.py"))
    verify_gap = run_path(str(directory / "erdos1052-pure-prime-layer-gap.py"))["verify_gap"]
    limit_mantissa = Fraction(4, 3)
    gaps = [
        (Fraction(lower, 1000), Fraction(upper, 1000))
        for lower, upper in intervals["NO_THREE_GAPS"]
        if Fraction(lower, 1000) < limit_mantissa
    ]
    for lower, upper in gaps:
        verify_gap(lower, upper, omit_three=True)

    verify_single_return_gaps(directory)

    checked = 0
    unresolved = 0
    for transfer in range(5, args.limit + 1, 2):
        if transfer % 3 == 0:
            continue
        mantissa = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        if mantissa < limit_mantissa:
            checked += 1
            if survives(transfer, mantissa, gaps):
                unresolved += 1

    excluded = checked - unresolved
    print(f"Checked {checked:,} transfers through {args.limit:,}.")
    print(f"Excluded {excluded:,}. Left {unresolved:,} unresolved.")
    if args.limit in REPLAY_TOTALS:
        assert (checked, excluded) == REPLAY_TOTALS[args.limit]


if __name__ == "__main__":
    main()
