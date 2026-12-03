#!/usr/bin/env python3
"""Exhaustive R1 core closures for the indicated small binary-side charges."""

from fractions import Fraction
from functools import lru_cache
from math import prod

UPPER_CHARGE = {11: 29, 17: 19, 19: 18, 23: 31, 41: 29, 53: 22}


@lru_cache(maxsize=500_000)
def could_be_prime(n):
    """Only reject certified composites. A pseudoprime merely adds a state."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    odd = n - 1
    power_two = 0
    while odd % 2 == 0:
        odd //= 2
        power_two += 1
    for base in (2, 3, 5, 7, 11):
        residue = pow(base, odd, n)
        if residue in (1, n - 1):
            continue
        for _ in range(power_two - 1):
            residue = residue * residue % n
            if residue == n - 1:
                break
        else:
            return False
    return True


def search(q, w):
    b_budget = (q**w).bit_length() - 1
    gain_limit = Fraction(1 << (b_budget + 1), q**w)
    if gain_limit >= Fraction(5, 4):
        return None
    nodes = 0
    completed = set()

    def visit(last, available, gain, rem, charge):
        nonlocal nodes
        nodes += 1
        if rem == 0:
            e = w + charge
            if e % 2 == 0 and 2 * prod(available) == q**e + 1:
                completed.add(e)
            return
        if gain >= gain_limit:
            return
        largest_next = ((rem + 1) * gain_limit) // (gain_limit - gain)
        if largest_next <= last:
            return
        subsets = [(1, frozenset())]
        for p in available:
            subsets += [(m*p, children | {p}) for m, children in subsets
                        if 2*m*p-1 <= largest_next]
        for product_value, children in subsets:
            odd = product_value
            j = 0
            while 2*odd-1 <= largest_next:
                next_plus_one = 2*odd
                b = 1
                while b <= rem and next_plus_one - 1 <= largest_next:
                    p = next_plus_one - 1
                    if (p > last and p != q and p % 3 == 1 and p % 5 != 4
                            and could_be_prime(p)):
                        open_vertices = (available - children) | {p}
                        visit(p, open_vertices, gain * Fraction(p + 1, p), rem - b, charge + j)
                    next_plus_one *= 2
                    b += 1
                odd *= q
                j += 1

    visit(2, frozenset(), Fraction(1), b_budget, 0)
    return nodes, completed


def integer_search(q, w, forbidden=frozenset()):
    """The same search using the frontier product and solving the final shift directly."""
    budget = (q**w).bit_length() - 1
    assert 4 * (1 << (budget + 1)) < 5 * q**w
    completed, nodes = set(), 0

    def eligible(p, last):
        return (p > last and p != q and p not in forbidden and p % 3 == 1
                and p % 5 != 4 and could_be_prime(p))

    def visit(last, available, product_open, q_power, rem, exponent):
        nonlocal nodes
        nodes += 1
        scaled = product_open << (rem + 1)
        difference = scaled - q_power
        if difference <= 0:
            return
        largest = (rem + 1) * scaled // difference
        if largest <= last:
            return
        subsets = [(1, frozenset())]
        for p in available:
            subsets += [(m*p, children | {p}) for m, children in subsets
                        if 2*m*p-1 <= largest]
        for divisor, children in subsets:
            retained = product_open // divisor
            last_power, remainder = divmod(2 * retained + 1, difference)
            if remainder == 0:
                reduced, charge = last_power, 0
                while reduced % q == 0:
                    reduced //= q
                    charge += 1
                final = (last_power * divisor << rem) - 1
                if reduced == 1 and (exponent + charge) % 2 == 0 and eligible(final, last):
                    completed.add(exponent + charge)

            new_available = available - children
            odd, paid, charge = divisor, 1, 0
            while rem > 1 and 2*odd-1 <= largest:
                next_plus_one, b = 2*odd, 1
                while b < rem and next_plus_one-1 <= largest:
                    p = next_plus_one - 1
                    if eligible(p, last):
                        visit(p, new_available | {p}, retained * p, q_power * paid,
                              rem - b, exponent + charge)
                    next_plus_one *= 2
                    b += 1
                odd *= q
                paid *= q
                charge += 1

    visit(2, frozenset(), 1, q**w, budget, w)
    return nodes, completed


def main():
    for q, limit in UPPER_CHARGE.items():
        count = 0
        for w in range(1, limit + 1):
            result = search(q, w)
            if result is None:
                continue
            nodes, completed = result
            expected = {2} if (q, w) == (11, 2) else set()
            assert completed == expected
            count += nodes
        print(f"q={q}: w<={limit}, {count} prefixes, no even exponent except the known 11^2 case.",
              flush=True)
    nodes, completed = integer_search(17, 20)
    assert nodes == 1289142 and not completed
    print(f"q=17: w=20, {nodes} prefixes, no even exponent.", flush=True)


if __name__ == "__main__":
    main()
