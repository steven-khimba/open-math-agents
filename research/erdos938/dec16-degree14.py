#!/usr/bin/env python3
"""Exhaustive 23-adic residual probe for minimal cover degree n=14.

This reuses the reciprocal-factor enumerator whose derivation is recorded in
small-covers.md.  All verification below (gap equations, coprimality, lifting
rank and residual symmetries) is recomputed independently from its output.
"""

from functools import reduce
from math import gcd

from residue_covers import P, count

N = 14


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def power(a, e):
    out = [1]
    for _ in range(e):
        out = mul(out, a)
    return out


def rank_mod(rows, p=P):
    a = [[x % p for x in row] for row in rows]
    if not a:
        return 0
    rank = 0
    for col in range(len(a[0])):
        pivot = next((r for r in range(rank, len(a)) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for r in range(len(a)):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [(x - q * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


def support_gcd(*polys):
    indices = [i for poly in polys for i, x in enumerate(poly) if x and i]
    return reduce(gcd, indices)


def lift_ranks(f, d):
    """Ranks of the linearised gap system and its inhomogeneous lift."""
    w = mul(power(f, 2), power(d, 3))
    positions = [*range(1, N), *range(3 * N + 1, 4 * N + 1)]
    assert len(w) == 4 * N + 1
    assert all((w[i] - int(i == 4 * N)) % P == 0 for i in positions)

    cols = []
    # Include every positive coefficient, including both leading coefficients.
    base_f = mul(f, power(d, 3))
    base_d = mul(power(f, 2), power(d, 2))
    for j in range(1, len(f)):
        cols.append([
            (2 * base_f[i - j]) % P if j <= i < j + len(base_f) else 0
            for i in positions
        ])
    for j in range(1, len(d)):
        cols.append([
            (3 * base_d[i - j]) % P if j <= i < j + len(base_d) else 0
            for i in positions
        ])

    rhs = [((int(i == 4 * N) - w[i]) // P) % P for i in positions]
    matrix = [list(row) for row in zip(*cols)]
    augmented = [row + [b] for row, b in zip(matrix, rhs)]
    return len(cols), rank_mod(matrix), rank_mod(augmented)


def main():
    survivors = []

    def record(n, odd_degree, f, d):
        assert n == N
        survivors.append((odd_degree, tuple(f), tuple(d)))

    counts = {}
    for odd_degree in range(4, 4 * N // 3 + 1, 2):
        before = len(survivors)
        collision_counts = count(N, odd_degree, record)
        assert set(collision_counts) <= {0}
        counts[odd_degree] = len(survivors) - before
        print(f"d={odd_degree:2d} residual_pairs={counts[odd_degree]}")

    assert counts == {4: 4, 6: 0, 8: 1, 10: 0, 12: 0,
                      14: 2, 16: 0, 18: 0}
    assert len(survivors) == 7

    classes = {"reflection": 0, "nonminimal": 0}
    for index, (odd_degree, f, d) in enumerate(survivors, 1):
        columns, rank, augmented_rank = lift_ranks(list(f), list(d))
        assert rank == columns
        # Consistency is only a check on the first lift.  A hypothetical branch
        # supplies all higher lifts; full rank is what gives uniqueness.
        assert augmented_rank == rank

        residual_period = support_gcd(f, d)
        if odd_degree == 4:
            assert f == f[::-1] and d == d[::-1]
            kind = "reflection"
        else:
            assert residual_period > 1
            exponent_gcd = gcd(2 * N, residual_period)
            assert exponent_gcd > 1
            kind = f"nonminimal(gcd>={exponent_gcd})"
            classes["nonminimal"] += 1
        if odd_degree == 4:
            classes["reflection"] += 1

        print(
            f"pair={index} d={odd_degree} rank={rank}/{columns} "
            f"aug={augmented_rank} period={residual_period} class={kind}"
        )

    assert classes == {"reflection": 4, "nonminimal": 3}
    print("classification: 4 reflection pairs, 3 nonminimal pairs")
    print("conditional conclusion: no minimal fixed algebraic branch of degree 14")


if __name__ == "__main__":
    main()
