"""Exact finite trees for Odd55.md. Run with Python 3 and SymPy."""
from bisect import bisect_left, bisect_right
from functools import lru_cache
from math import isqrt, prod
from costcalc54 import certified, h

if not __debug__:
    raise RuntimeError("Enable assertions")

BUDGET = 2**60
SIEVE = 5_000_000
flags = bytearray([1]) * (SIEVE + 1)
flags[0:2] = bytes(2)
for p in range(2, isqrt(SIEVE) + 1):
    if flags[p]:
        for j in range(p*p, SIEVE+1, p):
            flags[j] = 0
primes = [p for p, flag in enumerate(flags) if flag]


@lru_cache(None)
def prime(p):
    if p <= SIEVE:
        return bool(flags[p])
    assert isqrt(p) <= SIEVE
    for q in primes:
        if q*q > p:
            break
        if p % q == 0:
            return False
    return True


def free_candidates(exponents, used, budget, lower, upper):
    """Cover both repeated and simple choices of the least unchosen base."""
    end = min(upper, isqrt(2*budget))
    assert end <= SIEVE
    yield from primes[bisect_left(primes, lower):bisect_right(primes, end)]
    if end >= upper:
        return

    # Larger bases must be simple. Their odd outputs use only earlier bases.
    divisors = [1]
    for q, e in exponents.items():
        for d in divisors[:]:
            for _ in range(e - used.get(q, 0)):
                d *= q
                if d > budget:
                    break
                divisors.append(d)
    for d in divisors:
        power = 2*d
        while power-1 <= upper:
            p = power-1
            if p >= lower and p > end and prime(p):
                yield p
            power *= 2


def run(odd_prime):
    states = maximum = 0

    def visit(exponents, used, num, den, budget, pending, lower):
        nonlocal states, maximum
        states += 1
        assert 0 < num < den and budget >= 1
        if pending:
            p = max(pending)
            assert p >= lower and p not in exponents
            choices = (p,)
            first = pending[p]
            rest = pending.copy()
            del rest[p]
        else:
            upper = den * (budget.bit_length()+2) // (den-num)
            maximum = max(maximum, upper)
            if upper < lower:
                return
            choices = free_candidates(exponents, used, budget, lower, upper)
            first = 1
            rest = {}

        for p in choices:
            if p in exponents:
                continue
            cutoff = lower if pending else p+1
            e = first
            x = p**e
            while h(x) <= budget:
                if num*(x+1) < den*x:
                    selected = exponents | {p: e}
                    remaining = budget // h(x)
                    new = rest.copy()
                    counts = used.copy()
                    for q, t in certified(h(x)).items():
                        counts[q] = counts.get(q, 0)+t
                        if q in selected:
                            if counts[q] > selected[q]:
                                break
                        elif q < cutoff:
                            break
                        else:
                            new[q] = counts[q]
                    else:
                        minimum = prod(h(q**t) for q, t in new.items())
                        if minimum <= remaining:
                            visit(selected, counts, num*(x+1), den*x,
                                  remaining, new, cutoff)
                e += 1
                x *= p

    if odd_prime:
        e = 1
        while 3**(e-1) <= BUDGET:
            x = 3**e
            outputs = certified(h(x))
            visit({3: e}, outputs | {3: 1}, x+1, 2*x, BUDGET//(x//3),
                  outputs, 5)
            e += 1
    else:
        visit({}, {}, 1, 2, BUDGET, {}, 3)
    return states, maximum


if __name__ == "__main__":
    for odd_prime, expected in [(True, (164358, 183628770)),
                                (False, (535491, 3684665488))]:
        result = run(odd_prime)
        print("odd prime" if odd_prime else "no fixed seeds", result, flush=True)
        assert result == expected
