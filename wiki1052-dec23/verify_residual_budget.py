"""Replay all 441 transfer tests in reverse, with a higher fixed-point scale."""

from check_residual_budget import N, CASES
from pathlib import Path
from sympy import primerange


def run():
    # Generate primes independently, omit dominated squares and use two arrays.
    scale = 10**22
    m = [0] * (N + 1)
    for skip, taken in CASES:
        tables = []
        for p in primerange(7, 52202):
            rows = []
            if (
                p % 3 == 1
                and p not in skip
                and not any((p + 1) % q == 0 and p != 2 * q - 1 for q in taken)
            ):
                t = 1
                while (p + 1) % (2 ** (t + 1)) == 0:
                    t += 1
                rows.append((t, p))
            if not rows or rows[0][0] > 1:
                rows.append((1, p * p))
            tables.append(rows)
        best = [scale] * (N + 1)
        for rows in reversed(tables):
            old = best
            best = best.copy()
            for t, x in rows:
                for i in range(t, N + 1):
                    best[i] = max(best[i], (old[i - t] * (x + 1) - 1) // x + 1)
        m = [max(a, b) for a, b in zip(m, best)]
    ans = [
        j
        for j in range(1, 442)
        if m[(5**j).bit_length() - 1] * (5 ** (j + j % 2) + 1) * 5**j
        < (scale * 5 ** (j + j % 2) << (5**j).bit_length())
    ]
    assert ans == list(
        map(
            int,
            Path(__file__)
            .with_name("residual_budget.log")
            .read_text()
            .splitlines()[-1]
            .split(),
        )
    )
    print("independent agreement", len(ans), m[-1])


run()
