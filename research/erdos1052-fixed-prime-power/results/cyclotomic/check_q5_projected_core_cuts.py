"""Project a joint cutoff to necessary small core frontiers."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from math import prod
import sys
from check_q5_frontier_paths import eligible_subtrees, tail_bounds, terminal_sets
from check_q5_mandatory_binary_leaves import MANDATORY

def project(w):
    bits = 14
    Y = 1 << bits
    roots, leaves = eligible_subtrees(5, Y)
    labels = list(roots)
    (tail, _), compatible = tail_bounds(bits, 20, True)
    full = (1 << len(leaves)) - 1

    n = 5**w
    D = n.bit_length() - 1
    R = F(n, 1 << D)
    T = 2/R
    err_b = 1 + F(1, 32768)
    err_c = 1 + F(1, 5**(4*(((w+3)//4) | 1)))
    mandatory = sum(1 << leaves.index(p) for p in MANDATORY[w])
    for seeds in terminal_sets(bits):
        used = span = charge = 0
        initial = F(1)
        for p in seeds:
            mask, j, b = roots[p]
            if mask & (used | mandatory):
                break
            used |= mask
            span += b
            charge += j
            initial *= F((1 << b)*5**j, p)
        else:
            if span > D or initial > T:
                print('summary', w, seeds, 0, 0, flush=True)
                continue
            options = defaultdict(list)
            for k, (p, (mask, j, b)) in enumerate(roots.items()):
                if mask & used:
                    continue
                item = mask, j, b, F((1 << b)*5**j, p), 1 << k
                pending = mask
                while pending:
                    bit = pending & -pending
                    pending ^= bit
                    options[bit].append(item)
            @cache
            def largest(mask, budget, binary):
                if not mask:
                    return F(1)
                bit = mask & -mask
                best = largest(mask ^ bit, budget, binary)
                for selected, j, b, gain, _ in options[bit]:
                    cost = j if binary else b
                    if selected & mask == selected and cost <= budget:
                        best = max(best, gain * largest(mask ^ selected, budget-cost, binary))
                return best
            cuts = set()
            nodes = 0
            def visit(mask, paid, budget, gain, fixed):
                nonlocal nodes
                nodes += 1
                if gain > T:
                    return
                binary = full ^ paid
                if F(4,3)*largest(binary,w,True)*err_b < R*(1-tail-F(2*binary.bit_count(),Y)):
                    return
                if gain*largest(mask,budget,False)*err_c < T*(1-tail-F(2*(mask.bit_count()+fixed.bit_count()),Y)):
                    return
                if budget or (not fixed and 5**(w+charge)+1 == 2*prod(seeds)):
                    if gain*err_c >= T*(1-min(tail+compatible(fixed),F(budget,Y+1))):
                        cuts.add(fixed)
                if mask:
                    bit = mask & -mask
                    for chosen, _, cost, factor, label_bit in options[bit]:
                        if chosen & mask == chosen and cost <= budget:
                            visit(mask ^ chosen, paid | chosen, budget-cost, gain*factor, fixed | label_bit)
                    visit(mask ^ bit, paid, budget, gain, fixed)
            visit(full & ~(used | mandatory), used, D-span, initial, 0)
            for fixed in sorted(cuts):
                print('cut', w, seeds, tuple(p for k,p in enumerate(labels) if fixed>>k&1))
            print('summary', w, seeds, len(cuts), nodes, flush=True)
            continue
        print('summary', w, seeds, 0, 0, flush=True)


if __name__ == "__main__":
    for charge in map(int, sys.argv[1:] or (33, 34)):
        project(charge)
