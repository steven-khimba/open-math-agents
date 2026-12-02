"""Check forced-prime obstructions on the binary and repeated exponents."""

from fractions import Fraction
from math import isqrt, prod
from subprocess import run


Z = 167772161
W = (15391, 15619, 16651, 17029, 17839, 18121)
REPEATED = frozenset((3967, Z, *W))
SMALL_SIMPLE = frozenset((3, 5, 7, 19, 31, 223, 607))
PARENT = {3: 5, 5: 19, 7: 223, 19: 607, 31: 3967, 607: 19423, 8191: 16381}
BINARY_PHASE = 23
STEP = 1 << (BINARY_PHASE + 2)
STRIDE_LIMIT = 2_000_000

# Each path starts at a prime of the source's least exponent in this phase.
PHASE_PATHS = {
    Z: {
        1: (14073749003304961, 7036874501652481, 911),
        2: (41,),
        3: (17,),
        4: (1601,),
        5: (80976641,),
        6: (257,),
        8: (26113, 11),
        9: (187438081, 13),
        10: (59393,),
        12: (7569409, 5),
        13: (46809089,),
        15: (65537,),
        20: (799014913, 399507457, 7),
        21: (754974721, 377487361, 7),
        23: (96502546433,),
        26: (2766093156353,),
        28: (78383153153,),
        29: (3221225473, 79),
        31: (4728758992897, 2364379496449, 5),
        32: (77309411329, 5),
    },
    15391: {
        10: (40961,),
        12: (163841,),
        14: (65537,),
        20: (81788929, 5),
        21: (3313500161,),
        23: (1224736769,),
        25: (2281701377,),
        27: (30378035249153,),
        28: (3221225473, 79),
        30: (3122441224193,),
        32: (95906619719681,),
    },
    15619: {
        10: (151553,),
        11: (65537,),
        12: (114689,),
        14: (69206017, 7),
        15: (2424833,),
        17: (5767169,),
        18: (221249537,),
        21: (2130706433,),
        22: (63308824577,),
        24: (1248392642561,),
        27: (844766380033, 17),
        28: (83214991361,),
    },
    16651: {15: (65537,), 20: (23068673,), 32: (2800318676993,)},
    17029: {
        14: (17006593, 11),
        15: (65537,),
        16: (1398691987457,),
        20: (591711436801, 17),
        22: (1330005409793,),
        25: (1811939329, 5),
        26: (5894305742849,),
        30: (83751862273, 71),
        34: (1140983831986177, 570491915993089, 5),
    },
    17839: {
        12: (389128193,),
        13: (383631361, 227),
        14: (296452097,),
        15: (65537,),
        20: (3175088129,),
        21: (287783780353, 7),
        22: (25912410113,),
        27: (3221225473, 79),
        29: (5422396211201,),
        30: (139554224865281,),
        32: (5841155522561,),
    },
    18121: {
        14: (3735553, 113),
        15: (389349377,),
        16: (149247098881, 7),
        17: (786433, 11),
        18: (2112547717121,),
        19: (24496832513,),
        20: (3479175169, 5),
        21: (2910846977,),
        23: (36104568833,),
        24: (123010547713, 51631, 7),
        25: (1811939329, 5),
        26: (3892314113,),
        27: (185488900097,),
        30: (12646531203073, 31),
        31: (77309411329, 5),
        33: (2048235543724033, 7),
    },
}


def forbidden_simple(parent, child):
    return ((child < 2224 and child not in SMALL_SIMPLE)
            or (child != 5 and child % 3 == 2)
            or PARENT.get(child, parent) != parent)


