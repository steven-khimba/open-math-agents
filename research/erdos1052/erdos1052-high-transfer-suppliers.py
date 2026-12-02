"""Replay the near-saturation supplier shells in the fixed-167772161 branch."""

from array import array
from functools import cache
from math import isqrt, prod
from subprocess import run


REPEATED = (3967, 167772161)
CASES = {15391: 512, 15619: 512, 16651: 2048, 17029: 16384, 17839: 2048, 18121: 16384}
EXPECTED = {
    40: (0, 0, 1, 0, 1, 1),
    100: (2, 3, 0, 1, 4, 2),
    300: (3, 3, 5, 4, 9, 4),
}
WIDE_COUNTS = (79, 85, 83, 82, 90, 101)
WIDE_SUPPLY = (404, 482, 489, 475, 511, 664)
LARGER_COFACTORS = {
    15391: (80, 437, 15),
    15619: (80, 488, 11),
    16651: (100, 977, 18),
    17029: (100, 1002, 17),
    17839: (100, 958, 15),
    18121: (100, 1011, 19),
}
FOREST_COFACTOR_CAP = 10**7
FOREST_BOUNDS = {
    15391: (60, 26, 385, 105),
    15619: (60, 20, 338, 104),
    16651: (100, 25, 1566, 162),
    17029: (160, 21, 6700, 309),
    17839: (100, 22, 1613, 189),
    18121: (160, 22, 6438, 349),
}
SMALL_SIMPLE = frozenset((3, 5, 7, 19, 31, 223, 607))
FORCED_PARENT = {3: 5, 5: 19, 7: 223, 19: 607, 31: 3967, 607: 19423, 8191: 16381}


def products_in_shell(bases, lower, upper, value=1):
    base, *other_bases = bases
    if not other_bases:
        while value < lower:
            value *= base
        while value <= upper:
            yield value
            value *= base
        return

    while value <= upper:
        yield from products_in_shell(other_bases, lower, upper, value)
        value *= base


