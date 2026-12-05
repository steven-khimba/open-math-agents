#!/usr/bin/env python3
"""Verify the remaining singleton exclusions by their smooth subtree cut."""

import ast
import subprocess
from decimal import Decimal, localcontext
from fractions import Fraction


PRIMES = (2, 3, 5, 7, 11, 13)
CASES = (
    (3, 487, (3, 5, 7, 11, 13)),
    (3, 577, (3, 5, 7, 11, 13)),
    (11, 179, (11,)),
    (11, 557, (11, 13)),
)


def log_unit_bounds(unit):
    """Exact bounds from the first terms of twice the atanh series."""
    z = (unit - 1) / (unit + 1)
    z_squared = z * z
    power = z
    lower = Fraction(0)
    for index in range(300):
        lower += 2 * power / (2 * index + 1)
        power *= z_squared
    return lower, lower + 2 * power / (601 * (1 - z_squared))


def log_bounds(number):
    shift = number.bit_length() - 1
    low_two, high_two = log_unit_bounds(Fraction(2))
    low_unit, high_unit = log_unit_bounds(Fraction(number, 2**shift))
    return shift * low_two + low_unit, shift * high_two + high_unit


def direct_check(root, cap, gap_floor):
    def search(index, odd_part):
        if index == len(odd_primes):
            dyadic_exponent = (root // odd_part).bit_length()
            next_value = odd_part << dyadic_exponent
            assert (next_value - root) * gap_floor >= root
            return
        while odd_part < 2 * root:
            search(index + 1, odd_part)
            odd_part *= odd_primes[index]

    odd_primes = [p for p in PRIMES if 2 < p <= cap]
    search(0, 1)


def candidate_multipliers(primes, gap_floor, budget):
    # LLL proposes integers. All proof checks below use exact rational bounds.
    with localcontext() as context:
        context.prec = 230
        scale = 10**220
        dimension = len(primes)
        logs = [int(Decimal(p).ln() * scale) for p in primes]
        target = (Decimal(gap_floor).ln() + Decimal(budget).ln()) * dimension
        target /= dimension + 1
        weight = int(Decimal(scale) / (target * (1 + Decimal(1)/dimension)).exp())
    rows = [[weight] + [0] * dimension]
    rows.extend([log] + [scale * int(i == j) for j in range(dimension)]
                for i, log in enumerate(logs))
    matrix = ";".join(",".join(map(str, row)) for row in rows)
    program = f"print(Vec(qflll(Mat([{matrix}]),1)[1,]));\n"
    result = subprocess.run(["gp", "-fq"], input=program, text=True,
                            check=True, capture_output=True)
    return sorted({abs(m) for m in ast.literal_eval(result.stdout) if m})


def matrix_rank(rows):
    if not rows:
        return 0
    work = [[Fraction(x) for x in row] for row in rows]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for i in range(rank + 1, len(work)):
            ratio = work[i][column] / work[rank][column]
            if ratio:
                work[i] = [x - ratio * y for x, y in zip(work[i], work[rank])]
        rank += 1
    return rank


def verify_form_bound(cap, gap_floor, budget):
    primes = [p for p in PRIMES if p <= cap]
    bounds = [log_bounds(p) for p in primes]
    constraints = []
    for multiplier in candidate_multipliers(primes, gap_floor, budget):
        row = [round(multiplier * (low + high) / 2) for low, high in bounds]
        error = max(max(abs(multiplier * low - nearest), abs(multiplier * high - nearest))
                    for (low, high), nearest in zip(bounds, row))
        if budget * error + Fraction(2 * multiplier, gap_floor) < 1:
            constraints.append(row)
    assert matrix_rank(constraints) == len(primes)


def lattice_check(q, exponent, root, cap, gap_floor):
    # Absolute sum of the signed coefficients in log((q+1) U/q^e).
    budget = (2 * root).bit_length() + exponent + (q + 1).bit_length()
    verify_form_bound(cap, gap_floor, budget)

def main():
    count = 0
    for q, exponent, caps in CASES:
        root, remainder = divmod(q**exponent + 1, q + 1)
        assert not remainder
        for cap in caps:
            gap_floor = 2 * cap**(cap**2)
            assert root >= gap_floor and q**exponent > gap_floor
            if cap <= 5:
                direct_check(root, cap, gap_floor)
            else:
                lattice_check(q, exponent, root, cap, gap_floor)
            print(f"Excluded q={q}, exponent={exponent}, P={cap}")
            count += 1
    assert count == 13
    for cap, exponent_limit in ((7, 10**7), (11, 10**20), (13, 10**27)):
        # q^e has at most e * P.bit_length() binary digits, up to 1.
        budget = exponent_limit * (cap.bit_length() + 1) + 2
        verify_form_bound(cap, 2 * cap**(cap**2), budget)
        print(f"Every repeated exponent exceeds {exponent_limit} under cap {cap}")


if __name__ == "__main__":
    main()
