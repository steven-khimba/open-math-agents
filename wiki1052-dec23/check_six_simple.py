#!/usr/bin/env python3
"""Exact abundance classification for the first five of six simple primes."""

from fractions import Fraction
from math import gcd

A0 = 10
L_INF = Fraction(333 * 333, 106 * 106 * 6)
L = L_INF * 2**A0 / (2**A0 + 1)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_upto(n: int) -> list[int]:
    return [p for p in range(3, n + 1, 2) if is_prime(p)]


def R(p: int) -> Fraction:
    return Fraction(p * (p + 1), p * p + 1)


def product(values) -> Fraction:
    out = Fraction(1)
    for value in values:
        out *= value
    return out


def unique_internal_supplier(xs: tuple[int, ...], p: int) -> bool:
    ys = xs + (p,)
    for q in ys:
        supplied = 0
        for r in ys:
            m = r + 1
            while m % q == 0:
                supplied += 1
                m //= q
        if supplied > 1:
            return False
    return True


PRIMES = primes_upto(20000)


def next_candidates(last: int):
    for p in PRIMES:
        if p > last:
            yield p


five_cores: list[tuple[int, ...]] = []
unbounded_four_cores: list[tuple[int, ...]] = []
finite_six: list[tuple[int, ...]] = []


def search(prefix: tuple[int, ...], value: Fraction):
    remaining = 5 - len(prefix)
    if len(prefix) == 4 and value > L:
        unbounded_four_cores.append(prefix)
        return
    if remaining == 0:
        if value > L:
            five_cores.append(prefix)
        return
    last = prefix[-1] if prefix else 2
    stopped = False
    for p in next_candidates(last):
        # All remaining primes exceed p and hence have smaller R.
        if value * R(p) ** remaining <= L:
            stopped = True
            break
        if unique_internal_supplier(prefix, p):
            search(prefix + (p,), value * R(p))
    assert stopped, (prefix, "prime table too short")


search((), Fraction(1))


def search_six(prefix: tuple[int, ...], value: Fraction):
    """List branches not already covered by an abundance-positive 4/5-prefix."""
    if len(prefix) == 4 and value > L:
        return
    if len(prefix) == 5 and value > L:
        return
    remaining = 6 - len(prefix)
    if remaining == 0:
        if value > L:
            finite_six.append(prefix)
        return
    last = prefix[-1] if prefix else 2
    stopped = False
    for p in next_candidates(last):
        if value * R(p) ** remaining <= L:
            stopped = True
            break
        if unique_internal_supplier(prefix, p):
            search_six(prefix + (p,), value * R(p))
    assert stopped, (prefix, "prime table too short in search_six")


search_six((), Fraction(1))

print("A0", A0, "L", L, float(L))
print("four cores over L", unbounded_four_cores)
print("exceptional five cores", len(five_cores))
print("finite residual six-tuples", len(finite_six))
print("largest sixth prime in finite residual", max(xs[-1] for xs in finite_six))

# Checks used in the written argument.
assert unbounded_four_cores == [(3, 5, 7, 13)]
assert all(__import__('functools').reduce(lambda x, p: x * R(p), xs, Fraction(1)) > L
           for xs in five_cores)
assert all(unique_internal_supplier(xs[:-1], xs[-1]) for xs in five_cores)


def residual_target(q: int, a: int) -> Fraction:
    return Fraction(133 * q * 2**a, 128 * (q + 1) * (2**a + 1))


def residual_upper(q: int, cutoff: int = 100_000) -> Fraction:
    """Upward-rounded product for repeated rows avoiding occupied 3 and 5."""
    scale = 10**18
    value = scale
    for p in primes_upto(cutoff):
        if p < 11 or p in (19, q):
            continue
        exponent = next(e for e in (2, 3, 4) if gcd(pow(p, e) + 1, 15) == 1)
        power = p**exponent
        value += (value + power - 1) // power
    return Fraction(value, scale) * Fraction(cutoff + 1, cutoff)


def integer_cap(upper: Fraction, target: Fraction) -> int:
    """If upper*(1+1/r) >= target, then r <= this cap."""
    assert upper < target
    return (upper / (target - upper)).__floor__()


def factor(p: int, exponent: int = 2) -> Fraction:
    return 1 + Fraction(1, p**exponent)


exception_caps = {}
assert five_cores == [
    (3, 5, 7, 19, q) for q in (31, 37, 43, 61, 67, 73, 103)
]

for q in (31, 37, 43, 61, 67, 73, 103):
    upper = residual_upper(q)
    target = residual_target(q, A0)
    if q == 31:
        # If 11^2 is absent, even the relaxed 11^3 row is insufficient.
        raised11 = upper / factor(11) * factor(11, 3)
        cap = integer_cap(raised11, target)
        assert factor(11) > Fraction(133 * q, 128 * (q + 1))
    elif q == 37:
        raised11 = upper / factor(11) * factor(11, 3)
        # Once 11^2 is forced, absence of 17^2 permits at most 17^4.
        raised17 = upper / factor(17) * factor(17, 4)
        cap = max(integer_cap(raised11, target), integer_cap(raised17, target))
        assert factor(11) * factor(17) > Fraction(133 * q, 128 * (q + 1))
        assert (17**3 + 1) % 3 == 0
    else:
        cap = integer_cap(upper, target)
    exception_caps[q] = cap

print("raw exception caps", exception_caps)
assert exception_caps == {
    31: 1580, 37: 1525, 43: 1129, 61: 126,
    67: 109, 73: 96, 103: 69,
}

# The largest internally admissible prime under the worst cap is 1543.
assert is_prime(1543) and unique_internal_supplier((3, 5, 7, 19, 31), 1543)
assert not any(is_prime(r) and unique_internal_supplier((3, 5, 7, 19, 31), r)
               for r in range(1544, 1581))
assert max(xs[-1] for xs in finite_six) <= 769
print("exception caps", exception_caps)
print("non-core theorem: p6 <= 1543")

