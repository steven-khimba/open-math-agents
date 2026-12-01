#!/usr/bin/env python3
"""Finite diagnostic scan for three repeated residual rows of cost >= 2.

This is not a proof: it searches bounded base/exponent parameters for the
necessary closed-support equations described in the accompanying audit.
"""

from sympy import factorint, isprime


def v2(n: int) -> tuple[int, int]:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c, n


def mersenne_primes(limit: int) -> list[int]:
    return [p for p in range(3, limit + 1, 4) if isprime(p) and ((p + 1) & p) == 0]


def main() -> None:
    base_limit = 10_000
    exponent_primes = (3, 5, 7)
    candidates = []
    for p in mersenne_primes(base_limit):
        # q+1 = 2^c p^alpha, including alpha=0 (a second Mersenne prime).
        for alpha in range(0, 9):
            pa = p**alpha
            for c in range(2, 24):
                q = (1 << c) * pa - 1
                if not (p < q <= base_limit and isprime(q)):
                    continue
                for f in exponent_primes:
                    h = (q**f + 1) // (q + 1)
                    fac = factorint(h)
                    # The only permitted supports are p and one new prime r.
                    other = [x for x in fac if x != p]
                    if len(other) != 1:
                        continue
                    r = other[0]
                    if not (q < r and r % 4 == 3):
                        continue
                    d, odd = v2(r + 1)
                    odd_fac = factorint(odd)
                    if d >= 2 and set(odd_fac).issubset({p, q}) and len(odd_fac) <= 1:
                        candidates.append((p, q, r, alpha, c, f, fac, d, odd_fac))

    print(f"bounded candidates: {len(candidates)}")
    for row in candidates:
        print(row)


if __name__ == "__main__":
    main()
