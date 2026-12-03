"""Replay selected bounds for the two largest remaining seventh leaves."""

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import re
import subprocess
from sys import argv, executable

HERE = Path(__file__).resolve().parent
P = 2**61 - 1
CHARGED = 3 * 2**55 - 1
M31 = 2**31 - 1
R = F(19683, 16384)
TERMINAL_FLOOR = 84657701406932872530
CUTOFF = 3000000000000000000
FLOORS = {(11, 23, 31): ("A", 1472), (11, 31, 47): ("C", 6122)}
work = Path(argv[1]).resolve()
solver = Path(argv[2]).resolve()
mode = argv[3] if len(argv) > 3 else "upper"
assert mode in ("upper", "equal", "middle", "charged", "charged-next")
charged = mode in ("charged", "charged-next")
if charged:
    divisors = {2:3, 4:19, 6:523, 8:3, 12:5, 16:31, 18:1481, 22:5,
                24:7, 32:3, 36:17, 44:3, 46:283}
    for multiplier in range(2, 48, 2):
        if multiplier in divisors:
            divisor = divisors[multiplier]
            assert 1 < divisor < multiplier*CHARGED-1 and (multiplier*CHARGED-1) % divisor == 0
        else:
            assert any(multiplier % p == 0 for p in (5, 7, 13, 17, 19))
    assert (CHARGED + 1) % 9 != 0
splits = (0, 500, 1000, 2000, 5000, 6300, 7000, 10000, 30000, 100000,
          500000, 1048576, M31)
groups = defaultdict(set)
with (work / "remaining-tuples.out").open() as source:
    next(source)
    for line in source:
        row = tuple(map(int, line.split()))
        if charged:
            in_band = row[-2] >= M31 if mode == "charged" else 524287 < row[-2] < M31
            if row[-1] == CHARGED and in_band:
                groups[row[:3], row[-2], row[-2], row[-2]].add(row[:6])
            continue
        if row[-1] != P:
            continue
        if mode == "upper" and row[-2] > M31:
            groups[row[:3], row[-2], row[-2], row[-2]].add(row[:6])
        elif mode == "equal" and row[-2] == M31:
            edges = splits if row[:3] == (11, 23, 31) else tuple(
                edge for edge in splits if edge not in (6300, 7000)
            )
            a, b = next((a, b) for a, b in zip(edges, edges[1:]) if a < row[4] <= b)
            groups[row[:3], M31, a, b].add(row[:6])
        elif mode == "middle" and 524287 < row[-2] < M31:
            if row[:3] == (11, 23, 31) and row[-2] == 786431:
                edges = (0, 500, 5000, 10000, M31)
                a, b = next((a, b) for a, b in zip(edges, edges[1:]) if a < row[4] <= b)
            else:
                a = b = row[-2]
            groups[row[:3], row[-2], a, b].add(row[:6])

expected = {"upper": (428, 545, 13), "equal": (174, 154, 22),
            "middle": (152, 133, 11), "charged": (322, 328, 11),
            "charged-next": (70, 59, 4)}[mode]
assert sum(len(rows) for (shape, _, _, _), rows in groups.items() if shape == (11, 23, 31)) == expected[0]
assert sum(len(rows) for (shape, _, _, _), rows in groups.items() if shape == (11, 31, 47)) == expected[1]
assert len(groups) == expected[2]

for (shape, sixth, a, b), rows in sorted(groups.items()):
    name, multiplier = FLOORS[shape]
    label = f"sixth {sixth}" if a == b else f"fifth ({a},{b}]"
    stem = f"m61-{mode}-sixth-{name}-{sixth}-{a}-{b}"
    removed, budget = (CHARGED, 7) if charged else (P, 8)
    if charged:
        multiplier = 48
    initial_bits = 56 if charged else 58
    tuples = work / (stem + ".tuples")
    with tuples.open("w") as file:
        print("leaves", len(rows), file=file)
        for row in sorted(rows):
            print(*row, file=file)
    frontier = work / (stem + ".frontier")
    with frontier.open("w") as out:
        subprocess.run([executable, str(HERE / "check_fermat_e13_six_frontier.py"),
                        "4000", str(initial_bits), str(tuples), "enumerate", "13", "projection"],
                       stdout=out, check=True)
    with frontier.open() as file:
        for _ in range(3):
            next(file)
        count = int(next(file).split()[-1])
    leaf_gain = F(removed + 1, removed)
    parent_cap = F(multiplier * removed, multiplier * removed - 2)
    high = R / leaf_gain
    low = (R - F(1, 2**128)) / (leaf_gain * parent_cap)
    assert low > R - F(1, 2**initial_bits)
    log = work / (stem + ".out")
    with log.open("w") as out:
        result = subprocess.run(
            [str(solver), str(frontier), str(CUTOFF), "63", "0", str(count),
             str(2**61), str(budget), str(high), str(low)], stdout=out,
        )
    final_line = log.read_text().splitlines()[-1]
    matches = re.fullmatch(r"Cutoff .* nodes ([0-9]+) unfinished ([0-9]+)", final_line)
    assert matches and result.returncode in (0, 1)
    nodes, unfinished = map(int, matches.groups())
    assert result.returncode == bool(unfinished)
    print(name, label, "tuples", len(rows), "checkpoints", count,
          "states", nodes, "endpoints", unfinished, flush=True)
    if unfinished:
        result = subprocess.check_output(
            [executable, str(HERE / "check_fermat_e13_six_seed_band.py"), str(log),
             "63", "13", str(CUTOFF), str(high), str(low)], text=True,
        )
        match = re.fullmatch(
            r"tested (\d+) closed (\d+) nodes (\d+) largest required floor (\d+) safe height \d+\n",
            result,
        )
        assert match
        tested, closed, local_states, floor = map(int, match.groups())
        assert tested == closed == unfinished and floor <= TERMINAL_FLOOR
        print("local endpoints", closed, "states", local_states, "floor", floor, flush=True)
