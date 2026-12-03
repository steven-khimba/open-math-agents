from fractions import Fraction
from functools import cache
from math import isqrt


MAX_CHARGE = 180
LAST_CANDIDATES = {
    11: 4_803_391,
    17: 9_570_523,
    19: 5_864_197,
    23: 69_054_463,
    41: 96_395_263,
    53: 296_249_011,
}
NEUTRAL_CAP = (
    Fraction(4, 3) * Fraction(64, 51) * Fraction(256, 243)
    * Fraction(64, 63) / (1 - Fraction(8, 3 * (2**13 - 2)))
)


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * ((limit - start) // prime + 1)
    return tuple(value for value, prime in enumerate(sieve) if prime)


TRIAL_PRIMES = primes_through(isqrt(max(LAST_CANDIDATES.values()) + 1))


def is_prime(p):
    for divisor in TRIAL_PRIMES:
        if divisor * divisor > p:
            return p > 1
        if p % divisor == 0:
            return False
    return True


def allowed_charge_starts(q, last):
    @cache
    def child_closure(p):
        if p == q or p % 3 != 1:
            return None
        descendants = proper_descendants(p)
        return None if descendants is None else descendants | {p}

    def proper_descendants(p):
        odd = p + 1
        odd //= odd & -odd
        while odd % q == 0:
            odd //= q
        seen = set()
        for divisor in TRIAL_PRIMES:
            if divisor * divisor > odd:
                break
            if odd % divisor:
                continue
            odd //= divisor
            if odd % divisor == 0:
                return None
            child = child_closure(divisor)
            if child is None or seen & child:
                return None
            seen.update(child)
        if odd > 1:
            child = child_closure(odd)
            if child is None or seen & child:
                return None
            seen.update(child)
        return frozenset(seen)

    first = next(p for p in (2*q-1, 4*q-1, 6*q-1) if p % 3 == 1)
    return [
        p for p in range(first, last + 1, 6*q)
        if proper_descendants(p) is not None and is_prime(p)
    ]


def certified_heights(q, starts):
    cap = NEUTRAL_CAP
    heights = []
    for w, p in enumerate(starts, 1):
        cap *= Fraction(p+1, p-1)
        power = q**w
        normalized = Fraction(power, 2 ** (power.bit_length() - 1))
        if normalized <= cap:
            continue
        t = 2
        while normalized / ((1 + Fraction(1, 2 ** (2**t))) * (1 + Fraction(1, 2**(t+1) + 1))) <= cap:
            t += 1
        heights.append((w, t))
    return heights


if __name__ == "__main__":
    total = 0
    for q, last in LAST_CANDIDATES.items():
        starts = allowed_charge_starts(q, last)
        assert len(starts) == MAX_CHARGE and starts[-1] == last
        heights = certified_heights(q, starts)
        total += len(heights)
        print(q, "first eligible starts", starts[:5], "last", last, "excluded (w, t)", heights)
    assert total == 109
    print(total, "width-free finite height exclusions verified")
