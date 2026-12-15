"""Replay necessary finite supports for the sole repeated component 3^19."""

from fractions import Fraction
from math import prod

from sympy import factorint, primerange

from h2_3e19_forced_terminal import FIXED_SIMPLE


CAPACITY = 14
MIN_A = 22
MAX_ABUNDANCE = Fraction(3**CAPACITY, 2**22)
MIN_ABUNDANCE = MAX_ABUNDANCE / (1 + Fraction(1, 2**MIN_A))


def small_rows(cutoff):
    for prime in primerange(5, cutoff + 1):
        if prime in FIXED_SIMPLE:
            continue
        factors = factorint(prime + 1)
        children = frozenset(factors) - {2, 3}
        if children & FIXED_SIMPLE or any(factors[p] != 1 for p in children):
            continue
        yield prime, children, factors.get(3, 0), Fraction(prime + 1, prime)


def supports(cutoff, required, through_127=None):
    """Enumerate in skip-before-take order, charging each child once."""
    rows = list(small_rows(cutoff))
    available = {row[0] for row in rows}
    assert required <= available

    def visit(index, chosen, endpoints, charge, abundance):
        if index == len(rows):
            yield chosen, endpoints, CAPACITY - charge, abundance
            return
        prime, children, cost, factor = rows[index]
        if prime not in required:
            yield from visit(index + 1, chosen, endpoints, charge, abundance)
        if through_127 is not None and prime <= 127 and prime not in through_127:
            return
        if charge + cost <= CAPACITY and children <= endpoints:
            extended = abundance * factor
            if extended < MAX_ABUNDANCE:
                yield from visit(
                    index + 1, (*chosen, prime), (endpoints - children) | {prime},
                    charge + cost, extended,
                )

    yield from visit(0, (), frozenset(), 0, Fraction(1))


def tail_ceiling(cutoff, endpoints, charge):
    # Assign every fork to one child to partition the high forest into paths.
    # Every path starts above cutoff. Its start consumes a free small prime
    # or a copy of 3, unless it is a Mersenne prime.
    per_start = Fraction(cutoff + 2, cutoff)
    first_power = 1 << (cutoff + 1).bit_length()
    mersenne_excess = Fraction(4, first_power - 2)
    return per_start ** (endpoints + charge) / (1 - mersenne_excess)


def small_odd_products(endpoints, charge):
    child_products = [1]
    for prime in sorted(endpoints):
        child_products += [value * prime for value in child_products]
    return [3**i * value for i in range(charge + 1) for value in child_products]


def v2(positive):
    return (positive & -positive).bit_length() - 1


def high_fermat_roots(products, minimum_height):

    possible = set()
    modulus = 1 << (minimum_height + 1)
    for odd_part in products:
        if odd_part == 1 or odd_part % modulus != 1:
            continue
        root = 2 * odd_part - 1
        valuation = v2(root - 1)
        residue = pow(2, 1 << minimum_height, root)
        for height in range(minimum_height, valuation - 1):
            if residue == root - 1:
                possible.add((height, root))
                break
            residue = pow(residue, 2, root)
    return frozenset(possible)


def descendant_heights(supply, plus_valuation, minus_valuation):
    # Each tuple bounds the integer whose valuation fixes the last exponent
    # and the size of the resulting root, respectively.
    one_child = (supply + 1, (1 << (plus_valuation + 1)) * supply)
    chain = (2 * supply, (1 << (plus_valuation + 2)) * supply**2)
    fork = ((1 << minus_valuation) * supply,
            (1 << (2 * minus_valuation + 1)) * supply**2)
    # The chain's last congruence is modulo 2^(t+1-h).
    return (
        max(10, one_child[0].bit_length() - 1, one_child[1].bit_length() - 2),
        max(10, supply.bit_length() - 1,
            plus_valuation + chain[0].bit_length() - 1,
            chain[1].bit_length() - 2, fork[0].bit_length() - 1,
            fork[1].bit_length() - 2),
    )


def main():
    prefixes = list(supports(127, {17}))
    assert len(prefixes) == 92
    expected = {
        69: (17, 47, 67, 71, 127),
        81: (17, 47, 53, 71, 127),
        88: (17, 47, 53, 67, 127),
    }
    for ordinal, primes in expected.items():
        assert prefixes[ordinal][0] == primes
        print(f"Prefix {ordinal}: {primes}", flush=True)

    # The reductions to these two prefixes and mandatory 383 are reported
    # in desk note #2362950. Counts below are conditional on that input.
    selected = [frozenset(prefixes[i][0]) for i in (81, 88)]
    for cutoff in (511, 1023, 2047, 4095):
        total = retained = 0
        maximum_small_root = 0
        fermat_candidates = set()
        for prefix in selected:
            for _, endpoints, charge, abundance in supports(
                cutoff, prefix | {383}, prefix,
            ):
                total += 1
                if abundance * tail_ceiling(cutoff, len(endpoints), charge) < MIN_ABUNDANCE:
                    continue
                retained += 1
                # A Fermat seed root has v2(q+1)=1 for t>=2. If its
                # simple children are all small, they are free endpoints.
                maximum_small_root = max(
                    maximum_small_root, 2 * 3**charge * prod(endpoints) - 1,
                )
                if cutoff == 4095:
                    fermat_candidates.update(high_fermat_roots(
                        small_odd_products(endpoints, charge), 20,
                    ))
        # A prime q dividing 2^(2^t)+1 satisfies q=1 mod 2^(t+2) when t>=2.
        threshold = max(2, maximum_small_root.bit_length() - 2)
        print(
            f"Through {cutoff}: {total} raw, {retained} after tail bound. "
            f"All-small root <= {maximum_small_root}, impossible for t >= {threshold}.",
            flush=True,
        )
        if cutoff == 4095:
            assert not fermat_candidates

    raw = retained = 0
    fermat_candidates = set()
    maximum_small_supply = 0
    maximum_plus = maximum_minus = 0
    for _, endpoints, charge, abundance in supports(4095, {17}):
        raw += 1
        if abundance * tail_ceiling(4095, len(endpoints), charge) < MIN_ABUNDANCE:
            continue
        retained += 1
        products = small_odd_products(endpoints, charge)
        fermat_candidates.update(high_fermat_roots(products, 10))
        for divisor in products:
            maximum_plus = max(maximum_plus, v2(divisor + 1))
            if divisor > 1:
                maximum_minus = max(maximum_minus, v2(divisor - 1))
        maximum_small_supply = max(maximum_small_supply, max(products))
    assert (raw, retained) == (1626370, 167446)
    assert not fermat_candidates
    print(f"All prefixes through 4095: {raw} raw, {retained} after tail bound.")
    print(f"Fermat divisibility candidates at t >= 10: {sorted(fermat_candidates)}")
    two_descendant_height, three_descendant_height = descendant_heights(
        maximum_small_supply, maximum_plus, maximum_minus,
    )
    print(f"Small supply <= {maximum_small_supply}.")
    print(f"Small products have v2(D+1) <= {maximum_plus}, "
          f"and v2(D-1) <= {maximum_minus} for D>1.")
    print(f"At least two descendants above 4095 for t >= {two_descendant_height}.")
    print("Except for bare forks, at least three descendants above 4095 "
          f"for t >= {three_descendant_height}.")


if __name__ == "__main__":
    main()
