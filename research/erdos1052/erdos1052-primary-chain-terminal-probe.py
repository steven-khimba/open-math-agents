"""Finite-depth exact audit of a three-chain search with terminal supply."""

import argparse
from fractions import Fraction
from functools import lru_cache
from math import gcd, prod

CHAIN_COUNT = 3


@lru_cache(maxsize=100_000)
def odd_valuations(number):
    """Factor the odd part by exact trial division."""
    while number % 2 == 0:
        number //= 2
    factors = []
    prime = 3
    while prime * prime <= number:
        if number % prime == 0:
            exponent = 0
            while number % prime == 0:
                number //= prime
                exponent += 1
            factors.append((prime, exponent))
        prime += 2
    if number > 1:
        factors.append((number, 1))
    return tuple(factors)


def supply(paths, seed):
    bases = {row: odd_valuations(row)[0][0] for path in paths for row in path}
    demand = {prime: odd_valuations(row)[0][1] for row, prime in bases.items()}
    received = dict(seed)
    forced = set(received)
    for path in paths:
        predecessor = None
        for row in path:
            for prime, exponent in odd_valuations(row + 1):
                received[prime] = received.get(prime, 0) + exponent
                if prime != predecessor:
                    forced.add(prime)
            predecessor = bases[row]
    return bases, demand, received, forced


def first_successor(predecessor, minimum):
    return minimum + (-minimum - 1) % (2 * predecessor)


def smooth_successors(predecessor, minimum, maximum, forced):
    allowed = (2, *sorted(forced))

    def products(number, index):
        if index == len(allowed):
            if number - 1 >= minimum:
                yield number - 1
            return
        while number - 1 <= maximum:
            yield from products(number, index + 1)
            number *= allowed[index]

    return products(2 * predecessor, 0)


def ceiling_cutoff(abundance, endpoints, last, target):
    def upper(minimum):
        next_rows = (first_successor(end, minimum) for end in endpoints)
        return abundance * prod(Fraction(row + 1, row - 1) for row in next_rows)

    lo, hi = 0, 1
    while upper(last + 2 * hi) >= target:
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if upper(last + 2 * middle) >= target:
            lo = middle
        else:
            hi = middle
    return last + 2 * lo, upper(last + 2 * hi)


def audit(depth, seed=(), target=Fraction(2), *, retire_fixed=True, reserved=0):
    frontier = [(((),) * CHAIN_COUNT, Fraction(1))]
    counts = []
    matches = set()
    cap = Fraction(1)
    terminal_limit = CHAIN_COUNT - int(retire_fixed) - reserved
    largest_successor = 0
    while frontier and (depth is None or len(counts) < depth):
        children = []
        for paths, abundance in frontier:
            bases, demand, received, forced = supply(paths, seed)
            if target < 2:
                if abundance == target:
                    matches.add(tuple(sorted(bases)))
                    continue
                residual = target / abundance
                if gcd(residual.denominator, 2 * prod(bases)) != 1:
                    continue
            last = max(bases, default=1)
            open_paths = [
                (index, path[-1] if path else 1)
                for index, path in enumerate(paths)
                if not path or bases[path[-1]] not in forced
            ]
            maximum, tail = ceiling_cutoff(abundance, [end for _, end in open_paths], last, target)
            cap = max(cap, abundance, tail)
            largest_successor = max(largest_successor, maximum + 1)
            for index, end in open_paths:
                if index and not paths[index - 1]:
                    break
                if len(forced) == terminal_limit:
                    # An extra prime would exceed the allowed terminal supply.
                    candidates = smooth_successors(end, last + 2, maximum, forced)
                else:
                    first = first_successor(end, last + 2)
                    candidates = range(first, maximum + 1, 2 * end)
                for row in candidates:
                    row_factors = odd_valuations(row)
                    if len(row_factors) != 1:
                        continue
                    prime, exponent = row_factors[0]
                    if prime in demand or received.get(prime, 0) > exponent:
                        continue
                    updated_abundance = abundance * Fraction(row + 1, row)
                    if updated_abundance > target or updated_abundance == target == 2:
                        continue
                    new_supply = odd_valuations(row + 1)
                    if any(
                        base in demand and received.get(base, 0) + cost > demand[base]
                        for base, cost in new_supply
                    ):
                        continue
                    new_forced = forced | {base for base, _ in new_supply if base != bases.get(end)}
                    if len(new_forced) > terminal_limit:
                        continue
                    updated_paths = paths[:index] + (paths[index] + (row,),) + paths[index + 1:]
                    children.append((updated_paths, updated_abundance))
        counts.append(len(children))
        print(f"Depth {len(counts)}: {counts[-1]} live prefixes", flush=True)
        frontier = children
    return counts, cap, matches, largest_successor


def odd_census():
    counts, cap, _, _ = audit(None, ((3, 1),), retire_fixed=False)
    assert counts == [3, 5, 7, 4, 2, 0]
    assert cap == Fraction(160, 81)
    limit = cap / (2 - cap)
    solutions = set()
    for a in range(1, (limit.numerator // limit.denominator).bit_length(), 2):
        binary = 2**a
        target = Fraction(2 * binary, binary + 1)
        _, _, matches, _ = audit(None, odd_valuations(binary + 1), target, retire_fixed=False)
        solutions.update(binary * prod(rows) for rows in matches)
    assert solutions == {6, 90}
    print(f"Odd exponent audit: abundance at most {cap}, solutions {sorted(solutions)}")


def audit_two_large_seed_primes():
    counts, cap, _, largest = audit(None, retire_fixed=False, reserved=2)
    assert counts == [
        3, 9, 13, 27, 72, 234, 461, 497, 314, 346, 961, 3242,
        726, 321, 171, 97, 60, 48, 20, 10, 3, 2, 1, 0,
    ]
    assert largest == 22_732_654_077_552
    assert cap == Fraction(
        263723465977797583831040000000000000,
        131861732988898791915823891843593309,
    )
    limit = cap / (2 - cap)
    assert limit < 2**69
    assert (largest + 1)**2 > limit + 1
    print(f"Two distinct seed primes cannot both exceed {largest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=9)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--odd-census", action="store_true")
    mode.add_argument("--two-large-seed-primes", action="store_true")
    args = parser.parse_args()
    if args.odd_census:
        odd_census()
    elif args.two_large_seed_primes:
        audit_two_large_seed_primes()
    else:
        counts, _, _, _ = audit(args.depth)
        expected = [3, 10, 17, 31, 84, 554, 3669, 12612, 14160, 14921, 30336]
        assert counts[:len(expected)] == expected[:len(counts)]
