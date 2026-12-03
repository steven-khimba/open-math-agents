"""Generate candidate exactly-seven leaf tuples in the pure 3^19 branch."""

from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import prod
from pathlib import Path
from runpy import run_path
import sys

with redirect_stdout(StringIO()):
    mandatory = run_path(str(Path(__file__).with_name("check_fermat_e19_mandatory_leaves.py")))
target = mandatory["LANE"] - Fraction(1, 2**82)
prime_candidate = mandatory["survives_compositeness_tests"]
path_cap = mandatory["path_cap"]
bound_next_leaf = mandatory["bound_next_leaf"]
requested_charge = int(sys.argv[1]) if len(sys.argv) > 1 else None


def uniform_cap(p):
    return Fraction(p + 1, p - 1)


leaves = []
for charge in range(14):
    for bits in range(1, 62):
        p = 2**bits * 3**charge - 1
        if p > 2**61:
            break
        if p >= 17 and p not in mandatory["CORE"] and prime_candidate(p):
            leaves.append((p, charge))
leaves.sort()
caps = {p: path_cap(p, 6) for p, _ in leaves}
counts = Counter()


def complete(prefix, index, gain, spent):
    if len(prefix) == 7:
        counts[spent] += 1
        if requested_charge is None or requested_charge == spent:
            print(*prefix)
        return
    remaining = 7 - len(prefix)
    for next_index in range(index, len(leaves)):
        p, charge = leaves[next_index]
        if len(prefix) == 4 and p > 2**44:
            break
        if gain * uniform_cap(p)**remaining < target:
            break
        if spent + charge <= 13 and gain * caps[p] * uniform_cap(p)**(remaining-1) >= target:
            complete(prefix + (p,), next_index + 1, gain * caps[p], spent + charge)


print("Candidate seven-leaf tuples for 3^19")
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
            complete(prefix, index + 1, gain, spent)
print("tuples by leaf charge", sorted(counts.items()), file=sys.stderr)
