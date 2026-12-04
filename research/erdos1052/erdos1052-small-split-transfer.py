"""Replay small genuinely split transfers with nonsplit full primaries."""

from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
RESIDUAL = run_path(str(DIRECTORY / "erdos1052-small-binary-transfer.py"))
PRIMARY = run_path(str(DIRECTORY / "erdos1052-primary-chain-terminal-probe.py"))
factor_counts = RESIDUAL["factor_counts"]
primary_factor = PRIMARY["primary_factor"]
MAX_HORIZON = 10**13
LEDGER_25 = (25, (7, 13, 25))
LEDGER_125 = (125, (79, 157, 313, 625))


def binary_bound(transfer, residual):
    unavailable = frozenset(primary_factor(row)[0] for row in residual)
    transfer_factors = factor_counts(transfer)
    primes = tuple(transfer_factors)
    target = Fraction(transfer, 2 ** (transfer.bit_length() - 1))
    stack = [(2, Fraction(1), (), tuple(transfer_factors.values()), unavailable, False)]
    cap, visits, largest = forest_cap(target, primes, stack)
    return binary_exponent_bound(cap, target), visits, largest


def binary_exponent_bound(cap, target):
    maximum = cap / (target - cap)
    return (maximum.numerator // maximum.denominator).bit_length() - 1


def possible_rows(last, horizon, odd, charge, ledger_25, allow_exception):
    shift = max(1, ((last + 1) // odd).bit_length())
    if ledger_25:
        shift += shift % 2 != 1 - charge
    successor = odd << shift
    while successor <= horizon + 1:
        yield successor - 1, False
        successor <<= 2 if ledger_25 else 1
    if allow_exception:
        row = 6 * odd - 1
        if last < row <= horizon and row % 8 == 1:
            yield row, True


def forest_cap(target, primes, stack, *, ledger_25=False):
    cap, visits, largest = Fraction(1), 0, 0
    while stack:
        last, abundance, heads, remaining, occupied, exception_available = stack.pop()
        visits += 1
        charge = 2 * len(heads) + 8 + 2 * sum(remaining)
        horizon = int(2 * charge / (1 - abundance / target)) + 1
        assert horizon <= MAX_HORIZON, (target, last, horizon)
        largest = max(largest, horizon)
        cap = max(cap, abundance / (1 - Fraction(charge, horizon)))
        if horizon <= last:
            continue
        for size in range(len(heads) + 1):
            for children in combinations(heads, size):
                child_product = prod(children)
                for spent in product(*(range(units + 1) for units in remaining)):
                    if ledger_25 and spent[0] > 1:
                        continue
                    odd = child_product * prod(p**e for p, e in zip(primes, spent))
                    for row, exceptional in possible_rows(
                        last, horizon, odd, spent[0], ledger_25, exception_available and bool(children),
                    ):
                        factor = primary_factor(row)
                        if factor is None or factor[0] in occupied:
                            continue
                        updated = abundance * Fraction(row + 1, row)
                        if updated < target:
                            new_heads = tuple(head for head in heads if head not in children)
                            if not exceptional:
                                new_heads += (row,)
                            new_remaining = tuple(left - used for left, used in zip(remaining, spent))
                            stack.append((row, updated, new_heads, new_remaining,
                                          occupied | {factor[0]}, exception_available and not exceptional))
    return cap, visits, largest


def complete_seed(a, transfer, residual):
    remaining = factor_counts(transfer).copy()
    unavailable = {primary_factor(row)[0] for row in residual}
    occupied, rows, cost = set(), [], 0
    frontier = [2**a + 1]
    while frontier:
        factors = factor_counts(frontier.pop())
        cost += factors.get(2, 0)
        for prime, exponent in factors.items():
            if prime == 2:
                continue
            if prime in remaining:
                remaining[prime] -= exponent
                if remaining[prime] < 0:
                    return None
            elif prime in occupied or prime in unavailable:
                return None
            else:
                occupied.add(prime)
                row = prime**exponent
                rows.append(row)
                frontier.append(row + 1)
    if any(remaining.values()) or cost != a + 1 - transfer.bit_length():
        return None
    number = 2**a * prod(rows) * prod(residual)
    assert (2**a + 1) * prod(row + 1 for row in rows + list(residual)) == 2 * number
    return number


def verify_transfer_25():
    transfer, residual = LEDGER_25
    no_small_terminals = Fraction(16, 15) * Fraction(64, 63) * Fraction(192, 191)
    assert Fraction(25, 18) * no_small_terminals < Fraction(50, 33) < Fraction(400, 257)
    assert no_small_terminals < Fraction(32, 29) < Fraction(4, 3)
    assert no_small_terminals < Fraction(640, 545) < Fraction(640, 481) < Fraction(4, 3)
    assert Fraction(256, 145) > Fraction(25, 16)
    assert [h for h in range(4) if (2 ** (2*h + 1) + 2 ** (h + 1) + 1) % 5 == 0] == [0, 3]
    assert pow(2, 28, 29) == 1 and pow(2, 14, 29) != 1 and pow(2, 4, 29) != 1
    target = Fraction(75, 64)
    for exception_available, expected in ((False, 3407), (True, 6341)):
        start = [(2, Fraction(1), (), (2,), frozenset({3, 5, 7, 13}), exception_available)]
        cap, visits, horizon = forest_cap(target, (5,), start, ledger_25=True)
        assert (visits, horizon) == (expected, 464174153480)
        assert binary_exponent_bound(cap, target) == 34
    for a in range(4, 35):
        if a % 4 != 2:
            assert complete_seed(a, transfer, residual) is None, (a, transfer, residual)

    chain_failures = (
        (4, 13), (1, 11), (0, 7), (0, 23), (5, 137), (0, 7), (1, 11),
        (2, 5), (0, 7), (0, 47), (0, 31), (0, 7), (0, 233), (2, 5),
        (0, 7), (0, 31), (0, 223), (0, 7), (1, 47), (0, 431), (0, 7),
        (1, 11), (0, 127), (0, 7), (3, 59), (0, 23),
    )
    for h, (j, prime) in zip(range(4, 56, 2), chain_failures, strict=True):
        row = 2 ** (j + 1) * (2**h - 1) + 1
        assert primary_factor(prime) == (prime, 1) and row % prime == 0
        while row % prime == 0:
            row //= prime
        assert row > 1

    print("Transfer 25 ledger excluded in all three dyadic cases.")


def verify():
    if not __debug__:
        raise RuntimeError("Run without Python optimization.")
    found, special = [], []
    residual_visits = forest_visits = horizon = seeds = 0
    for transfer in range(3, 212, 2):
        residuals, visits = RESIDUAL["residual_components"](transfer)
        residual_visits += visits
        for residual in residuals:
            if (transfer, residual) in (LEDGER_25, LEDGER_125):
                special.append((transfer, residual))
                continue
            maximum, visits, largest = binary_bound(transfer, residual)
            forest_visits += visits
            horizon = max(horizon, largest)
            for a in range(max(1, transfer.bit_length() - 1), maximum + 1):
                seeds += 1
                number = complete_seed(a, transfer, residual)
                if number is not None:
                    found.append((transfer, number))
    assert found == [(3, 90)], found
    assert special == [LEDGER_25, LEDGER_125], special
    print(f"Residual states: {residual_visits}. Full-primary forest states: {forest_visits}.")
    print(f"Largest horizon: {horizon}. Exact seeds checked: {seeds}.")
    verify_transfer_25()
    replay_125 = run_path(str(DIRECTORY / "erdos1052-split-transfer-125.py"))
    found.append((125, replay_125["verify"]()))
    print(f"Solutions: {found}.")


if __name__ == "__main__":
    verify()
