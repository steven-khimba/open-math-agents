#!/usr/bin/env python3
"""Independent checks and lifting ranks for the degree-16 residual scan."""

from functools import reduce
from math import gcd
from pathlib import Path

P = 23
N = 16


def parse_poly(text):
    assert len(text) % 2 == 0
    return [int(text[i:i + 2]) for i in range(0, len(text), 2)]


def trim(poly):
    while poly and poly[-1] % P == 0:
        poly.pop()
    return poly


def gcd_degree(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        inv = pow(b[-1] % P, -1, P)
        while len(a) >= len(b):
            q = a[-1] * inv % P
            offset = len(a) - len(b)
            for i, x in enumerate(b):
                a[offset + i] = (a[offset + i] - q * x) % P
            trim(a)
        a, b = b, a
    return len(a) - 1


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def power(a, exponent):
    out = [1]
    for _ in range(exponent):
        out = mul(out, a)
    return out


def rank_mod(rows):
    matrix = [[x % P for x in row] for row in rows]
    rank = 0
    for column in range(len(matrix[0]) if matrix else 0):
        pivot = next((r for r in range(rank, len(matrix))
                      if matrix[r][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inv = pow(matrix[rank][column], -1, P)
        matrix[rank] = [x * inv % P for x in matrix[rank]]
        for r in range(len(matrix)):
            if r != rank and matrix[r][column]:
                q = matrix[r][column]
                matrix[r] = [(x - q * y) % P
                             for x, y in zip(matrix[r], matrix[rank])]
        rank += 1
    return rank


def lift_ranks(f, d):
    w = mul(power(f, 2), power(d, 3))
    positions = [*range(1, N), *range(3 * N + 1, 4 * N + 1)]
    assert len(w) == 4 * N + 1
    assert all((w[i] - int(i == 4 * N)) % P == 0 for i in positions)
    f_base = mul(f, power(d, 3))
    d_base = mul(power(f, 2), power(d, 2))
    columns = []
    for j in range(1, len(f)):
        columns.append([2 * f_base[i-j] % P if j <= i < j+len(f_base) else 0
                        for i in positions])
    for j in range(1, len(d)):
        columns.append([3 * d_base[i-j] % P if j <= i < j+len(d_base) else 0
                        for i in positions])
    matrix = [list(row) for row in zip(*columns)]
    rhs = [((int(i == 4*N) - w[i]) // P) % P for i in positions]
    augmented = [row + [value] for row, value in zip(matrix, rhs)]
    return len(columns), rank_mod(matrix), rank_mod(augmented)


def support_period(*polys):
    support = [i for poly in polys for i, x in enumerate(poly) if i and x]
    return reduce(gcd, support)


def main():
    path = Path(__file__).with_name("dec16-degree16-residual.log")
    pairs, counts, total = [], {}, None
    for line in path.read_text().splitlines():
        fields = line.split()
        if fields[0] == "pair":
            _, n, d, f, odd = fields
            assert int(n) == N
            pairs.append((int(d), parse_poly(f), parse_poly(odd)))
        elif fields[0] == "count":
            _, n, d, value = fields
            assert int(n) == N
            counts[int(d)] = int(value)
        else:
            assert fields[:2] == ["total", str(N)]
            total = int(fields[2])
    expected = {4: 4, 6: 0, 8: 0, 10: 0, 12: 0,
                14: 0, 16: 2, 18: 0, 20: 0}
    assert counts == expected and total == len(pairs) == 6
    for index, (odd_degree, f, d) in enumerate(pairs, 1):
        assert len(f)-1 == 2*N - 3*odd_degree//2
        assert len(d)-1 == odd_degree and gcd_degree(f, d) == 0
        columns, rank, augmented = lift_ranks(f, d)
        assert rank == augmented == columns
        period = support_period(f, d)
        exponent_gcd = gcd(2*N, period)
        assert exponent_gcd > 1
        print(f"pair={index} d={odd_degree} rank={rank}/{columns} "
              f"aug={augmented} period={period} exponent_gcd>={exponent_gcd}")
    print("counts", " ".join(f"d{d}={counts[d]}" for d in sorted(counts)))
    print("classification: all 6 residual pairs are imprimitive")
    print("conditional conclusion: no minimal fixed algebraic branch of degree 16")


if __name__ == "__main__":
    main()
