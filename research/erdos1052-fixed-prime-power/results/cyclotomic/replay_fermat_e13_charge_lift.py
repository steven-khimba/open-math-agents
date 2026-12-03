"""Run shifted six-leaf annuli and lift endpoints back to exact Fermat gain."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
import re
import subprocess
from sys import argv, executable

import check_fermat_e13_six_seed_band as band

HERE = Path(__file__).resolve().parent
R = F(19683, 16384)
H = 84657701406932872530
CUTOFF = 3000000000000000000
CORE = frozenset((5, 7, 13, 17, 19, 103, 617, 398581))


@cache
def charge(p):
    z, result = p + 1, 0
    while z % 3 == 0:
        z //= 3
        result += 1
    return result


def factors(n):
    answer = {}
    trial = 2
    while trial * trial <= n:
        while n % trial == 0:
            answer[trial] = answer.get(trial, 0) + 1
            n //= trial
        trial += 1
    if n > 1:
        answer[n] = 1
    return answer


@cache
def parent_floor(p):
    for multiplier in range(2, 10000, 2):
        if any(q > 3 and (power != 1 or q in CORE) for q, power in factors(multiplier).items()):
            continue
        if band.candidate(multiplier*p - 1):
            return multiplier
    return 10000


def restore_prefix(gain, path, active, budget, last, counters):
    """Try every restored branch segment below the projected prefix boundary."""
    counters[0] += 1
    if counters[0] > 10000:
        return False
    if gain >= R:
        return True

    # The restored path might stop below the boundary. All other future
    # ordinary vertices must then be above the boundary.
    if not band.close(gain, tuple(sorted(active + (path,))), budget, last) or band.largest > H:
        return False

    for size in range(len(active) + 1):
        for children in combinations(active, size):
            ordinary_product = path * prod(children)
            for spent in range(budget + 1):
                shift = 2 * ordinary_product * 3**spent
                while shift - 1 <= last:
                    parent = shift - 1
                    if parent not in CORE and parent not in active and band.candidate(parent):
                        reduced = tuple(q for q in active if q not in children)
                        if not restore_prefix(gain*F(parent+1, parent), parent, reduced,
                                              budget-spent, last, counters):
                            return False
                    shift *= 2
    return True


def lift(log, leaf, expected):
    endpoints = calls = largest = 0
    with log.open() as source:
        for line in source:
            if not line.startswith("Unresolved"):
                continue
            endpoints += 1
            labels, suffix = line.split(" open ")
            fixed = tuple(map(int, labels.split(" fixed ")[1].split()))
            active_text, suffix = suffix.split(" remaining charge ")
            budget, gain = suffix.split(" gain ")
            active = tuple(map(int, active_text.split()))
            assert len(fixed) == 6 and leaf not in active and leaf not in fixed
            band.configure(bits=82, profile=13)
            counters = [0]
            assert restore_prefix(F(gain)*F(leaf+1, leaf), leaf, active, int(budget),
                                  max(4000, *active), counters), labels.strip()
            calls += counters[0]
            largest = max(largest, band.largest)
    assert endpoints == expected
    return calls, largest


def check_group(work, solver, leaf, name, tuples):
    multiplier = parent_floor(leaf)
    leaf_gain = F(leaf + 1, leaf)
    parent_cap = F(multiplier*leaf, multiplier*leaf - 2)
    high = R / leaf_gain
    low = (R - F(1, 2**128)) / (leaf_gain * parent_cap)
    bits = 1
    while low >= R - F(1, 2**(bits + 1)):
        bits += 1
    assert low >= R - F(1, 2**bits)
    stem = f"charge-lift-{leaf}-{name}"
    tuple_input = work / (stem + ".tuples")
    with tuple_input.open("w") as out:
        print("leaves", len(tuples), file=out)
        for row in sorted(tuples):
            print(*row, file=out)
    frontier = work / (stem + ".frontier")
    with frontier.open("w") as out:
        subprocess.run(
            [executable, str(HERE / "check_fermat_e13_six_frontier.py"), "4000", str(bits),
             str(tuple_input), "enumerate", "13", "projection"], stdout=out, check=True,
        )
    with frontier.open() as source:
        count = int([next(source) for _ in range(4)][3].split()[-1])
    log = work / (stem + ".out")
    with log.open("w") as out:
        result = subprocess.run(
            [str(solver), str(frontier), str(CUTOFF), "63", "0", str(count), str(2**61),
             str(8-charge(leaf)), str(high), str(low)], stdout=out,
        )
    tail = log.read_text().splitlines()[-1]
    matches = re.fullmatch(r"Cutoff .* nodes ([0-9]+) unfinished ([0-9]+)", tail)
    assert matches and result.returncode in (0, 1)
    states, endpoints = map(int, matches.groups())
    assert result.returncode == bool(endpoints)
    calls, floor = lift(log, leaf, endpoints)
    print(leaf, name, "tuples", len(tuples), "parent multiplier", multiplier,
          "checkpoints", count, "states", states, "endpoints", endpoints,
          "restored states", calls, "required floor", floor, flush=True)


def main():
    work, solver, source = (Path(arg).resolve() for arg in argv[1:4])
    least, most = map(int, argv[4:6])
    groups = defaultdict(set)
    names = {(11, 23, 31): "A", (11, 31, 47): "C"}
    with source.open() as data:
        next(data)
        for line in data:
            row = tuple(map(int, line.split()))
            if least <= charge(row[-1]) <= most:
                groups[row[-1], names[row[:3]]].add(row[:6])
    assert sum(map(len, groups.values())) == {(3, 4): 434, (2, 2): 716}[least, most]
    for (leaf, name), tuples in sorted(groups.items()):
        check_group(work, solver, leaf, name, tuples)


if __name__ == "__main__":
    main()
