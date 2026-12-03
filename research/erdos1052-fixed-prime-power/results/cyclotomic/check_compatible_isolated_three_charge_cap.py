from fractions import Fraction
from functools import cache
from check_isolated_three_charge_cap import (
    LAST_CANDIDATES, MAX_CHARGE, NEUTRAL_CAP, TRIAL_PRIMES,
    allowed_charge_starts, certified_heights,
)


SMALL_SIEVE = tuple(prime for prime in TRIAL_PRIMES if prime <= 101)


def first_profile(q, first):
    @cache
    def charge(p):
        n, valuation = p + 1, 0
        while n % q == 0:
            n //= q
            valuation += 1
        return valuation

    @cache
    def closure(p):
        n = p + 1
        n //= n & -n
        n //= q ** charge(p)
        seen = {p}
        for divisor in TRIAL_PRIMES:
            if divisor * divisor > n:
                break
            if n % divisor == 0:
                n //= divisor
                seen.update(closure(divisor))
        if n > 1:
            seen.update(closure(n))
        return frozenset(seen)

    @cache
    def path_cap(p, depth):
        if depth == 0:
            return Fraction(p + 1, p - 1)
        tail = 1 + Fraction(2, 14*p - 2)
        for multiplier in (2, 8):
            supplier = multiplier * p - 1
            if supplier == q or charge(supplier):
                continue
            if any(supplier % prime == 0 and supplier != prime for prime in SMALL_SIEVE):
                continue
            tail = max(tail, path_cap(supplier, depth - 1))
        return min(Fraction(p + 1, p - 1), Fraction(p + 1, p) * tail)

    boxes = tuple(map(closure, first))
    required, blocked = [], []
    for i, p in enumerate(first):
        required.append(sum(1 << j for j in range(i) if first[j] in boxes[i]))
        blocked.append(sum(1 << j for j in range(i) if first[j] not in boxes[i] and boxes[i] & boxes[j]))
    caps = tuple(path_cap(p, 6) for p in first)
    profile = {}
    def visit(i, selected, spent, gain):
        if i == len(first):
            profile[spent] = max(gain, profile.get(spent, 0))
            return
        visit(i+1, selected, spent, gain)
        if selected & required[i] == required[i] and not selected & blocked[i]:
            visit(i+1, selected | (1 << i), spent+charge(first[i]), gain*caps[i])
    visit(0, 0, 0, Fraction(1))
    neutral = NEUTRAL_CAP
    for p, old_cap in ((7, Fraction(64, 51)), (31, Fraction(256, 243)), (127, Fraction(64, 63))):
        neutral *= min(old_cap, path_cap(p, 6)) / old_cap
    return neutral, profile


def verified_heights(q, starts, size=17):
    neutral, profile = first_profile(q, starts[:size])
    tail = [Fraction(1)]
    for w in range(MAX_CHARGE):
        p = starts[w+size] if w+size < len(starts) else starts[-1]+1
        tail.append(tail[-1] * Fraction(p + 1, p - 1))
    result = []
    for w in range(1, MAX_CHARGE+1):
        cap = neutral * max(gain * tail[w - spent] for spent, gain in profile.items() if spent <= w)
        power = q**w
        normalized = Fraction(power, 2 ** (power.bit_length() - 1))
        if normalized <= cap:
            continue
        for t in range(2, 16):
            if normalized / ((1 + Fraction(1, 2 ** (2**t))) * (1 + Fraction(1, 2**(t+1) + 1))) > cap:
                result.append((w,t))
                break
    return result

if __name__ == '__main__':
    total = added = improved = 0
    for q, last in LAST_CANDIDATES.items():
        starts = allowed_charge_starts(q, last)
        assert len(starts) == MAX_CHARGE and starts[-1] == last
        previous = dict(certified_heights(q, starts))
        current = dict(verified_heights(q, starts))
        assert all(w in current and current[w] <= height for w, height in previous.items())
        extra = [(w, height) for w, height in current.items() if w not in previous]
        stronger = [(w, height, previous[w]) for w, height in current.items() if w in previous and height < previous[w]]
        total += len(current)
        added += len(extra)
        improved += len(stronger)
        print(q, 'excluded (w, height)', list(current.items()))
        print(q, 'new lanes', extra, 'earlier thresholds (w, new, old)', stronger)
    print(total, 'verified width-free height lanes;', added, 'new and', improved, 'earlier thresholds')
