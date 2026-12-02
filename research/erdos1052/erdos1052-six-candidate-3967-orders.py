"""Certify new forbidden divisors of the exponent at 3967 in the six-candidate branch."""

from fractions import Fraction
from math import isqrt
from subprocess import run


R = 3967
SEED = 167772161
W = (15391, 15619, 16651, 17029, 17839, 18121)
POSSIBLY_REPEATED = frozenset((R, SEED, *W))
SMALL_SIMPLE = frozenset((3, 5, 7, 19, 31, 223, 607))
PARENTS = {3: 5, 5: 19, 7: 223, 19: 607, 31: R, 607: 19423, 8191: 16381}
PRIOR = frozenset((3, 5, 11, 13, 17, 23, 29, 31, 41, 47, 53, 137, 173, 193, 233, 281, 443, 491))
EXTRA = {
    7: (3896401840682879646343, 1973),
    37: (62572089065958942262920177891293549530354225993, 13),
    89: (238944709, 5),
    101: (72793529,),
    103: (711234983,),
    107: (23376159139563696636449,),
    109: (188916391125308234543,),
    149: (1567854236958263,),
    151: (3031501973,),
    181: (129262961,),
    197: (972748467167,),
}
PRIME_LIMIT = 1_000_000
DIVISOR_LIMIT = 20_000


def smallest_factors(limit):
    factors = list(range(limit + 1))
    for divisor in range(2, isqrt(limit) + 1):
        if factors[divisor] != divisor:
            continue
        for value in range(divisor**2, limit + 1, divisor):
            if factors[value] == value:
                factors[value] = divisor
    return factors


def factor_counts(value, sieve):
    counts = {}
    while value > 1:
        p = sieve[value]
        counts[p] = counts.get(p, 0) + 1
        value //= p
    return counts


def violates_simple_rules(p, parent):
    return ((p < 2224 and p not in SMALL_SIMPLE) or (p != 5 and p % 3 == 2)
            or PARENTS.get(p, parent) != parent)


def incompatible_tree(p, sieve):
    seen = set()
    pending = [(R, p)]
    while pending:
        parent, prime = pending.pop()
        if prime in POSSIBLY_REPEATED:
            continue
        if prime in seen or violates_simple_rules(prime, parent):
            return True
        seen.add(prime)
        for child, count in factor_counts(prime + 1, sieve).items():
            if child == 2 or child in POSSIBLY_REPEATED:
                continue
            if count > 1:
                return True
            pending.append((prime, child))
    return False


def check_paths():
    primes = sorted(set(PARENTS) | set(PARENTS.values()) | {p for path in EXTRA.values() for p in path})
    script = f'v={primes}; print(prod(i=1,#v,isprime(v[i])));\n'
    result = run(['gp', '-fq'], input=script, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == '1' and not result.stderr.strip()
    assert all((parent + 1) % child == 0 for child, parent in PARENTS.items())
    for d, path in EXTRA.items():
        assert not POSSIBLY_REPEATED.intersection(path)
        assert pow(R, d, path[0]) == path[0] - 1
        assert all((p + 1) % q == 0 for p, q in zip(path, path[1:]))
        parent = path[-2] if len(path) > 1 else R
        assert violates_simple_rules(path[-1], parent), (d, path)


def half_order(p, sieve):
    odd = (p - 1) // ((p - 1) & -(p - 1))
    if pow(R, odd, p) != p - 1:
        return None
    for q in factor_counts(odd, sieve):
        while odd % q == 0 and pow(R, odd // q, p) == p - 1:
            odd //= q
    return odd


def reject_divisors(sieve):
    witnessed = {}
    baseline = PRIOR | EXTRA.keys()
    for prime in range(3, PRIME_LIMIT + 1, 2):
        if sieve[prime] != prime or prime in POSSIBLY_REPEATED:
            continue
        d = half_order(prime, sieve)
        if d is None or d == 1 or d > DIVISOR_LIMIT or d in witnessed or any(d % q == 0 for q in baseline):
            continue
        if incompatible_tree(prime, sieve):
            witnessed[d] = prime
    return witnessed


def verify():
    check_paths()
    sieve = smallest_factors(PRIME_LIMIT + 1)
    witnesses = reject_divisors(sieve)
    excluded = set(witnesses) | PRIOR | EXTRA.keys()
    assert all(any(e % d == 0 for d in excluded) for e in range(7, 67, 2))
    assert not any(67 % d == 0 for d in excluded)
    assert all(any(p % d == 0 for d in excluded) for p in range(3, 67) if sieve[p] == p)
    assert R**67 > 2**800
    assert 2**23 > 810 and SEED**128 > 2**810 and min(W)**512 > 2**810
    repeated_cap = (1 + Fraction(1, 2**800)) * (1 + Fraction(1, 2**810))**3
    assert (2 - Fraction(1, 2**798)) * repeated_cap < 2
    print(f'{len(witnesses)} sieve witnesses and {len(EXTRA)} large-factor paths.')
    print('The exponent at 3967 is at least 67 and is prime if below 4489.')
    print('The simple forest has abundance greater than 2 - 2^-798 in the fixed-167772161 branch.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
