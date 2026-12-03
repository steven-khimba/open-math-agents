"""Replay the zero-unspent-charge prefixes outside the pair (23,31)."""

from pathlib import Path
import re
import subprocess
import sys


def charge(p):
    p += 1
    units = 0
    while p % 3 == 0:
        p //= 3
        units += 1
    return units


def main(checker):
    menu = Path(__file__).with_name("leaf-prefix-menu.out")
    rows = [tuple(map(int, row.split()[1:])) for row in menu.read_text().splitlines()
            if row.startswith("six ")]
    probes = [row for row in rows if row[:2] != (23, 31) and sum(map(charge, row)) == 5]
    assert len(probes) == 43
    total = 0
    maximum = 0
    for row in probes:
        args = [str(checker.resolve()), "e11-fermat", "90", "200000", "0", "1", "0",
                *map(str, row)]
        result = subprocess.run(args, text=True, capture_output=True, check=True)
        status = result.stdout.strip()
        match = re.fullmatch(r"proved nodes=(\d+) splits=0 max_bits=\d+", status)
        assert match, (row, status, result.stderr)
        nodes = int(match[1])
        total += nodes
        maximum = max(maximum, nodes)
        print(*row, status)
    print("complete", len(probes), "nodes", total, "maximum", maximum)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
