"""Restrict a six-leaf frontier for the top two M61 seventh-leaf cases."""

from fractions import Fraction
from math import prod
from pathlib import Path
import sys

M61 = 2**61 - 1
TARGET = Fraction(4782969, 4194304)
PARENT_MULTIPLIER = 4352


def annulus_frontier(rows, frontier, bounds, third, above_m31):
    triplet = (17, 47, third)
    eligible = [r for r in rows if r[:3] == triplet and r[-1] == M61]
    levels = sorted({r[-2] for r in eligible}, reverse=True)
    if above_m31:
        levels = [p for p in levels[2:] if p > 2**31 - 1]
    else:
        levels = levels[:2]
    selected = {r[:-1] for r in eligible if r[-2] in levels}
    upper = TARGET * M61 / (M61 + 1)
    lower = upper - Fraction(1, 2**128) - 2*TARGET / (PARENT_MULTIPLIER*M61 - 2)
    assert lower > TARGET - Fraction(1, 2**60)
    bounds.write_text(f"{upper}\n{lower}\n")

    clipped = []
    pending_count = 0
    with frontier.open() as initial:
        header = [next(initial).rstrip() for _ in range(4)]
        for row in initial:
            fixed = tuple(map(int, row.split(" leaves ", 1)[1].split(" charge ", 1)[0].split()))
            prefix, options = row.rsplit(" pending", 1)
            gain = Fraction(prefix.split(" gain ", 1)[1])
            tails = []
            for option in options.strip().split(";"):
                tail = tuple(map(int, option.split(","))) if option else ()
                if fixed + tail in selected and gain * prod(Fraction(q+1, q) for q in tail) < upper:
                    tails.append(option)
            if tails:
                clipped.append(prefix + " pending " + ";".join(tails))
                pending_count += len(tails)

    print(*header[:3], f"prefix checkpoints {len(clipped)}", *clipped, sep="\n")
    print("first leaves", triplet, "sixth levels", levels, "tuples", len(selected),
          "rows", len(clipped), "pending alternatives", pending_count, file=sys.stderr)


if __name__ == "__main__":
    leaves, frontier, bounds = map(Path, sys.argv[1:4])
    with leaves.open() as source:
        next(source)
        rows = [tuple(map(int, line.split())) for line in source if line.strip()]
    annulus_frontier(rows, frontier, bounds, int(sys.argv[4]), "--above-m31" in sys.argv[5:])
