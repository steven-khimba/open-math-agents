"""Replay the near-saturation supplier shells in the fixed-167772161 branch."""

from math import prod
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


def certify_primes(candidates):
    script = f'v={candidates}; for(i=1,#v,if(isprime(v[i]),print(v[i])));\n'
    result = run(['gp', '-fqs', '256M'], input=script, text=True, capture_output=True, check=True)
    assert not result.stderr.strip(), result.stderr
    return tuple(map(int, result.stdout.split()))


def verify():
    check_small_shell()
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


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
