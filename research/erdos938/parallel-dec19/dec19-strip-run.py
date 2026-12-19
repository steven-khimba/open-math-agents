"""Run the exact rational tangent-strip screen on a contiguous b range.

The strip routine is copied from dec19-strip.py (parallel agent work) and uses
dec19-geometry-screen.py for the interval rows and the brute-force reference.
"""
import argparse
from fractions import Fraction
from math import isqrt
from runpy import run_path
from time import perf_counter

mod = run_path('dec19-geometry-screen.py')
S = 1 << 112


def strip(L, R, start, stop, H):
    X = isqrt((L + R) // 2)
    assert 2 * X * X == L + R and X * X - L < 2 * X - 1 and start >= 2
    hits = []
    lanes = checks = blocks = 0
    for B in range(start, stop + 1, H):
        blocks += 1
        h = min(H - 1, stop - B)
        assert 3 * h <= 2 * B
        F = isqrt((X * S) ** 2 // B**3)
        T = 2 * B * S
        slope = Fraction(-3 * F, T).limit_denominator(H)
        p, q = slope.numerator, slope.denominator
        margin = (2 * S + isqrt(B**3) - 1) // isqrt(B**3)
        rem = (15 * (F + 1) * h * h + 8 * B * B - 1) // (8 * B * B)
        base = 2 * B * q * F
        delta = (-3 * F * q - p * T) * h
        lo = base + min(0, delta) - 2 * B * q * margin
        hi = base + max(0, delta) + 2 * B * q * (margin + rem + 1)
        inv = pow(-p, -1, q)
        for z in range(-(-lo // T), hi // T + 1):
            lanes += 1
            for i in range(z * inv % q, h + 1, q):
                checks += 1
                a = (z + p * i) // q
                v = a * a * (B + i) ** 3
                if L < v < R and v != X * X:
                    hits.append((B + i, a))
    return sorted(hits), blocks, lanes, checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("row")
    parser.add_argument("start", type=int)
    parser.add_argument("stop", type=int)
    parser.add_argument("height", type=int, help="block size H")
    parser.add_argument("--brute", action="store_true",
                        help="compare against brute force on the same range")
    args = parser.parse_args()
    L, R = mod["ROWS"][args.row]
    started = perf_counter()
    hits, blocks, lanes, checks = strip(L, R, args.start, args.stop, args.height)
    print(f"{args.row} [{args.start},{args.stop}] H={args.height} "
          f"blocks={blocks} lanes={lanes} checks={checks} hits={hits} "
          f"seconds={perf_counter()-started:.3f}", flush=True)
    if args.brute:
        started = perf_counter()
        expected = mod["brute"](L, R, args.start, args.stop)
        assert hits == expected, (hits, expected)
        print(f"brute_hits={expected} seconds={perf_counter()-started:.3f} MATCH",
              flush=True)


if __name__ == "__main__":
    main()
