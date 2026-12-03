"""Generate candidate leaf tuples for exactly six leaves in the pure 3^19 branch."""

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


def uniform_cap(p):
    return Fraction(p + 1, p - 1)


leaves = []
for charge in range(14):
    for bits in range(1, 63):
        p = 2**bits * 3**charge - 1
        if p > 2**62:
            break
        if p >= 17 and p not in mandatory["CORE"] and prime_candidate(p):
            leaves.append((p, charge))
leaves.sort()
caps = {p: path_cap(p, 6) for p, _ in leaves}
print("Candidate six-leaf tuples for 3^19")
count = 0
for second, second_charge in ((47, 1), (53, 3)):
    initial = ((17, 2), (second, second_charge))
    third_bound = bound_next_leaf(initial)
    for third, third_charge in leaves:
        if not second < third < third_bound:
            continue
        fourth_bound = bound_next_leaf(initial + ((third, third_charge),))
        for index, (fourth, fourth_charge) in enumerate(leaves):
            if not third < fourth < fourth_bound:
                continue
            prefix = (17, second, third, fourth)
            gain = prod(caps[p] for p in prefix)
            spent = 2 + second_charge + third_charge + fourth_charge
            for fifth_index in range(index + 1, len(leaves)):
                fifth, fifth_charge = leaves[fifth_index]
                if fifth > 2**44 or gain * uniform_cap(fifth)**2 < target:
                    break
                if spent + fifth_charge > 13:
                    continue
                five_gain = gain * caps[fifth]
                for sixth_index in range(fifth_index + 1, len(leaves)):
                    sixth, sixth_charge = leaves[sixth_index]
                    if five_gain * uniform_cap(sixth) < target:
                        break
                    if spent + fifth_charge + sixth_charge <= 13 and five_gain * caps[sixth] >= target:
                        print(*prefix, fifth, sixth)
                        count += 1
print(count, "tuples", file=sys.stderr)
