"""Exact abundance bounds in the four-simple-odd-prime case."""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def primes(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for r in range(2, isqrt(limit) + 1):
        if flags[r]:
            flags[r*r::r] = b"\0" * ((limit-r*r)//r + 1)
    return [r for r in range(11, limit+1) if flags[r] and r != 13]


def factor(r, k=2):
    return 1 + F(1, r**k)


def target(a):
    return F(65, 64) / (1 + F(1, 2**a))


def exclude_sixteen(bases, k):
    """Upper and lower products in the case of ten residual rows."""
    limit = target(16)
    binary = 65537
    assert 2**16 + 1 == binary and binary in bases
    assert 11**2 + 1 == 2*61 and 17**2 + 1 == 2*5*29
    assert 23**2 + 1 == 2*5*53 and 29**2 + 1 == 2*421
    assert 31**2 + 1 == 2*13*37
    assert all((r*r + 1) % 13 or (r*r + 1) % 5 == 0
               for r in bases if r < 109 and r != 31)
    common = prod(factor(r) for r in (11, 61, binary))
    # If 5 is supplied at 37 or beyond, take the best ten
    # factors with 31 and 37 allowed as squares, and retain
    # the compulsory binary root.
    exponents = dict(k)
    exponents[31] = 2
    eligible = sorted((r for r in bases if r != binary), key=lambda r: r**exponents[r])
    assert factor(binary) * factor(37) * prod(factor(r, exponents[r]) for r in eligible[:8]) < limit

    # If 5 is supplied at 23, 53 is mandatory and has
    # exponent at least four. A supplier of 13 other
    # than 31 gains at most the factor at 109.
    assert 53 in bases and k[53] == 4
    for r in (19, 29):
        assert F(1014627, 10**6)*factor(23)*factor(109)*factor(r, 3)/factor(r) < limit
    assert common * factor(23) * factor(53, 4) * prod(
        factor(r) for r in (19, 29, 181, 421, 41)) < limit
    assert common * factor(23) * factor(53, 4) * factor(31) * factor(37, 3) * prod(
        factor(r) for r in (19, 181, 29)) < limit
    assert common * factor(23) * factor(53, 4) * factor(31) * factor(37, 3) * prod(
        factor(r) for r in (29, 41, 59)) < limit

    # 17 and 31 together exclude 19 squared by a lower bound.
    assert prod(factor(r) for r in (11, 17, 19, 31)) > limit
    b = common * factor(17) * factor(31) * factor(37, 3)
    assert b * factor(29) * factor(421) * factor(59) * factor(71) < limit
    assert b * factor(29, 4) * factor(41) * factor(59) * factor(71) < limit

    # 17 without 31 as a supplier of 13.
    assert F(1014627, 1000000) * factor(17) * factor(109) * factor(19, 3) / factor(19) < limit
    assert prod(factor(r) for r in (11, 17, 19, 29)) > limit
    b = common * factor(17) * factor(19) * factor(181) * factor(29, 4)
    assert b * factor(109) * factor(59) * factor(71) * factor(79) < limit
    b *= factor(41)
    assert b * factor(109) * factor(59) * factor(61, 3) / factor(61) < limit
    assert prod(factor(r) for r in (11, 17, 19, 41, 61, 71)) > limit
    assert b * factor(109) * factor(131) < limit
    assert b * factor(109) * factor(59, 3) < limit
    assert b * factor(233) * factor(101) < limit
    assert all((r*r + 1) % x == 0 and x in bases
               for r, x in [(79, 3121), (89, 233), (101, 5101)])
    assert all(k[r] == 4 for r in (103, 107, 113, 127))
    assert all((r*r + 1) % 5 == 0 for r in (43, 47, 53))
    assert all((pow(r, t, 13) + 1) % 13 or any((pow(r, t, v) + 1) % v == 0
               for v in (3, 5, 7)) for r in (29, 61, 181, binary) for t in range(2, 13))


def restricted_product(bases, limit, reservations):
    """Reserve each listed target for its specified suppliers."""
    scale = 10**18
    product = scale
    for r in bases:
        k = 2 if r == 31 else next(t for t in (2, 3, 4)
                                   if all((pow(r, t, s) + 1) % s
                                          for s in (3, 5, 7, 13)))
        if any(r not in allowed and (pow(r, k, q) + 1) % q == 0
               for q, allowed in reservations.items()):
            k += 1
        product += (product + r**k - 1) // r**k
    tail = F(4, limit*limit) + F(4, 30*limit) + F(1, 2*limit*limit)
    return F(product, scale) / (1 - tail)


def reserve_seventeen(occupied, required, a, s):
    """Try to fit the odd part of 17^(2^k)+1 in the remaining bases."""
    assert 17 in occupied - required
    assert 17 % 3 == 2 and (17**2 + 1) % 5 == 0
    if 257 in occupied:
        # The one possible old divisor at k=4 still leaves
        # two coprime factors outside the occupied set.
        assert 17**16 + 1 == 2*257*1801601*52548582913
        assert gcd(1801601, 52548582913) == 1
        assert all(gcd(r, 1801601*52548582913) == 1 for r in occupied)
    for q in occupied - {17}:
        # A divisor at k >= 2 requires order exactly 2^(k+1).
        power = 4
        while 2*power <= q-1:
            assert (q, power) == (257, 16) or pow(17, power, q) != q-1
            power *= 2
    free = a - 6 - len(occupied)
    if free == 0:
        return
    assert free == 1 and (a, s) in ((32, 103), (32, 113), (32, 127), (40, 173))
    assert {11, 71} <= required
    # The only extra base is 1 mod 8. No known base can
    # pay either 11 or 71, even with its exponent unfixed.
    for p in occupied - required:
        if any((p+1) % q == 0 for q in (3, 5, 7, 13)):
            continue
        if p in (421, 5101):
            q = (p+1)//2
            assert q not in occupied and q % 8 != 1
            assert all(q % d for d in range(2, isqrt(q)+1))
            continue
        if p == 73:
            assert pow(p, 5, 11) == 10 and p % 11 != 10
            assert pow(p, 35, 71) == 1
            assert (p**5 + 1) % 19441 == 0 and 19441 not in occupied
            assert all(19441 % d for d in range(2, isqrt(19441)+1))
            assert pow(17, 19440 & -19440, 19441) != 1
            continue
        if p == 4278255361:
            q = (p+1)//2
            assert q not in occupied and all(q % d for d in range(2, isqrt(q)+1))
            assert pow(17, (q-1) & (1-q), q) != 1
            continue
        assert all(pow(p, (q-1)//2, q) == 1 for q in (11, 71))

    # The pair of residues of 17^(2^k) cycles from k=2.
    start = tuple(pow(17, 4, q) for q in (11, 71))
    pair = start
    for _ in range(4):
        signs = []
        for r, q in zip(pair, (11, 71)):
            y = (r+1)*pow(2, -1, q) % q
            signs.append(pow(y, (q-1)//2, q))
        assert signs in ([1, 70], [10, 1])
        pair = tuple(r*r % q for r, q in zip(pair, (11, 71)))
    assert pair == start


def character_vectors(p, targets, occupied, start=4):
    """Sign vectors after removing all known prime factors."""
    corrections = {}
    for q in occupied - {p}:
        power = start
        while 2*power <= q-1:
            if pow(p, power, q) == q-1:
                mod = q
                exponent = 0
                while pow(p, power, mod) == mod-1:
                    exponent += 1
                    mod *= q
                corrections.setdefault(power, {})[q] = exponent
            power *= 2
    state = tuple(pow(p, start, q) for q in targets)
    power = start
    seen = set()
    vectors = set()
    while state not in seen or power <= max(corrections, default=0):
        seen.add(state)
        mask = 0
        removed = corrections.get(power, {})
        for i, (r, q) in enumerate(zip(state, targets)):
            exponent = removed.get(q, 0)
            if exponent:
                # The target itself divides the output. Lift one more
                # digit before dividing by its complete prime power.
                modulus = q**(exponent+1)
                r = (pow(p, power, modulus)+1) % modulus // q**exponent
            else:
                r += 1
            denominator = 2 * prod(t**e for t, e in removed.items() if t != q)
            sign = pow(r*pow(denominator, -1, q) % q, (q-1)//2, q)
            assert sign in (1, q-1)
            if sign == q-1:
                mask |= 1 << i
        vectors.add(mask)
        if start == 1:
            break
        power *= 2
        state = tuple(r*r % q for r, q in zip(state, targets))
    return vectors


def rank_four(occupied, required, s, executable):
    exceptional = {103: 1061, 113: 1277, 127: 1613}[s]
    sources = (17, 233, 433, 38737, exceptional, 1741, 421, 5101)
    targets = sorted(occupied - set(sources))
    assert len(occupied) == 26 and set(sources) <= occupied - required
    assert len(targets) == 18
    assert all(any((p+1) % q == 0 for q in (3, 7)) for p in sources[:5])
    assert all(any((p*p+1) % q == 0 for q in (5, 13)) for p in sources[:5])
    assert (1741+1) % 13 == 0
    assert all((p*p+1) % 13 == 0 for p in sources[-2:])
    groups = [character_vectors(p, targets, occupied) for p in sources[:5]]
    groups.append(character_vectors(1741, targets, occupied, 2))
    for p in sources[-2:]:
        groups.append(character_vectors(p, targets, occupied)
                      | character_vectors(p, targets, occupied, 1))
    data = "".join(" ".join(map(str, (len(group), *sorted(group))))+"\n"
                   for group in groups)
    response = run([executable], input=data, text=True, capture_output=True, check=True)
    visits, solutions = map(int, response.stdout.split())
    assert solutions == 0 and visits == {103: 68279659, 113: 28896595, 127: 28610075}[s]


def two_spares(occupied, required):
    """The s=197, a=44 support has room for only two additional bases."""
    sources = (17, 353, 421, 5101)
    targets = (11, 19, 31, 37, 41, 61, 71, 79, 131, 181, 2521, 3121)
    assert len(occupied) == 36 and set(sources) <= occupied - required
    assert set(targets) <= occupied
    for p in sources:
        assert (p*p+1) % (5 if p in (17, 353) else 13) == 0
    assert 17 % 3 == 353 % 3 == 2
    first, second, third, fourth = [character_vectors(p, targets, occupied) for p in sources]
    assert [len(v) for v in (first, second, third, fourth)] == [13, 13, 13, 14]
    assert 0 not in first | second and not first & second
    # Independence forces both spare primes to occur, hence both are 1 mod 8.
    for p in (421, 5101):
        q = (p+1)//2
        assert q not in occupied and q % 8 != 1
        assert all(q % d for d in range(2, isqrt(q)+1))
    for x in first:
        for y in second:
            span = {0, x, y, x ^ y}
            assert not (span & third and span & fourth)


def possible_spans(groups, rank):
    """Enumerate spans of one vector from each group, up to the rank cap."""
    spans = {frozenset({0})}
    for group in groups:
        updated = set()
        for span in spans:
            if span & group:
                updated.add(span)
            elif len(span) < 2**rank:
                for x in group:
                    updated.add(span | {v ^ x for v in span})
        spans = updated
    return spans


def three_spares_97(occupied, required):
    """At a=32 the s=97 support leaves three places."""
    sources = (17, 233, 941, 641, 1741, 421)
    targets = (11, 19, 31, 37, 41, 61, 71, 79, 181, 2521, 3121, 1861)
    assert len(occupied) == 23 and set(sources) <= occupied - required
    assert set(targets) <= occupied
    groups = []
    for p in sources[:5]:
        assert any((p+1) % q == 0 for q in (3, 5, 7, 13))
        start = 4 if any((p*p+1) % q == 0 for q in (5, 13)) else 2
        groups.append(character_vectors(p, targets, occupied, start))
    assert not possible_spans(groups, 2)
    assert 421+1 == 2*211 and 211 not in occupied and 211 % 4 == 3
    assert all(211 % d for d in range(2, isqrt(211)+1))
    assert (421**2 + 1) % 13 == 0
    groups.append(character_vectors(421, targets, occupied))
    assert not possible_spans(groups, 3)


def three_spares(occupied, required):
    """The s=163 and s=167 cases at a=40 have three spare bases."""
    sources = (17, 233, 653, 257, 421, 5101)
    targets = (11, 19, 31, 37, 61, 71, 79, 131, 181, 2521, 3121, 89, 101, 1861)
    assert len(occupied) == 31 and set(sources) <= occupied - required
    assert set(targets) <= occupied
    for p in sources[:4]:
        assert p % 3 == 2 and (p*p+1) % 5 == 0
    for p in sources[4:]:
        assert (p*p+1) % 13 == 0
        q = (p+1)//2
        assert q not in occupied and q % 8 != 1
        assert all(q % d for d in range(2, isqrt(q)+1))
    first, second, third, fourth, fifth, sixth = [
        character_vectors(p, targets, occupied) for p in sources
    ]
    for x in first:
        for y in second:
            for z in third:
                span = {0, x, y, z, x ^ y, x ^ z, y ^ z, x ^ y ^ z}
                if len(span) == 8:
                    if span & fourth:
                        assert not (span & fifth and span & sixth)
                else:
                    assert len(span) == 4 and not span & fourth
                    for w in fourth:
                        expanded = span | {v ^ w for v in span}
                        assert not (expanded & fifth and expanded & sixth)


def four_new_primes(occupied, required, s):
    """Force four new prime bases for every a, without using the binary row."""
    sources = (17, 233, 1741, 1861, 2521, 3121, 8581, 653 if s == 197 else 181)
    targets = (11, 31, 37, 61, 71, 79, 131, 181, 2521, 3121, 1861, 1741)
    assert set(sources) <= occupied - required and set(targets) <= occupied
    groups = []
    for p in sources:
        assert any((p+1) % q == 0 for q in (3, 5, 7, 13))
        start = 4 if any((p*p+1) % q == 0 for q in (5, 13)) else 2
        groups.append(character_vectors(p, targets, occupied, start))
    assert not possible_spans(groups, 3)


def bound_supplier(upper, executable):
    # If the supplier of 5 is not 17 or 23, a different
    # supplier of 13 must be 31. Below 109 all the other
    # square suppliers of 13 would also pay 5.
    limit = 10**6
    bases = primes(limit)
    assert all((r*r + 1) % 13 or (r*r + 1) % 5 == 0
               for r in bases if r < 109 and r != 31)
    assert upper * factor(37) * factor(109) < target(24)
    assert (43**2 + 1) % 25 == 0
    for r in (19, 29, 41):
        assert upper * factor(31) * factor(47) * factor(r, 3) / factor(r) < target(24)

    # Repeat the upper bound with 29 unavailable except to 41.
    # Round up after each multiplication to keep integers small.
    cap = F(10156221, 10**7)
    assert restricted_product(bases, limit, {29: (41,)}) < cap

    # At s >= 223, both 89 and 149 must occur as squares.
    # With 17^4 and 251^2 they use all four copies of 17.
    large = cap * factor(223)
    for r in (89, 149):
        assert large * factor(r, 3) / factor(r) < target(24)
    assert 89**2 + 1 == 2*17*233 and 149**2 + 1 == 2*17*653
    assert 251**2 + 1 == 2*17**2*109
    reserved17 = restricted_product(bases, limit, {29: (41,), 17: (89, 149, 251)})
    assert reserved17 < F(10156034, 10**7)
    assert reserved17 * factor(223) < target(24)

    # Otherwise one of those two factors is lost. Both
    # losses force 37^3 and the two further suppliers of 37.
    loss = factor(17, 5) / factor(17, 4)
    assert factor(251, 3) / factor(251) < loss
    for r, k in ((37, 3), (179, 2), (401, 2)):
        assert large * loss * factor(r, k+1) / factor(r, k) < target(24)
    assert 31**2 + 1 == 2*13*37
    assert 179**2 + 1 == 2*37*433 and 401**2 + 1 == 2*37*41*53
    reserved37 = restricted_product(bases, limit, {29: (41,), 37: (31, 179, 401)})
    assert reserved37 < F(10156157, 10**7)
    assert reserved37 * factor(223) * loss < target(24)

    candidates = [r for r in bases if 47 <= r < 223 and (r*r + 1) % 5 == 0
                  and all((r*r + 1) % s for s in (7, 13, 25, 29))]
    assert len(candidates) == 11
    for s in candidates:
        required = {s, 31, 41}
        for r in bases:
            if r > 199:
                break
            if all((r*r + 1) % q for q in (3, 5, 7, 13, 29)):
                if cap * factor(s) * factor(r, 3) / factor(r) < target(24):
                    required.add(r)
        occupied = set(required)
        for r in required:
            odd = (r*r + 1) // 2
            for q in range(3, isqrt(odd)+1, 2):
                while odd % q == 0:
                    occupied.add(q)
                    odd //= q
            if odd > 1:
                occupied.add(odd)
        occupied -= {5, 13}
        if s >= 137:
            four_new_primes(occupied, required, s)
        for a in range(28, 48, 4):
            root = 2**a + 1
            for q in occupied:
                while root % q == 0:
                    root //= q
            extra = set()
            for q in range(3, isqrt(root)+1, 2):
                if root % q == 0:
                    extra.add(q)
                    while root % q == 0:
                        root //= q
            if root > 1:
                extra.add(root)
            if len(occupied) + len(extra) > a - 6:
                continue
            if s in (103, 113, 127) and a == 36:
                rank_four(occupied | extra, required, s, executable)
                continue
            if (s, a) == (197, 44):
                two_spares(occupied | extra, required)
                continue
            if s in (163, 167) and a == 40:
                three_spares(occupied | extra, required)
                continue
            if s >= 137 and len(occupied) + 4 > a - 6:
                continue
            if s == 97 and a == 32:
                three_spares_97(occupied | extra, required)
                continue
            if (s, a) in ((97, 28), (103, 32), (113, 32), (127, 32), (137, 36), (173, 40)):
                reserve_seventeen(occupied | extra, required, a, s)
                continue
            break
        else:
            a = 48
        print(f"s={s}, a >= {a}")
    print("Possible square bases for 5:", [17, 23, 37] + candidates)


def small_suppliers(bases, limit):
    # Remove the exceptional 31 square to recover the ordinary product.
    cap = restricted_product(bases, limit, {}) * factor(31, 4) / factor(31)
    assert cap < F(1014618, 10**6)
    assert all((19**3 + 1) % q == 0 for q in (5, 7))
    assert (41**3 + 1) % 3 == 0
    assert (29**3 + 1) % 3 == 0
    assert 17**2 + 1 == 2*5*29 and 41**2 + 1 == 2*29**2
    assert prod(factor(r) for r in (11, 17, 19, 29)) > F(65, 64)
    assert cap * factor(17) * factor(109) * factor(19, 4) / factor(19) < target(28)
    for r in (19, 29):
        assert cap * factor(23) * factor(109) * factor(r, 3) / factor(r) < target(28)

    fixed = prod(factor(r) for r in (11, 17, 19, 31))
    assert fixed * factor(76002, 1) > F(65, 64)
    # If 19 squared is absent, 29 squared is necessary.
    b = cap * factor(17) * factor(31) * factor(19, 4) / factor(19)
    assert b * factor(29, 4) / factor(29) < target(28)
    # The 17 square already pays 29 once, excluding 41 squared.
    b *= factor(41, 4) / factor(41)
    for r in (59, 61, 71, 79):
        assert b * factor(r, 3) / factor(r) < target(28)


def check():
    limit = 100000
    bases = primes(limit)
    k = {r: next(t for t in (2, 3, 4)
                 if all((pow(r, t, s) + 1) % s for s in (3, 5, 7, 13)))
         for r in bases}
    upper = F(limit+1, limit) * prod(factor(r, k[r]) for r in bases)
    assert upper < F(1014627, 1000000)
    assert upper < target(18)
    assert upper * factor(47)**2 < target(16)
    assert upper * factor(17, 4)**2 < target(16)
    assert upper * factor(31) * factor(17, 4) * factor(41, 3) / factor(41) < target(16)
    assert upper * factor(31) * factor(17, 4) * factor(29, 3) / factor(29) < target(16)
    assert upper * factor(37) * factor(17, 4) < target(16)
    assert all((r**3 + 1) % 13 or (r**3 + 1) % 3 == 0 or (r**3 + 1) % 7 == 0
               for r in bases if r < 43)
    assert all((r**3 + 1) % 5 or (r**3 + 1) % 3 == 0 or (r**3 + 1) % 7 == 0
               for r in bases if r < 43)
    assert all((r**2 + 1) % 5 for r in bases if r < 47 and r not in (17, 23, 37, 43))
    assert upper * factor(17) * factor(31) * factor(11, 4) / factor(11) < target(8)
    assert 121 + 1 == 2*61
    assert 2**8 + 1 == 257
    assert 2**12 + 1 == 17*241
    assert prod(factor(r) for r in (11, 17, 61, 241, 29, 31)) < target(12)
    assert prod(factor(r) for r in (11, 17, 61, 241, 19, 181)) < target(12)
    assert prod(factor(r) for r in (11, 17, 61, 241, 19, 29)) / factor(19) * factor(19, 3) < target(12)
    assert 19**2 + 1 == 2*181
    # Only one residual row can supply 13. A gain at a base
    # below 31 would need exponent 2 and a square root of -1.
    assert all((r*r + 1) % 13 for r in bases if r < 31)
    assert upper * factor(47) < target(14)
    assert all((r*r + 1) % 13 for r in bases if 31 < r < 47)
    assert upper * factor(11, 3) < target(14)
    cap = upper * factor(31) / factor(31, k[31])
    required = (11, 19, 29, 31, 41, 59, 61, 71, 79, 89, 101, 131)
    for r in required:
        if r != 31:
            assert k[r] == 2
            assert cap * factor(r, 3) / factor(r) < target(22)
    for r in required[:8]:
        if r != 31:
            assert cap * factor(r, 3) / factor(r) < target(14)
    assert 31**2 + 1 == 2*13*37
    assert 37 not in required
    extra = (181, 421, 37, 1741, 1861, 2521, 3121, 17, 233, 5101, 8581)
    assert len(set(required + extra)) == 23
    assert all(r in bases for r in extra)
    assert all(any((r*r + 1) % s == 0 for r in required) for s in extra)
    assert 41**2 + 1 == 2*29**2
    k[31] = 2
    for r in bases:
        if r != 41 and (pow(r, k[r], 29) + 1) % 29 == 0:
            k[r] += 1
    product = prod(factor(r, k[r]) for r in bases)
    # For exponent 2 the residues modulo 30 are 1,11,19,29.
    # All remaining terms are bounded by the full inverse cube tail.
    tail = F(4, limit*limit) + F(4, 30*limit) + F(1, 2*limit*limit)
    assert product / (1 - tail) < F(10156231, 10000000) < target(34)
    assert F(10156231, 10000000) * factor(109, 3) < target(20)
    # If 5 is paid at an exponent above two, only a cube
    # at a base with k=4 can improve the product. The
    # restrictions at 3, 7 and 13 are still in force.
    for r in bases:
        if r < 109 and k[r] == 4:
            assert (r**3 + 1) % 5 or any((r**3 + 1) % s == 0 for s in (3, 7, 13))
    top = sorted(bases, key=lambda r: r**k[r])[:10]
    assert prod(factor(r, k[r]) for r in top) * factor(109, 3) < target(16)
    exclude_sixteen(bases, k)
    small_suppliers(bases, limit)
    with TemporaryDirectory() as work:
        executable = Path(work) / "rank_four"
        source = Path(__file__).with_name("rank_four.cpp")
        run(["c++", "-std=c++17", "-O3", source, "-o", executable], check=True)
        bound_supplier(upper, executable)
    print("Four-simple-prime bounds verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