def check_phase_paths():
    primes = sorted(REPEATED | set(PARENT) | set(PARENT.values())
                    | {q for by_phase in PHASE_PATHS.values() for path in by_phase.values() for q in path})
    script = f'v={primes}; print(prod(i=1,#v,isprime(v[i])));\n'
    result = run(['gp', '-fq'], input=script, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == '1' and not result.stderr.strip()
    assert pow(2, 1 << BINARY_PHASE, Z) == Z - 1
    assert all((p + 1) % q == 0 for q, p in PARENT.items())
    for base, by_phase in PHASE_PATHS.items():
        for phase, path in by_phase.items():
            assert not REPEATED.intersection(path)
            assert pow(base, 1 << phase, path[0]) == path[0] - 1
            assert all((p + 1) % q == 0 for p, q in zip(path, path[1:]))
            parent = path[-2] if len(path) > 1 else base
            assert forbidden_simple(parent, path[-1]) or (
                len(path) > 1 and (parent + 1) % path[-1]**2 == 0)
    minima = dict(zip((Z, *W), (1, 9, 9, 11, 14, 11, 14), strict=True))
    for base, phase in minima.items():
        while phase in PHASE_PATHS[base]:
            phase += 1
        minima[base] = phase
    assert tuple(minima.values()) == (7, 9, 9, 11, 17, 11, 22)
    assert sum(map(len, PHASE_PATHS.values())) == 82
    print(f'82 certified phase exclusions. Minimum phases: {minima}')


def sieve_progression():
    divisor_limit = isqrt(STEP * STRIDE_LIMIT + 1)
    assert divisor_limit < STEP + 1 and divisor_limit > STRIDE_LIMIT
    primes = bytearray(b'\x01') * (divisor_limit + 1)
    primes[:2] = b'\x00\x00'
    for p in range(2, isqrt(divisor_limit) + 1):
        if primes[p]:
            primes[p*p::p] = b'\x00' * ((divisor_limit - p*p) // p + 1)

    candidates = bytearray(b'\x01') * (STRIDE_LIMIT + 1)
    candidates[0] = 0
    smallest = list(range(STRIDE_LIMIT + 1))
    for p in range(3, divisor_limit + 1, 2):
        if not primes[p]:
            continue
        first = (-pow(STEP, -1, p)) % p
        if first <= STRIDE_LIMIT:
            candidates[first::p] = b'\x00' * ((STRIDE_LIMIT - first) // p + 1)
        if p*p <= STRIDE_LIMIT:
            for value in range(p*p, STRIDE_LIMIT + 1, p):
                if smallest[value] == value:
                    smallest[value] = p
    small_children = [p for p in range(3, 2224, 2) if primes[p] and p != 223] + [8191]
    assert primes[8191]
    return candidates, smallest, small_children


def odd_half_order(prime, stride, smallest):
    d = stride // (stride & -stride)
    power = pow(2, 1 << BINARY_PHASE, prime)
    if pow(power, d, prime) != prime - 1:
        return None
    remaining = d
    while remaining > 1:
        q = smallest[remaining]
        while remaining % q == 0:
            remaining //= q
        while d % q == 0 and pow(power, d // q, prime) == prime - 1:
            d //= q
    return d


def check_binary_indices():
    candidates, smallest, small_children = sieve_progression()
    witnessed = {}
    for stride, prime_flag in enumerate(candidates):
        if not prime_flag:
            continue
        p = STEP * stride + 1
        d = odd_half_order(p, stride, smallest)
        if d is None or d == 1 or d in witnessed:
            continue
        assert p not in REPEATED
        if forbidden_simple(2, p):
            witnessed[d] = (p,)
        else:
            for q in small_children:
                if (p + 1) % q == 0 and forbidden_simple(p, q):
                    witnessed[d] = (p, q)
                    break

    assert witnessed[3] == (1107296257, 17)
    assert witnessed[7] == (469762049,)
    assert witnessed[125] == (4194304001,)
    prime_count = sum(smallest[d] == d for d in witnessed)
    assert (len(witnessed), prime_count) == (38725, 6012)

    powers = {}
    for d in sorted(witnessed):
        if d > 10_000:
            break
        q = smallest[d]
        remainder = d
        while remainder % q == 0:
            remainder //= q
        if remainder == 1:
            powers.setdefault(q, d)
    density = prod(Fraction(d - 1, d) for d in powers.values())
    assert len(powers) == 249 and density < Fraction(381, 1000)
    print(f'{len(witnessed)} forbidden binary divisors, including {prime_count} primes.')
    print(f'Prime-power restrictions through 10000 leave density at most {float(density):.9f} among odd indices.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    check_phase_paths()
    check_binary_indices()
