"""Verify the bit-22 gain gap with at most two charged labels for 3^13."""

import argparse
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).parent
CORE = {5, 7, 13, 17, 19, 103, 617, 398581}
CUT = 2_200_000
TARGET = Fraction(19683, 16384)
GAP_BITS = 22


def charge_cost(valuation):
    # A single label counts once. Valuations above the entire budget cannot occur.
    return int(bool(valuation)) if valuation <= 9 else 3


def audit(checker):
    enumerate_prefixes = run_path(str(ROOT / "q3-e11-charge2-check.py"))["enumerate_prefixes"]
    visits, cuts = enumerate_prefixes(
        CORE, cutoff=CUT, lower=TARGET - Fraction(1, 2**GAP_BITS), upper=TARGET,
        budget=2, charge_cost=charge_cost,
    )
    assert (visits, len(cuts)) == (181, 2)
    assert Fraction(54, 2**28 - 1) + Fraction(1, 2**30) < Fraction(1, 2**GAP_BITS)

    rows = []
    for index, support in enumerate(cuts):
        assert sum(p % 3 == 2 for p in support) == 2
        children = {p for p in support if any(2*p <= q+1 and (q+1) % p == 0 for q in support)}
        gain = prod(Fraction(p+1, p) for p in support)
        rows.append(" ".join(map(str, (index, gain, 0, *sorted(support - children)))))

    with TemporaryDirectory() as work:
        prefixes = Path(work) / "prefixes.txt"
        prefixes.write_text("\n".join(rows) + "\n")
        command = [str(checker.resolve()), str(prefixes),
                   *map(str, (CUT, 10**12, 0, 2_500_000, 0, len(cuts), 13, 7, TARGET, GAP_BITS))]
        result = subprocess.run(command, text=True, capture_output=True, check=True)
        assert result.stdout.strip() == "Range 0 2 visited 8 kept 0 capped 0"

    print("181 prefix nodes, two cuts, eight continuation nodes; bit-22 gap proved.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checker", type=Path)
    audit(parser.parse_args().checker)
