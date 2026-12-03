"""Check the charge ceiling with ninth 131071 and tenth 2305843009213693951."""

import argparse
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).parent
LEAVES = (23, 31, 47, 127, 383, 8191, 131071, 2305843009213693951)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker-dir", type=Path)
    shared = ROOT.parent / "tenth2147483647" / "audit.py"
    audit = run_path(str(shared))["audit"]
    audit(parser.parse_args().checker_dir, root=ROOT, leaves=LEAVES,
          stages=((50, 64, 73, 67),), census=9569)
