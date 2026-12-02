"""Screen proper sources by reserving a donor to a large outgoing prime."""

from array import array
from functools import cache
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
BASE = run_path(str(DIRECTORY / 'erdos1052-fermat-five-proper-five.py'))
LIMIT = 250_000
SEEDS = (5, 61, 641)
FROZEN = (3, 7, 11, 13, 29)
DEN = 641**2 * 5**4 * 61


def primes_through(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return tuple(i for i, flag in enumerate(sieve) if flag)


TRIAL = primes_through(16_000)


def prime(n):
    assert isqrt(n) <= TRIAL[-1]
    for d in TRIAL:
        if d*d > n:
            break
        if n % d == 0:
            return False
    return n >= 2


def order(base, q, divisors):
    length = q - 1
    for d in divisors:
        while length % d == 0 and pow(base, length//d, q) == 1:
            length //= d
    return length


def exponent_caps(width, target):
    # Ordered denominator recursion in the Fermat-five layer budget.
    bound = DEN
    for k in range(width, 1, -1):
        bound *= (k * target.numerator * bound) // target.denominator
    caps = []
    for p in SEEDS:
        e, power = 0, 1
        while power*p <= bound:
            e, power = e+1, power*p
        caps.append(e)
    return caps


def needs_ordinary(q, caps):
    divisors = BASE['FACTOR'](q-1)
    for p, cap in zip(SEEDS, caps):
        length = order(p, q, divisors)
        if length % 2 == 0 and length // 2 <= cap:
            return False
    return True


def small_rows():
    result = []
    for p in range(3, isqrt(LIMIT) + 1, 2):
        if p in FROZEN or p in SEEDS or not prime(p):
            continue
        x = p**{17: 3, 19: 4}.get(p, 2)
        while x <= LIMIT:
            if x % 4 == 1 and gcd(x + 1, prod(FROZEN)) == 1:
                result.append((p, x))
            x *= p
    return result


def seed_ceiling(p):
    # Bound the small seeded rows exactly up to LIMIT. Above LIMIT
    # their abundance is at most 1+1/(LIMIT+1).
    x = p**{5: 7, 61: 2, 641: 4}[p]
    options = []  # exact small contribution and upper tail multiplier
    while x <= LIMIT:
        if x % 4 == 1 and gcd(x + 1, prod(FROZEN)) == 1:
            options.append((x + 1, x, Fraction(1)))
        x *= p
    options.append((1, 1, Fraction(x+1, x)))
    return options


def coverage(outputs, width, donor_prime_floor=None):
    differences = [0] * (len(outputs) + 1)
    ordinary = width - len(SEEDS) - int(donor_prime_floor is not None)
    scale = 2**width
    remaining_bounds = [Fraction(LIMIT + 2, LIMIT + 1)**j for j in range(width + 1)]
    if donor_prime_floor is not None:
        # An odd reserved row supplying q has x >= 2q-1.
        least = donor_prime_floor
        remaining_bounds = [a * Fraction(2*least, 2*least-1) for a in remaining_bounds]
    choices = small_rows()
    for seeds in product(*(seed_ceiling(p) for p in SEEDS)):
        seed_n = DEN * prod(n for n, d, k in seeds)
        seed_d = scale * prod(d for n, d, k in seeds)
        seed_tail = prod(k for n, d, k in seeds)
        for k in range(ordinary + 1):
            bound = seed_tail * remaining_bounds[ordinary - k]
            for rows in combinations(choices, k):
                if len({p for p, x in rows}) != k:
                    continue
                n = seed_n * prod(x + 1 for p, x in rows)
                d = seed_d * prod(x for p, x in rows)
                first = bisect_left(outputs, (n + d - 1) // d)
                stop = bisect_right(outputs, n*bound.numerator // (d*bound.denominator))
                if first < stop:
                    differences[first] += 1
                    differences[stop] -= 1
    result = set()
    active = 0
    for value, difference in zip(outputs, differences):
        active += difference
        if active:
            result.add(value)
    return result


def verify(width):
    inputs, target, caps, _ = BASE['stage_parameters'](641)
    assert prod(p**e for p, e in inputs.items()) == DEN
    all_outputs = list(BASE['SOURCE']['output_windows'](DEN, width, target, caps))
    # For p=3 mod 4, every nonzero square mod p has odd order.
    # Such a base cannot supply p at any exponent.
    prime_outputs = [q for q in all_outputs if prime(q)]
    caps_for_seeds = exponent_caps(width, target)
    eligible = [q for q in prime_outputs if needs_ordinary(q, caps_for_seeds)]
    odd_order = {q for q in prime_outputs if q % 4 == 3
                 and all(pow(b, (q-1)//2, q) == 1 for b in SEEDS)}
    assert odd_order <= set(eligible)
    simple = coverage(eligible, width)
    reverse = coverage(eligible, width, min(eligible))
    assert reverse <= simple
    first = min(simple - reverse, default=None)
    result = (len(all_outputs), len(prime_outputs), tuple(caps_for_seeds), len(eligible),
              len(simple), len(reverse), first, len(odd_order),
              len(odd_order & simple), len(odd_order & reverse))
    print(width, 'prime', result, flush=True)
    expected_prime = {
        6: (160828, 24690, (497, 194, 123), 24690, 19910, 12104, 244801231, 1529, 1220, 751),
        7: (80414, 12658, (1003, 392, 249), 12658, 12540, 10161, 122536133, 772, 762, 591),
    }
    assert result == expected_prime[width]
    comp = []
    prime_set = set(prime_outputs)
    frozen_product = prod(FROZEN)
    for output in all_outputs:
        if output in prime_set or gcd(output, frozen_product) != 1:
            continue
        # A prime factor q > LIMIT is unique since LIMIT squared exceeds O.
        # Remove every small factor that can accompany q.
        q = output
        for d in TRIAL:
            if d > output // (LIMIT+1):
                break
            while q % d == 0:
                q //= d
        if q > LIMIT and prime(q) and needs_ordinary(q, caps_for_seeds):
            comp.append((output, q))
    outputs = [o for o, q in comp]
    floor = min(q for o, q in comp)
    control = coverage(outputs, width)
    reserved = coverage(outputs, width, floor)
    assert reserved <= control
    counts = len(outputs), floor, len(control), len(reserved)
    print(width, 'composite', counts, flush=True)
    assert counts == {6: (27031, 250543, 21790, 14654), 7: (11894, 251297, 11766, 10002)}[width]
    earlier = (set(eligible) - reverse) | (set(outputs) - reserved)
    control_exclusions = (set(eligible) - simple) | (set(outputs) - control)
    return all_outputs, caps_for_seeds, earlier, set(eligible) | set(outputs), control_exclusions


HIGH_DONOR = 10**7
FROZEN_CAP = 3*7*11**2*13*29
SCALE = 2**20


def frozen_part(n):
    part = 1
    for p in FROZEN:
        while n % p == 0:
            n //= p
            part *= p
    return part


@cache
def factors(n):
    parts = []
    for p in TRIAL:
        if p*p > n:
            break
        if n % p == 0:
            parts.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        parts.append(n)
    return tuple(parts)


def anonymous_rows(limit):
    for p in primes_through(isqrt(limit)):
        if p == 2 or p in SEEDS or p in FROZEN:
            continue
        x = p**{17: 3, 19: 4}.get(p, 2)
        while x <= limit:
            if x % 4 == 1:
                mask = frozen_part(x+1)
                if FROZEN_CAP % mask == 0:
                    yield p, x, mask
            x *= p


def donor_requirements(outputs, caps):
    # For q, record the first ordinary donor of each frozen multiplicity pattern.
    catalogue = {}
    for _, x, mask in anonymous_rows(HIGH_DONOR):
        for q in factors((x+1)//2):
            by_mask = catalogue.setdefault(q, {})
            by_mask[mask] = min(by_mask.get(mask, x), x)
    seed_masks = {}
    for p, cap in zip(SEEDS, caps):
        floor = {5: 7, 61: 2, 641: 4}[p]
        seed_masks[p] = {e: frozen_part(p**e+1) for e in range(floor, cap+1)
                         if pow(p, e, 4) == 1}

    @cache
    def least_donor(q, available):
        for p, cap in zip(SEEDS, caps):
            period = order(p, q, factors(q-1))
            if period % 2:
                continue
            for e in range(period//2, cap+1, period):
                mask = seed_masks[p].get(e)
                if mask is not None and available % mask == 0:
                    return 0
        compatible = [x for mask, x in catalogue.get(q, {}).items() if available % mask == 0]
        return min(compatible, default=max(HIGH_DONOR+1, 2*q-1))

    return [max(least_donor(q, gcd(o, FROZEN_CAP)) for q in factors(o)) for o in outputs]


def seeded_options(p):
    x = p**{5: 7, 61: 2, 641: 4}[p]
    while x <= LIMIT:
        mask = frozen_part(x+1)
        if x % 4 == 1 and FROZEN_CAP % mask == 0:
            yield x+1, x, mask, Fraction(1)
        x *= p
    yield 1, 1, 1, Fraction(x+1, x)


def cohort_envelopes(outputs, width, ordinary):
    # At the first compatible O, record an upper bound before applying the
    # reserved donor abundance. Prefix maxima give the best such cap at each O.
    envelopes = {}
    base = list(anonymous_rows(LIMIT))
    seeds = []
    for opts in product(*(seeded_options(p) for p in SEEDS)):
        mask = prod(o[2] for o in opts)
        if FROZEN_CAP % mask:
            continue
        seeds.append((DEN*prod(o[0] for o in opts), 2**width*prod(o[1] for o in opts),
                      mask, prod(o[3] for o in opts)))
    # With a donor above LIMIT, its abundance is at most 1+1/LIMIT.
    minimum_high = outputs[0]*SCALE*LIMIT//(LIMIT+1)
    for k in range(ordinary+1):
        extra = Fraction(LIMIT+2, LIMIT+1)**(ordinary-k)
        for rows in combinations(base, k):
            if len({p for p, x, m in rows}) != k:
                continue
            mask = prod(m for p, x, m in rows)
            if FROZEN_CAP % mask:
                continue
            n = prod(x+1 for p, x, m in rows)
            d = prod(x for p, x, m in rows)
            for sn, sd, sm, tail in seeds:
                combined = sm*mask
                if FROZEN_CAP % combined:
                    continue
                num, den = n*sn, d*sd
                low = (num+den-1)//den
                if low > outputs[-1]:
                    continue
                high = num*SCALE*extra.numerator*tail.numerator // (den*extra.denominator*tail.denominator)
                if high + 1 < minimum_high:
                    continue
                idx = bisect_left(outputs, low)
                envelope = envelopes.get(combined)
                if envelope is None:
                    envelope = array('q', [0])*len(outputs)
                    envelopes[combined] = envelope
                if high > envelope[idx]:
                    envelope[idx] = high
    best = [0]*len(outputs)
    for mask, envelope in envelopes.items():
        maximum = 0
        for i, o in enumerate(outputs):
            maximum = max(maximum, envelope[i])
            if o % mask == 0:
                best[i] = max(best[i], maximum)
    return best


def extended(width, outputs, caps, earlier, old_cohort, old_control_exclusions):
    floors = donor_requirements(outputs, caps)
    control = cohort_envelopes(outputs, width, width-3)
    reserved = cohort_envelopes(outputs, width, width-4)
    baseline = set()
    extra = set()
    for o, donor, unrestricted, bound in zip(outputs, floors, control, reserved):
        if unrestricted < o*SCALE:
            baseline.add(o)
        elif donor > LIMIT and bound < (o*SCALE*donor)//(donor+1):
            extra.add(o)
    # For frozen-coprime outputs the constrained small-row combinations
    # reproduce the original unreserved intervals exactly.
    assert baseline & old_cohort == old_control_exclusions
    excluded = earlier | baseline | extra
    numbers = (len(outputs), sum(f > LIMIT for f in floors), sum(f > HIGH_DONOR for f in floors),
               len(baseline), len(extra), len(excluded), len(excluded-earlier),
               sum(gcd(o,FROZEN_CAP)>1 for o in excluded-earlier))
    print(width, 'all cohorts', numbers, flush=True)
    expected = {
        6: (160828, 158057, 156940, 29219, 50300, 79519, 54556, 35663),
        7: (80414, 77760, 77152, 700, 13334, 14034, 9645, 5846),
    }
    assert numbers == expected[width]
    assert excluded == baseline | extra


def check_catalogue():
    direct = set()
    for x in range(5, 5001, 4):
        parts = BASE['FACTOR'](x)
        if len(parts) != 1:
            continue
        ((p, e),) = parts.items()
        if p in FROZEN or p in SEEDS or e < {17: 3, 19: 4}.get(p, 2):
            continue
        mask = frozen_part(x+1)
        if FROZEN_CAP % mask == 0:
            direct.add((p, x, mask))
    assert set(anonymous_rows(5000)) == direct


if __name__ == '__main__':
    check_catalogue()
    for width in (6, 7):
        extended(width, *verify(width))