def branch_candidates(limit, bases, minimum_transfer, required_factor=1, odd_cofactor=1, cofactor_limit=100):
    candidates = []
    for transfer in products_in_shell(bases, minimum_transfer, limit // (2 * odd_cofactor)):
        if transfer % required_factor:
            continue
        cofactor = 2 * odd_cofactor
        while cofactor <= cofactor_limit and cofactor * transfer <= limit:
            successor = cofactor * transfer
            if successor % 3 == 2:
                candidates.append(successor - 1)
            cofactor *= 2
    return candidates


def valuation(value, base):
    exponent = 0
    while value % base == 0:
        value //= base
        exponent += 1
    return exponent


def check_small_shell():
    limit = 10**4
    bases = (5, 7, 11)
    brute = []
    for successor in range(2, limit + 1, 2):
        transfer = prod(q**valuation(successor, q) for q in bases)
        if transfer >= limit // 100 and successor == transfer * 2**valuation(successor, 2):
            if successor % 3 == 2:
                brute.append(successor - 1)
    assert sorted(branch_candidates(limit, bases, limit // 100)) == brute


def certify_primes(candidates, first_only=False):
    on_prime = 'print(v[i]);break' if first_only else 'print(v[i])'
    script = f'v={candidates}; for(i=1,#v,if(isprime(v[i]),{on_prime}));\n'
    result = run(['gp', '-fqs', '256M'], input=script, text=True, capture_output=True, check=True)
    assert not result.stderr.strip(), result.stderr
    return tuple(map(int, result.stdout.split()))


def smallest_factors(limit):
    factors = array('I', range(limit + 1))
    for divisor in range(2, isqrt(limit) + 1):
        if factors[divisor] != divisor:
            continue
        for value in range(divisor**2, limit + 1, divisor):
            if factors[value] == value:
                factors[value] = divisor
    return factors


def cofactor_forests(factors, w):
    odd_limit = len(factors) - 2
    repeated = frozenset((*REPEATED, w))
    terminal_bits = {}

    @cache
    def tree(prime):
        if (prime < 2224 and prime not in SMALL_SIMPLE) or (prime % 3 == 2 and prime != 5):
            return None

        odd = (prime + 1) >> valuation(prime + 1, 2)
        footprint = 0
        nested_supply = 0
        while odd > 1:
            child = factors[odd]
            multiplicity = valuation(odd, child)
            odd //= child**multiplicity
            if child in repeated:
                continue
            if multiplicity != 1 or FORCED_PARENT.get(child, prime) != prime:
                return None
            subtree = tree(child)
            if subtree is None or footprint & subtree[0]:
                return None
            footprint |= subtree[0]
            nested_supply += subtree[1]

        if footprint:
            return footprint, nested_supply + valuation(prime + 1, w)
        index = terminal_bits.setdefault(prime, len(terminal_bits))
        return 1 << index, 0

    roots = []
    for prime in range(3, odd_limit + 1, 2):
        if factors[prime] == prime and prime not in repeated and prime not in FORCED_PARENT:
            subtree = tree(prime)
            if subtree is not None:
                roots.append((prime, *subtree))

    def extend(start, value, footprint, nested_supply):
        for index in range(start, len(roots)):
            prime, mask, supply = roots[index]
            cofactor = value * prime
            if cofactor > odd_limit:
                break
            if not footprint & mask:
                new_mask, new_supply = footprint | mask, nested_supply + supply
                yield cofactor, new_mask, new_supply
                yield from extend(index + 1, cofactor, new_mask, new_supply)

    return tuple(extend(0, 1, 0, 0))


def max_disjoint_supply(weight_by_footprint):
    reached = {0: 0}
    for footprint, supply in weight_by_footprint.items():
        for occupied, total in tuple(reached.items()):
            if not footprint & occupied:
                combined = occupied | footprint
                reached[combined] = max(reached.get(combined, 0), total + supply)
    return max(reached.values())


def forest_supply_bound(w, limit, cofactor_limit, cofactor_catalogue):
    assert limit >= cofactor_limit
    bases = (*REPEATED, w)
    pure = certify_primes(branch_candidates(limit, bases, w, required_factor=w, cofactor_limit=cofactor_limit))
    best_for_mask = {}
    for cofactor, footprint, nested_supply in cofactor_catalogue:
        candidates = branch_candidates(limit, bases, w, required_factor=w, odd_cofactor=cofactor,
                                       cofactor_limit=cofactor_limit)
        candidates.sort(key=lambda prime: valuation(prime + 1, w), reverse=True)
        strongest = certify_primes(candidates, first_only=True)
        if strongest:
            best = valuation(strongest[0] + 1, w) + nested_supply
            best_for_mask[footprint] = max(best_for_mask.get(footprint, 0), best)
    return sum(valuation(prime + 1, w) for prime in pure), max_disjoint_supply(best_for_mask)


def verify():
    check_small_shell()
    assert max_disjoint_supply({0b001: 7, 0b010: 8, 0b011: 13, 0b100: 4}) == 19
    assert pow(REPEATED[1], 4, 41) == 40
    for w in CASES:
        assert w - 1 < 2**24
        root_order, seed_order = (next(e for e in range(1, w) if pow(q, e, w) == 1) for q in REPEATED)
        if root_order % 2 == 0:
            half = root_order // 2
            assert half % 2 == 0 or half % 3 == 0
        if seed_order % 2 == 0:
            assert valuation(seed_order // 2, 2) in (0, 2)

    for w, count, supply in zip(CASES, WIDE_COUNTS, WIDE_SUPPLY, strict=True):
        candidates = branch_candidates(10**100, (*REPEATED, w), w, required_factor=w)
        primes = certify_primes(candidates)
        assert len(primes) == count
        assert sum(valuation(p + 1, w) for p in primes) == supply < CASES[w]
        print(f'At most 10^100, w={w}: {count} primes supply {supply}/{CASES[w]} copies of w', flush=True)

    for w, (power, expected_pure, expected_223) in LARGER_COFACTORS.items():
        bases = (*REPEATED, w)
        pure = certify_primes(branch_candidates(10**power, bases, w, required_factor=w, cofactor_limit=4447))
        charged = certify_primes(branch_candidates(10**power, bases, w, required_factor=w,
                                                   odd_cofactor=223, cofactor_limit=4447))
        pure_supply = sum(valuation(p + 1, w) for p in pure)
        charged_supply = max((valuation(p + 1, w) for p in charged), default=0)
        assert pure_supply == expected_pure and charged_supply == expected_223
        assert pure_supply + charged_supply < CASES[w]
        print(f'At most 10^{power}, w={w}, cofactor at most 4447: '
              f'{pure_supply}+{charged_supply}/{CASES[w]} copies of w', flush=True)

    for power, expected_counts in EXPECTED.items():
        for (w, minimum_exponent), expected in zip(CASES.items(), expected_counts, strict=True):
            bases = (*REPEATED, w)
            limit = 10**power
            candidates = branch_candidates(limit, bases, limit // 100)
            primes = certify_primes(candidates)
            supply = sum(valuation(p + 1, w) for p in primes)
            assert len(primes) == expected and supply < minimum_exponent
            print(f'10^{power}, w={w}: {len(primes)} of {len(candidates)} candidates prime, '
                  f'{supply}/{minimum_exponent} copies of w', flush=True)

    factors = smallest_factors(FOREST_COFACTOR_CAP // 2 + 1)
    for w, (power, count, expected_pure, expected_other) in FOREST_BOUNDS.items():
        catalogue = cofactor_forests(factors, w)
        assert len(catalogue) == count
        if w == 15391:
            footprints = {cofactor: (mask, nested) for cofactor, mask, nested in catalogue}
            assert footprints[30781] == footprints[61561]
            assert footprints[30781][1] == 0
        pure, other = forest_supply_bound(w, 10**power, FOREST_COFACTOR_CAP, catalogue)
        assert (pure, other) == (expected_pure, expected_other)
        assert pure + other < CASES[w]
        print(f'At most 10^{power}, w={w}, cofactor at most {FOREST_COFACTOR_CAP}: '
              f'{pure + other} of {CASES[w]} copies of w ({pure} pure, {other} with descendants)', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
