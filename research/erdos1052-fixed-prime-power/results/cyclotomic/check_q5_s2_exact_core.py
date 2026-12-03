from ast import literal_eval
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
import re
import runpy
import sys

from check_q5_s2_core_terminal_roots import (
    Q,
    allowed_groups,
    forbid_by_charge,
    low_core_root_rows,
    positive_closure,
    verify_forbidden,
)


CUTOFF = 2**20
MIN_EXPONENT = 4*23
FORBIDDEN = verify_forbidden()
ROWS = low_core_root_rows(CUTOFF, FORBIDDEN)
GROUPS = tuple(allowed_groups(ROWS))
SUBTREES = {p: labels for p, _, labels in ROWS}
FORCED_BINARY = {
    21: frozenset({7, 127, 199, 499}),
    33: frozenset({19, 31}),
    34: frozenset({7, 19, 31, 499}),
    39: frozenset({19, 499}),
    40: frozenset({7, 19}),
    42: frozenset({31, 127, 199, 499, 1249}),
    46: frozenset({7, 31, 499}),
}
could_be_prime = runpy.run_path(
    str(Path(__file__).with_name("r1-core-charge-check.py"))
)["could_be_prime"]


def gap_offsets(D):
    offsets = [0]
    for count in range(1, D+1):
        gap = 0
        while Q**(gap+1) <= count:
            gap += 1
        offsets.append(offsets[-1] + (gap << (count-1)))
    return offsets


TAIL_SCALE = 1 << 224
LEAF_SIEVE_LIMIT = 1 << 104


def ceil_ratio(numerator, denominator):
    return (numerator + denominator-1)//denominator


@cache
def leaf_tail_scaled(cutoff):
    exponent = 3
    while 2**exponent-1 <= cutoff:
        exponent += 2
    neutral = Fraction(8, 3*(2**exponent-2))
    charged = Fraction(0)
    q_power = Q
    charge = 1
    while 2*q_power <= cutoff+1:
        b = 2 if charge % 2 else 1
        while 2**b*q_power <= cutoff+1:
            b += 2
        charged += Fraction(1, 2**b*q_power)
        q_power *= Q
        charge += 1
    b = 2 if charge % 2 else 1
    charged += (Fraction(1, 2**b*q_power) + Fraction(1, 2**(3-b)*q_power*Q)) / (1 - Fraction(1, Q**2))
    charged *= Fraction(8*(cutoff+1), 3*(cutoff-1))
    result = neutral + charged
    return ceil_ratio(result.numerator*TAIL_SCALE, result.denominator)


@cache
def leaf_sieve():
    limits = []
    charge = 0
    power = 1
    while 2*power < LEAF_SIEVE_LIMIT:
        factor = (4 if charge % 2 else 2)*power
        while factor <= LEAF_SIEVE_LIMIT:
            if could_be_prime(factor-1):
                limits.append(factor-1)
            factor *= 4
        power *= Q
        charge += 1
    limits.sort()
    tails = [leaf_tail_scaled(LEAF_SIEVE_LIMIT)]
    for label in reversed(limits):
        tails.append(tails[-1]+ceil_ratio(2*TAIL_SCALE, label-1))
    return tuple(limits), tuple(reversed(tails))


def tail_can_complete(cutoff, open_roots, scaled, paid_power, minimum_exponent):
    if cutoff >= LEAF_SIEVE_LIMIT:
        tail = leaf_tail_scaled(cutoff)
    else:
        labels, tails = leaf_sieve()
        tail = tails[bisect_right(labels, cutoff)]
    for p in open_roots:
        minimum_multiplier = ceil_ratio(cutoff+2, p)
        # All core labels are positive modulo 3, so the even multiplier
        # on an ordinary child is 2 modulo 6.
        minimum_multiplier += (2-minimum_multiplier)%6
        for _ in range(8):
            candidate = minimum_multiplier*p-1
            if could_be_prime(candidate):
                break
            minimum_multiplier += 6
        tail += ceil_ratio(2*TAIL_SCALE, minimum_multiplier*p-2)
    if tail >= TAIL_SCALE:
        return True
    lower_power = Q**minimum_exponent
    return paid_power*(lower_power+1)*TAIL_SCALE >= scaled*lower_power*(TAIL_SCALE-tail)


