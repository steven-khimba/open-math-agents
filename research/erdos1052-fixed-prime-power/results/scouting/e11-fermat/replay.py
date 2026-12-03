#!/usr/bin/env python3
"""Replay the three gap certificates and the charge-two prefix check."""

import json
from functools import lru_cache
from math import gcd, isqrt
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
GMP_PREFIX = Path(os.environ.get("GMP_PREFIX", "/opt/homebrew/opt/gmp"))
CASES = (
    ("below", 60, 4, 81, 64, (), 489622),
    ("below", 56, 5, 729, 512, (11, 47, 127, 751), 912080),
    ("below", 54, 5, 729, 512, (23, 31, 47, 61, 367), 87407),
    ("below", 60, 4, 81, 64, (5,), 185993),
    ("above", 60, 4, 81, 64, (5,), 185993),
    ("below", 60, 2, 9, 8, (5,), 175),
    ("above", 60, 2, 9, 8, (5,), 175),
    ("below", 60, 2, 2313, 2048, (257, 43, 11), 1127),
    ("below", 60, 4, 20817, 16384, (257, 43, 11), 1014513),
    ("below", 70, 4, 187353, 131072, (257, 43, 11), 629090),
)


def replay_fermat_divisors(directory):
    data = json.loads((ROOT / "fermat_collision_data.json").read_text())

    @lru_cache(maxsize=None)
    def certify_prime(n):
        if n <= 100_000:
            assert n >= 2 and all(n % d for d in range(2, isqrt(n) + 1)), n
            return
        factors = data["primes"][str(n)]
        assert len({p for p, _, _ in factors}) == len(factors)
        known = 1
        for p, e, a in factors:
            certify_prime(p)
            assert e > 0 and pow(a, n - 1, n) == 1
            assert gcd(pow(a, (n - 1) // p, n) - 1, n) == 1
            known *= p**e
        assert (n - 1) % known == 0 and known > isqrt(n)

    for t_text, row in data["collisions"].items():
        t = int(t_text)
        target = row["prime"]
        certify_prime(target)
        assert target >= 5
        for chain in row["chains"]:
            assert chain
            seed_root = chain[-1]
            assert pow(2, 2**t, seed_root) == seed_root - 1
            for child, parent in zip([target, *chain], chain):
                assert child >= 5 and (parent + 1) % child == 0
                certify_prime(parent)
        if row.get("core"):
            assert (3**11 + 1) % 661 == 0
            assert 662 % 331 == 0 and 332 % 83 == 0 and 84 % target == 0
            for core_prime in (661, 331, 83):
                certify_prime(core_prime)
        else:
            assert len(row["chains"]) == 2
            left, right = row["chains"]
            if left[0] == right[0]:
                assert (left[0] + 1) % (target**2) == 0

    scanner = Path(directory) / "fermat_scan"
    subprocess.run([
        os.environ.get("CXX", "c++"), "-std=c++20", "-O3",
        str(ROOT / "scan_fermat_divisors.cpp"), "-o", str(scanner),
    ], check=True)
    found = subprocess.check_output([str(scanner), "33", "55"], text=True).splitlines()
    assert found == ["36 2748779069441", "38 2917004348489729"], found
    assert set(map(int, data["collisions"])) == {*range(25, 33), 36, 38}
    print("All t=25..32 collisions and both small Fermat divisors at t=33..55 checked.")



def main():
    for check in ("q3-charge-check.py", "q3-e11-charge2-check.py"):
        subprocess.run([sys.executable, str(ROOT / check)], check=True)
    with tempfile.TemporaryDirectory() as directory:
        replay_fermat_divisors(directory)
        binaries = {}
        for direction, source in {"below": "packet_gap.cpp", "above": "packet_gap_above.cpp"}.items():
            binary = Path(directory) / direction
            binaries[direction] = binary
            subprocess.run([
                os.environ.get("CXX", "c++"), "-std=c++20", "-O3",
                f"-I{GMP_PREFIX / 'include'}", f"-L{GMP_PREFIX / 'lib'}",
                str(ROOT / source), "-lgmpxx", "-lgmp", "-o", str(binary),
            ], check=True)
        for direction, exponent, budget, num, den, excluded, nodes in CASES:
            args = (11, exponent, 2_500_000, 0, 1, 0, budget, num, den, *excluded)
            output = subprocess.check_output([str(binaries[direction]), *map(str, args)], text=True).strip()
            assert output.startswith(f"proved nodes={nodes} splits=0 "), output
            print(f"{direction} kappa={exponent}, target={num}/{den}: {output}", flush=True)



if __name__ == "__main__":
    main()
