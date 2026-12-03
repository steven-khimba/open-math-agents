"""Generate candidates for the five-leaf gain-gap replay for 3^19."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import prod
from pathlib import Path
from runpy import run_path
import sys

with redirect_stdout(StringIO()):
    mandatory = run_path(str(Path(__file__).with_name("check_fermat_e19_mandatory_leaves.py")))

target = mandatory["LANE"] - Fraction(1, 2**60)
prime_candidate = mandatory["survives_compositeness_tests"]
path_cap = mandatory["path_cap"]
bound_next_leaf = mandatory["bound_next_leaf"]
roots = []
for charge in range(14):
    for bits in range(1, 48):
        p = 2**bits * 3**charge - 1
        if p > 2**47:
            break
        if p >= 17 and p not in mandatory["CORE"] and prime_candidate(p):
            roots.append((p, charge))
roots.sort()

print("Candidate five-leaf tuples for 3^19")
count = 0
for second, second_charge in ((47, 1), (53, 3)):
    initial = ((17, 2), (second, second_charge))
    third_bound = bound_next_leaf(initial)
    for third, third_charge in roots:
        if not second < third < third_bound:
            continue
        fourth_bound = bound_next_leaf(initial + ((third, third_charge),))
        for fourth, fourth_charge in roots:
            if not third < fourth < fourth_bound:
                continue
            prefix = (17, second, third, fourth)
            gain = prod(path_cap(p, 6) for p in prefix)
            spent = 2 + second_charge + third_charge + fourth_charge
            for fifth, fifth_charge in roots:
                if fifth > fourth and spent + fifth_charge <= 13 and gain * path_cap(fifth, 6) >= target:
                    print(*prefix, fifth)
                    count += 1
print(count, "tuples", file=sys.stderr)
assert count == 182
