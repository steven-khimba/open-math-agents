#!/usr/bin/env python3
"""Replay the three-arm finite Fermat exclusions with GMP."""

import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CASES = [
    (1, 0, 215, 1), (2, 1, 210, 1), (3, 1, 199, 1), (4, 1, 191, 1),
    (1, 0, 244, 19), (1, 0, 181, 31), (1, 0, 204, 37), (1, 0, 240, 43),
    (1, 0, 207, 61), (1, 0, 183, 73),
]


def replay():
    walk = run_path(str(ROOT / "fermat-e11-high-spine.py"))
    closures = walk["closures"](100)
    products = walk["side_sets"](closures, 100)
    admissible = {
        product for product, roots in products.items()
        if all(5 not in closures[p][0] or 19 in closures[p][0] for p in roots)
    }
    assert admissible == {d for charge, mode, _, d in CASES if charge == 1 and mode == 0}

    prefix = os.environ.get("GMP_PREFIX")
    flags = [f"-I{prefix}/include", f"-L{prefix}/lib"] if prefix else []
    with TemporaryDirectory() as temporary:
        binary = Path(temporary) / "fermat-three-arms"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-O3", "-std=c++20", *flags,
             str(ROOT / "fermat-three-arms.cpp"), "-lgmpxx", "-lgmp",
             "-o", str(binary)],
            check=True,
        )
        def verify(case):
            charge, mode, precision, sides = case
            result = subprocess.run(
                [str(binary), str(charge), str(mode), str(precision), "2000000", str(sides)],
                check=True, capture_output=True, text=True,
            )
            assert result.stdout.splitlines()[-1] == f"{precision} 0 0"
            print(f"charge={charge} sides={sides} precision={precision} survivors=0", flush=True)

        with ThreadPoolExecutor(max_workers=4) as executor:
            list(executor.map(verify, CASES))


if __name__ == "__main__":
    replay()
