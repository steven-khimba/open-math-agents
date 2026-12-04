"""Certify the binary forests and remaining seeds at split transfer 125."""

from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path
from subprocess import run


DIRECTORY = Path(__file__).parent
SMALL = run_path(str(DIRECTORY / "erdos1052-small-split-transfer.py"))
RESIDUAL = (79, 157, 313, 625)
WALL = 146361946186458562560000


def rows_for(odd, last, horizon, exceptional, seed_parent):
    cost = max(1, ((last + 1) // odd).bit_length())
    if exceptional and seed_parent:
        candidate = 2 * odd - 1
        if last < candidate <= horizon and candidate % 16 == 1:
            yield candidate
        return
    if not exceptional:
        cost += cost % 2 != int(odd % 3 == 1)
    successor = odd << cost
    while successor <= horizon + 1:
        yield successor - 1
        successor <<= 1 if exceptional else 2


def forest_search(target, units, *, three_row=0, seed_parent=False, upper=None):
    cap, visits, largest = Fraction(1), 0, 0
    unavailable = frozenset({3, 5, 79, 157, 313})
    stack = [(2, Fraction(1), (), units, unavailable, bool(three_row))]
    while stack:
        last, abundance, heads, remaining, occupied, marker = stack.pop()
        visits += 1
        assert abundance < target
        tail = 2 * len(heads) + 8 + 2 * remaining
        if marker and (not seed_parent or three_row == 9):
            tail += 2  # The omitted 3-child can leave an unseen extra terminal.
        horizon = int(tail * (1 if upper else 2) / (1 - abundance / target)) + 1
        assert horizon <= 10**13, (target, last, horizon)
        largest = max(largest, horizon)
        if upper:
            last = max(last, int(abundance / (upper - abundance)))
        else:
            cap = max(cap, abundance / (1 - Fraction(tail, horizon)))
        for count in range(len(heads) + 1):
            for children in combinations(heads, count):
                child_product = prod(children)
                for spent in range(remaining + 1):
                    odd = child_product * 5**spent
                    options = [(False, odd)]
                    if marker and (children or not seed_parent or three_row == 9):
                        options.append((True, odd * three_row))
                    for exceptional, odd_part in options:
                        for row in rows_for(odd_part, last, horizon, exceptional, seed_parent):
                            factor = SMALL["primary_factor"](row)
                            if factor is None or factor[0] in occupied:
                                continue
                            base = factor[0]
                            if exceptional and seed_parent:
                                odd_order = (base - 1) // ((base - 1) & -(base - 1))
                                if pow(2, 4 * odd_order, base) == 1:
                                    continue
                            updated = abundance * Fraction(row + 1, row)
                            if updated >= (upper if upper else target):
                                continue
                            next_heads = tuple(head for head in heads if head not in children)
                            if not exceptional or not seed_parent:
                                next_heads += (row,)
                            stack.append((row, updated, next_heads, remaining - spent,
                                          occupied | {base}, marker and not exceptional))
    return cap, visits, largest


def verify():
    if not __debug__:
        raise RuntimeError("Run without Python optimization.")
    by_seed = Fraction(375, 256)
    by_nine = Fraction(225, 128)
    cases = (
        (by_seed, 3, 0, False, 3679, 462080451988, 34),
        (by_nine, 2, 0, False, 88, 207, 3),
        (by_seed, 3, 3, True, 4084, 462080451988, 34),
        (by_nine, 2, 9, True, 256, 296, 3),
        (by_nine, 1, 9, False, 421, 332, 4),
    )
    for target, units, row, root, expected_visits, expected_horizon, expected_bound in cases:
        cap, visits, horizon = forest_search(target, units, three_row=row, seed_parent=root)
        assert (visits, horizon, SMALL["binary_exponent_bound"](cap, target)) == (
            expected_visits, expected_horizon, expected_bound,
        ), (target, units, row, root, visits, horizon, cap)

    no_three = Fraction(4, 3) * Fraction(16, 15) * Fraction(64, 63) * Fraction(192, 191)
    ordinary = Fraction(10, 9) ** 2
    assert no_three * ordinary * Fraction(365, 364) < Fraction(125, 66)
    assert no_three * ordinary * Fraction(18, 17) < Fraction(500, 257)
    assert no_three * ordinary < Fraction(25, 13)
    middle, radius = Fraction(5, 4), Fraction(1, 2**40)
    assert forest_search(middle - radius, 1, upper=middle)[1:] == (515, 717803391196)
    assert forest_search(middle, 1, upper=middle + radius)[1:] == (515, 699536032358)
    for a in range(1, 35):
        if a % 4 != 2:
            assert SMALL["complete_seed"](a, 125, RESIDUAL) is None
    replay = run(["gp", "-fq", str(DIRECTORY / "erdos1052-split-transfer-125.gp")],
                 capture_output=True, text=True, check=True)
    assert not replay.stderr and replay.stdout.splitlines() == [f"18 {WALL}", "41 seeds"], replay
    print(f"Transfer 125: all phases close; sole solution {WALL}.")
    return WALL


if __name__ == "__main__":
    verify()