def small_frontier(labels, cutoff):
    small = {p for p in labels if p <= cutoff}
    return small - {child for p in small for child in small if (p+1) % child == 0}


def projected_groups(path, w, cutoff):
    cuts = []
    summaries = {}
    for row in Path(path).read_text().splitlines():
        if row.startswith(f"cut {w} "):
            fixed, frontier = row.split(" ", 2)[2].split(") (", 1)
            cuts.append((literal_eval(fixed+")"), literal_eval("("+frontier)))
        summary = re.fullmatch(rf"summary {w} (\([^)]*\)) (\d+) (\d+)", row)
        if summary:
            fixed, count, _ = summary.groups()
            summaries[literal_eval(fixed)] = int(count)
    needed = {(313, *(p for p in group[0] if p <= cutoff)) for group in GROUPS}
    counts = Counter(fixed for fixed, _ in cuts)
    assert needed.issubset(summaries) and dict(counts) == {fixed: n for fixed, n in summaries.items() if n}
    assert len(set(cuts)) == len(cuts)
    assert all(all(p <= cutoff for p in (*fixed, *frontier)) for fixed, frontier in cuts)
    return tuple(cuts)


def search(w, group, tail_pruning=False, use_binary=True, projection=None, projection_cutoff=2**14):
    roots, order_product, paid_span, paid_charge, _ = group
    D = (Q**w).bit_length()-1
    fixed = (313, *roots)
    unavailable = set().union(*(SUBTREES[p] for p in fixed))
    binary = FORCED_BINARY.get(w, frozenset()) if use_binary else frozenset()
    if unavailable & binary:
        return 0, set()
    initial_frontier = frozenset()
    initial_cutoff = 2
    if projection is not None:
        initial_cutoff = projection_cutoff
        projected_fixed, projected_frontier = projection
        if {p for p in fixed if p <= initial_cutoff} != set(projected_fixed):
            return 0, set()
        paid_frontier = small_frontier(unavailable, initial_cutoff) - set(projected_fixed)
        if not paid_frontier.issubset(projected_frontier):
            return 0, set()
        initial_frontier = frozenset(projected_frontier)-paid_frontier
        for p in initial_frontier:
            subtree = positive_closure(p)
            if subtree is None or subtree & (unavailable | binary):
                return 0, set()
            unavailable.update(subtree)
            for label in subtree:
                plus_one = label+1
                paid_span += (plus_one & -plus_one).bit_length()-1
                while plus_one % Q == 0:
                    paid_charge += 1
                    plus_one //= Q
        if paid_span > D:
            return 0, set()
    unavailable |= binary
    offsets = gap_offsets(D)
    minimum_exponent = max(MIN_EXPONENT, 4*order_product)
    nodes = 0
    completions = set()

    def legal_exponent(e):
        if e < minimum_exponent or e % 8 != 4:
            return False
        m = e//4
        if any(m % ell == 0 for ell in FORBIDDEN):
            return False
        return all((m % odd_order == 0) == (p in fixed) for p, odd_order, _ in ROWS)

    def visit(last, open_roots, frontier_product, paid_power, remaining, e_paid):
        nonlocal nodes
        nodes += 1
        if remaining == 0:
            if legal_exponent(e_paid) and 2*frontier_product == paid_power+1:
                completions.add(e_paid)
            return
        target_multiple = 4*order_product
        next_multiplier = ((max(e_paid, minimum_exponent)+target_multiple-1)//target_multiple) | 1
        if (e_paid << remaining) + offsets[remaining] < target_multiple*next_multiplier:
            return
        scaled = frontier_product << (remaining+1)
        difference = scaled-paid_power
        if difference <= 0:
            return
        # The next individual gain must itself fit strictly below S/Q.
        lower = max(last, paid_power//difference) if tail_pruning else last
        if tail_pruning and lower >= 64 and not tail_can_complete(
            lower, open_roots, scaled, paid_power, minimum_exponent,
        ):
            return
        largest = (remaining+1)*scaled//difference
        if largest <= lower:
            return

        subsets = [(1, frozenset())]
        for p in sorted(open_roots):
            subsets += [
                (child_product*p, children | {p})
                for child_product, children in subsets
                if 2*child_product*p-1 <= largest
            ]
        for child_product, children in subsets:
            retained = frontier_product//child_product
            next_open = open_roots-children
            last_power, remainder = divmod(2*retained+1, difference)
            if remainder == 0:
                reduced = last_power
                charge = 0
                while reduced % Q == 0:
                    charge += 1
                    reduced //= Q
                final = (last_power*child_product << remaining)-1
                if (
                    reduced == 1 and legal_exponent(e_paid+charge)
                    and final > max(CUTOFF, lower) and final % 24 == 1
                    and final not in unavailable and could_be_prime(final)
                    and all(p > CUTOFF and p % 24 == 1 for p in next_open)
                ):
                    completions.add(e_paid+charge)

            odd = child_product
            q_factor = 1
            charge = 0
            while remaining > 1 and 2*odd-1 <= largest:
                shift = max(1, ((lower+1)//odd).bit_length())
                plus_one = odd << shift
                while shift < remaining and plus_one-1 <= largest:
                    p = plus_one-1
                    if p != Q and p not in unavailable and p % 3 == 1 and could_be_prime(p):
                        visit(
                            p, next_open | {p}, retained*p, paid_power*q_factor,
                            remaining-shift, e_paid+charge,
                        )
                    plus_one *= 2
                    shift += 1
                odd *= Q
                q_factor *= Q
                charge += 1

    if paid_span == D and initial_frontier:
        return 0, set()
    visit(initial_cutoff, initial_frontier, prod(fixed)*prod(initial_frontier),
          Q**(w+paid_charge), D-paid_span, w+paid_charge)
    return nodes, completions


def close_lane(w, tail_pruning=False, use_binary=True, projection_path=None, projection_cutoff=2**14):
    D = (Q**w).bit_length()-1
    gain_ceiling = Fraction(2**(D+1), Q**w)
    _, gap_excluded = forbid_by_charge(w, GROUPS)
    total = 0
    count = 0
    all_exponents = set()
    projections = projected_groups(projection_path, w, projection_cutoff) if projection_path else (None,)
    for group in GROUPS:
        roots, _, span, _, gain = group
        if span > D or gain >= gain_ceiling or roots in gap_excluded:
            continue
        nodes = 0
        exponents = set()
        for projection in projections:
            visited, found = search(w, group, tail_pruning, use_binary, projection, projection_cutoff)
            nodes += visited
            exponents.update(found)
        total += nodes
        count += 1
        all_exponents.update(exponents)
        print(w, roots, "nodes", nodes, "completions", sorted(exponents), flush=True)
    print("summary", w, count, total, sorted(all_exponents), flush=True)
    return count, total, all_exponents


if __name__ == "__main__":
    tail = "--tail" in sys.argv
    use_binary = "--no-binary" not in sys.argv
    projection_path = next((arg.split("=", 1)[1] for arg in sys.argv if arg.startswith("--projection=")), None)
    projection_bits = next((int(arg.split("=", 1)[1]) for arg in sys.argv if arg.startswith("--projection-bits=")), 14)
    assert 14 <= projection_bits <= 20
    lanes = [arg for arg in sys.argv[1:] if not arg.startswith("--")] or (14, 15, 21)
    for w in map(int, lanes):
        count, total, exponents = close_lane(w, tail, use_binary, projection_path, 2**projection_bits)
        assert not exponents
        if w in (14, 15, 21):
            assert count == {14: 9, 15: 5, 21: 10}[w]
            if not tail and projection_path is None:
                assert total == {14: 5152, 15: 16306, 21: 54592 if use_binary else 3679212}[w]
