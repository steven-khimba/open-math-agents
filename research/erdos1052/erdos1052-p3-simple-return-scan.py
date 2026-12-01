"""Exact local scan for the p=3 simple-third-row residual equations."""

import argparse


def vfactor(n: int, p: int) -> tuple[int, int]:
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10_000)
    args = parser.parse_args()
    hits = []
    required_return_hits = []
    for e in range(3, args.limit, 2):
        n = pow(3, e) + 5
        t, r = vfactor(n, 2)
        z, odd = vfactor(r + 1, 2)
        v, cofactor = vfactor(odd, 3)
        if cofactor == 1:
            hit = (e, t - 2, z, v)
            hits.append(hit)
            if v > 0:
                required_return_hits.append(hit)
    print(f"odd exponents checked: {(args.limit - 2) // 2}")
    print(f"3-smooth successor hits: {hits}")
    print(f"hits with required return v>0: {required_return_hits}")


if __name__ == "__main__":
    main()
