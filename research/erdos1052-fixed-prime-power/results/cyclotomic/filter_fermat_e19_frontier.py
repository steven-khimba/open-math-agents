"""Restrict a contiguous seven-leaf frontier range to the remaining 3^19 tuples."""

from pathlib import Path
import sys

M61 = 2**61 - 1
TOP_M61_LEVELS = {26388279066623, 79164837199871}

if __name__ == "__main__":
    leaves, frontier = map(Path, sys.argv[1:3])
    first, stop = map(int, sys.argv[3:5])
    extra_m61_cut = "--m31" in sys.argv[5:]
    with leaves.open() as source:
        next(source)
        rows = [tuple(map(int, line.split())) for line in source if line.strip()]
    tuples = {
        row for row in rows
        if row[:3] == (17, 47, 53)
        and not (row[-1] == M61 and
                 (row[-2] in TOP_M61_LEVELS or (extra_m61_cut and row[-2] > 2**31 - 1)))
    }

    clipped = []
    alternatives = 0
    with frontier.open() as source:
        header = [next(source).rstrip() for _ in range(4)]
        assert 0 <= first <= stop <= int(header[3].split()[-1])
        for index, row in enumerate(source):
            if index < first:
                continue
            if index >= stop:
                break
            fixed = tuple(map(int, row.split(" leaves ", 1)[1].split(" charge ", 1)[0].split()))
            prefix, options = row.rsplit(" pending", 1)
            kept = []
            for option in options.strip().split(";"):
                tail = tuple(map(int, option.split(","))) if option else ()
                if fixed + tail in tuples:
                    kept.append(option)
            if kept:
                clipped.append(prefix + " pending " + ";".join(kept))
                alternatives += len(kept)

    print(*header[:3], f"prefix checkpoints {len(clipped)}", *clipped, sep="\n")
    print("original rows", first, stop, "clipped rows", len(clipped),
          "tuples admitted", len(tuples), "pending alternatives", alternatives, file=sys.stderr)
