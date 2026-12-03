#!/usr/bin/env python3
"""Replay the restriction to pure powers of two for the 3^13 core."""

from fractions import Fraction
import os
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT.parents[1]
CORE = {5, 7, 13, 17, 19, 103, 617, 398581}
FIRST = {11, 47, 127, 751}
SECOND = {23, 31, 47, 61, 367}


def prefix_replay():
    prefix = run_path(str(RESULTS / "cyclotomic/q3-e11-charge2-check.py"))
    prefix["run"]()
    visits, surviving = prefix["enumerate_prefixes"](CORE)
    assert (visits, len(surviving)) == (108, 16)
    assert sum(FIRST <= s for s in surviving) == 5
    assert sum(SECOND <= s for s in surviving) == 11
    assert all(FIRST <= s or SECOND <= s for s in surviving)


def core_replay():
    factor = run_path(str(ROOT.parent / "e19-fermat/replay.py"))["factor"]
    supplies = factor(3**13 + 1)
    ordinary = {p for p in supplies if p > 3}
    queue = list(ordinary)
    while queue:
        for p in factor(queue.pop() + 1):
            supplies.append(p)
            if p > 3:
                assert p not in ordinary
                ordinary.add(p)
                queue.append(p)
    assert ordinary == CORE
    assert supplies.count(3) == 4 and supplies.count(2) == 15


def gap_replay(directory):
    source = ROOT / "packet_gap.cpp"
    prefix = os.environ.get("GMP_PREFIX")
    flags = [f"-I{prefix}/include", f"-L{prefix}/lib"] if prefix else []
    binary = Path(directory) / "packet_gap"
    subprocess.run(
        [os.environ.get("CXX", "c++"), "-O3", "-std=c++20", *flags,
         str(source), "-lgmpxx", "-lgmp", "-o", str(binary)],
        check=True,
    )
    cases = [
        ((55, 6, 2187, 2048, *sorted(FIRST)), 239562, 61),
        ((55, 6, 2187, 2048, *sorted(SECOND)), 1, 2),
        ((60, 5, 19683, 16384), 2567160, 63),
    ]
    for (width, charge, numerator, denominator, *excluded), nodes, bits in cases:
        args = (13, width, 5_000_000, 0, 1, 0, charge, numerator, denominator, *excluded)
        result = subprocess.run(
            [str(binary), *map(str, args)], check=True, capture_output=True, text=True,
        )
        expected = f"proved nodes={nodes} splits=0 max_bits={bits}"
        assert result.stdout.splitlines()[-1] == expected
        print(expected, flush=True)


if __name__ == "__main__":
    prefix_replay()
    core_replay()
    assert Fraction(2, 2**56 + 1) + Fraction(2, 2**120) < Fraction(1, 2**55)
    assert Fraction(8, 2**64) + Fraction(2, 2**100) < Fraction(1, 2**60)
    assert Fraction(16, 2**65 + 1) + Fraction(2, 2**100) < Fraction(1, 2**60)
    with TemporaryDirectory() as directory:
        fermat = run_path(str(ROOT.parent / "e11-fermat/replay.py"))
        fermat["replay_fermat_divisors"](directory)
        gap_replay(directory)
    print("3^13 large v2(a) restriction passed")
