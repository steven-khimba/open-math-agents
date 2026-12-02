"""Certify an ancestor size bound at 155383 on the fixed-17029 branch."""

from bisect import bisect_right
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

from sympy import factorint


SUPPLIERS = run_path(str(Path(__file__).with_name('erdos1052-high-transfer-suppliers.py')))
R, Z, W = 3967, 167772161, 17029
START = 155383
LIMIT = 667242685301887


def multiplier_catalogue(cap):
    catalogue = SUPPLIERS['sparse_cofactor_forests'](cap, W)
    selected = set()
    for forest in [1] + [cofactor for cofactor, _, _ in catalogue]:
        for repeated in SUPPLIERS['products_in_shell']((R, Z, W), 1, cap // (2 * forest)):
            t = 2 * forest * repeated
            while t <= cap:
                if t % 6 == 2:
                    selected.add(t)
                t *= 2
    return len(catalogue), sorted(selected)


def reachable_primes():
    cap = (LIMIT + 1) // START
    count, values = multiplier_catalogue(cap)
    assert (cap, count, len(values)) == (4294180736, 89, 395)
    seen = {START}
    pending = [START]
    while pending:
        prime = pending.pop()
        end = bisect_right(values, (LIMIT + 1) // prime)
        candidates = [t * prime - 1 for t in values[:end]]
        for parent in SUPPLIERS['certify_primes'](candidates):
            if parent not in seen:
                seen.add(parent)
                pending.append(parent)
    assert len(seen) == 73
    return sorted(seen)


def order(base, prime, factors):
    result = prime - 1
    for divisor in factors:
        while result % divisor == 0 and pow(base, result // divisor, prime) == 1:
            result //= divisor
    assert pow(base, result, prime) == 1
    assert all(pow(base, result // q, prime) != 1 for q in factors if result % q == 0)
    return result


def allows(base, exponent, factors):
    phase = (exponent & -exponent).bit_length() - 1
    if base == 2:
        return phase == 24
    if base == R:
        return phase == 1 and all(exponent % q != 0 for q in factors if 2 < q < 67)
    return phase >= (8 if base == Z else 18)


def competing_paths():
    previous = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-capping-paths.py')))
    binary = previous['BINARY']
    path_cap = previous['path_cap']
    horizon = 10**12
    _, values = multiplier_catalogue((horizon + 1) // 223)
    first = 1108813087
    second = 5091590143
    grandparent = 567712300543

    @cache
    def parents(p, lower, upper):
        end = bisect_right(values, (upper + 1) // p)
        candidates = [p*t - 1 for t in values[:end] if p*t - 1 >= lower]
        # Every prescribed parent screened by the cofactor catalogue lies below this.
        assert all(q > 19423 for q in candidates)
        return SUPPLIERS['certify_primes'](candidates)

    def abundance(p):
        return Fraction(p + 1, p)

    @cache
    def upper_path(p, minimum=0):
        bound = path_cap(max(2*p - 1, horizon + 1, minimum))
        for q in parents(p, minimum, horizon):
            bound = max(bound, abundance(q)*upper_path(q))
        return bound

    assert parents(START, 2*START - 1, second) == (first, second)
    assert parents(first, 2*first - 1, grandparent) == (grandparent,)
    assert first + 1 == 32 * 223 * START and second + 1 == 2**15 * START
    previous['check_orders'](first, (2, 3, 3, 29, 29, 89, 823),
                            ((2, 554406543), (R, 1108813086), (Z, 1108813086), (W, 38234934)))

    # Separate every eligible terminal in the prime-tested part of the old tail.
    prime_limit = binary['PRIME_TEST_LIMIT']
    trial = []
    for i, j, h in product(range(7), repeat=3):
        odd = R**i * Z**j * W**h
        cost = 1 + j % 2
        while (p := (odd << cost) - 1) <= prime_limit:
            if p > binary['TERMINAL_CUTOFF'] and p not in (R, Z, W):
                trial.append(p)
            cost += 2
    terminals = SUPPLIERS['certify_primes'](sorted(trial))
    mandatory_tops = {34057: (68113, 544903), 126943: (126943, 16248703),
                      131071: (131071, 4194271)}
    optional_tops = {524287: (524287, 1048573), 544927: (544927, 243037441)}
    five = mandatory_tops | optional_tops
    assert {p for p in terminals if p <= 2000000} == set(five)
    rest = binary['terminal_tail'](W) - sum(Fraction(2, p+1) for p in terminals)
    assert 0 < rest < 1
    groups = binary['small_groups'](W)
    known = prod(abundance(p) for group in groups for p in group) * abundance(31) * abundance(START)
    known *= abundance(68113) * prod(abundance(p) for p in mandatory_tops)
    extra_caps = {p: abundance(p)*upper_path(p) for p in terminals if p not in five}
    common = upper_path(63463, previous['LARGE_PARENT_OF_63463'])
    common *= upper_path(16381, previous['PARENT_FLOORS'][16381])
    common *= prod(extra_caps.values()) / (1-rest)
    threshold = 2 - Fraction(1, 2**798)
    for present, include_524287, include_544927 in product((False, True), repeat=3):
        lower = known
        bound = common
        if present:
            lower *= abundance(first)
            bound *= upper_path(first, grandparent)
        else:
            bound *= upper_path(START, second)*upper_path(223, previous['PARENT_FLOORS'][223])
        included = dict(mandatory_tops)
        for p, use in ((524287, include_524287), (544927, include_544927)):
            if use:
                included[p] = optional_tops[p]
                lower *= abundance(p)
        for top, floor in included.values():
            bound *= upper_path(top, floor)
        upper = lower*bound
        if not (include_524287 and include_544927):
            assert upper < threshold
            continue
        assert lower < threshold < 2 < upper
        needed = [(68113, 544903), (524287, 1048573)]
        if present:
            needed.append((131071, 4194271))
            assert upper / extra_caps[2031103] < threshold
        for top, parent in needed:
            assert upper / upper_path(top, parent) * upper_path(top, parent+1) < threshold
        print(f'First parent present={present}, required edges={needed}, '
              f'upper abundance={float(upper):.10f} (rounded)')


def verify():
    primes = reachable_primes()
    factored = {p: factorint(p - 1) for p in primes}
    distinct = sorted({int(q) for factors in factored.values() for q in factors})
    assert tuple(distinct) == SUPPLIERS['certify_primes'](distinct)
    endpoints = []
    for prime, factors in factored.items():
        assert prod(q**n for q, n in factors.items()) == prime - 1
        for base in (2, R, Z, W):
            exponent = order(base, prime, factors)
            if allows(base, exponent, factors):
                endpoints.append((prime, base, exponent))
    assert endpoints == [(LIMIT, R, 24712692048218)]
    assert SUPPLIERS['certify_primes']([12356346024109]) == (12356346024109,)
    assert LIMIT + 1 == 128 * START * 33548287 and 33548287 + 1 == 2048 * 16381
    print(f'{len(primes)} reachable primes through {LIMIT}; direct-origin candidates: {endpoints}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    verify()
    competing_paths()
