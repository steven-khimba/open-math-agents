from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod


Q = 5
BASE_ROOT = 313
POCKLINGTON_FACTORS = {
    59509429687890001: {2: 4, 3: 2, 5: 4, 7: 1, 13: 1, 31: 1, 601: 1, 390001: 1},
    29754714843945001: {2: 3, 3: 2, 5: 4, 7: 1, 13: 1, 31: 1, 601: 1, 390001: 1},
    9080418348371887359375390001: {
        2: 4, 3: 1, 5: 4, 11: 1, 13: 1, 41: 1, 71: 1, 241: 1, 521: 1, 9161: 1, 632133361: 1,
    },
    4540209174185943679687695001: {
        2: 3, 3: 1, 5: 4, 11: 1, 13: 1, 41: 1, 71: 1, 241: 1, 521: 1, 9161: 1, 632133361: 1,
    },
}
FORBIDDEN_PATHS = [
    (3, ('negative', (390001, 109, 11))),
    (5, ('square', (241,), 11)),
    (7, ('negative', (59509429687890001, 29754714843945001, 83))),
    (11, ('negative', (9080418348371887359375390001, 4540209174185943679687695001, 31199796233))),
    (13, ('negative', (51169, 17))),
    (17, ('negative', (137,))),
    (19, ('negative', (457, 229, 23))),
    (29, ('negative', (233,))),
    (37, ('negative', (3257,))),
    (41, ('negative', (2953, 211, 53))),
    (43, ('negative', (18233,))),
    (47, ('negative', (90617,))),
    (59, ('negative', (1889,))),
    (61, ('negative', (57097, 28549, 571, 11))),
    (73, ('negative', (1753, 877, 439, 11))),
    (89, ('negative', (2137, 1069, 107))),
    (97, ('negative', (2558473, 23))),
    (103, ('negative', (875089, 87509))),
    (107, ('negative', (857,))),
    (109, ('negative', (464777,))),
    (131, ('square', (386713, 193357), 11)),
    (137, ('negative', (1097,))),
    (149, ('negative', (1193,))),
    (173, ('negative', (13841,))),
    (179, ('negative', (1433,))),
    (181, ('negative', (8689, 11))),
    (193, ('negative', (3089,))),
    (239, ('negative', (1913,))),
    (251, ('negative', (14057,))),
    (269, ('negative', (2153,))),
    (283, ('negative', (6793, 43, 11))),
    (311, ('negative', (17417,))),
    (347, ('negative', (2777,))),
    (349, ('negative', (39089,))),
    (359, ('negative', (347513,))),
    (373, ('negative', (98473, 53))),
    (397, ('negative', (63521,))),
    (401, ('negative', (51329,))),
    (419, ('negative', (170953, 12211, 43, 11))),
    (431, ('negative', (31033, 59))),
    (433, ('negative', (218233, 5743, 359))),
    (449, ('negative', (3593,))),
    (467, ('negative', (2234129,))),
    (479, ('negative', (3833,))),
    (491, ('negative', (310313,))),
    (509, ('negative', (4073,))),
    (521, ('negative', (162553, 17))),
    (523, ('negative', (8369,))),
    (541, ('square', (25969,), 7)),
    (557, ('negative', (4457,))),
    (563, ('negative', (148633, 74317, 37159, 929))),
    (577, ('negative', (50777,))),
    (599, ('negative', (4793,))),
    (617, ('negative', (4937,))),
    (619, ('negative', (163417, 101))),
    (631, ('negative', (45433, 22717, 307, 11))),
    (641, ('negative', (35897,))),
    (659, ('negative', (5273,))),
    (677, ('negative', (5417,))),
    (727, ('square', (174481,), 11)),
    (733, ('negative', (170057,))),
    (739, ('square', (17737,), 7)),
    (757, ('negative', (308857, 11))),
    (761, ('negative', (36529, 281))),
    (773, ('negative', (3048713,))),
    (809, ('negative', (6473,))),
    (811, ('negative', (304937,))),
    (821, ('negative', (59113, 11))),
    (827, ('negative', (66161,))),
    (839, ('negative', (26849,))),
    (853, ('negative', (13649,))),
    (857, ('negative', (6857,))),
    (881, ('negative', (211441, 11))),
    (887, ('negative', (219977,))),
    (911, ('negative', (925577,))),
    (929, ('negative', (7433,))),
    (937, ('negative', (652153, 17))),
    (947, ('negative', (7577,))),
    (977, ('negative', (7817,))),
    (983, ('negative', (3617441,))),
    (997, ('negative', (135593,))),
    (1009, ('negative', (88793,))),
    (1039, ('negative', (91433,))),
    (1061, ('negative', (509281, 149))),
    (1069, ('negative', (179593, 89797, 59))),
    (1091, ('negative', (87281,))),
    (1093, ('negative', (17489,))),
    (1103, ('negative', (88241,))),
    (1123, ('negative', (26953, 13477, 23))),
    (1129, ('negative', (3703121,))),
    (1151, ('negative', (55249, 17))),
    (1153, ('negative', (27673, 101))),
    (1163, ('negative', (1981753, 163, 41))),
    (1187, ('negative', (9497,))),
]


@cache
def is_prime(p):
    if p not in POCKLINGTON_FACTORS:
        assert p < 35_000_000_000
        return p > 1 and all(p % divisor for divisor in range(2, isqrt(p) + 1))
    decomposition = POCKLINGTON_FACTORS[p]
    assert prod(q**j for q, j in decomposition.items()) == p-1
    assert all(is_prime(q) for q in decomposition)
    for q in decomposition:
        assert any(
            pow(base, p-1, p) == 1
            and gcd(pow(base, (p-1)//q, p)-1, p) == 1
            for base in range(2, 101)
        )
    return True


@cache
def factors(n):
    answer = {}
    trial = 2
    while trial*trial <= n:
        while n % trial == 0:
            answer[trial] = answer.get(trial, 0) + 1
            n //= trial
        trial = 3 if trial == 2 else trial+2
    if n > 1:
        answer[n] = 1
    return answer


def verify_path(ell, path):
    assert all(p != Q and is_prime(p) for p in path)
    assert pow(Q, 4*ell, path[0]) == path[0]-1
    assert all((p+1) % child == 0 for p, child in zip(path, path[1:]))


def verify_forbidden():
    answer = set()
    for ell, (kind, path, *extra) in FORBIDDEN_PATHS:
        assert ell not in answer and ell > 2 and is_prime(ell)
        answer.add(ell)
        verify_path(ell, path)
        if kind == "negative":
            assert not extra and path[-1] % 3 == 2
        elif kind == "square":
            (p,) = extra
            assert p not in (2, Q) and is_prime(p) and (path[-1]+1) % p**2 == 0
        else:
            assert kind == "duplicate"
            (other,) = extra
            verify_path(ell, other)
            assert path[-1] == other[-1] and path[-2] != other[-2]
    # LTE makes 313 an ordinary squared divisor if 313 divides m.
    assert is_prime(313) and pow(Q, 4, 313) == 312
    assert pow(Q, 4, 313**2) != 313**2-1
    return answer | {313}


def order(p):
    result = p-1
    for divisor in factors(p-1):
        while result % divisor == 0 and pow(Q, result//divisor, p) == 1:
            result //= divisor
    return result


@cache
def positive_closure(p):
    if p % 3 != 1 or p == Q:
        return None
    ordinary = {r: j for r, j in factors(p+1).items() if r not in (2, Q)}
    if any(j != 1 for j in ordinary.values()):
        return None
    labels = {p}
    for child in ordinary:
        subtree = positive_closure(child)
        if subtree is None or labels & subtree:
            return None
        labels |= subtree
    return frozenset(labels)


def low_core_root_rows(cutoff, forbidden):
    fixed = positive_closure(BASE_ROOT)
    rows = []
    for p in range(25, cutoff+1, 24):
        if not is_prime(p):
            continue
        period = order(p)
        if period % 16 != 8:
            continue
        odd_order = period // 8
        if any(odd_order % ell == 0 for ell in forbidden):
            continue
        existing = positive_closure(p)
        if existing is None or (p != BASE_ROOT and existing & fixed):
            continue
        rows.append((p, odd_order, existing))
    return rows


EXPECTED = [
    (313, 1), (11113, 463), (12073, 503), (21193, 883), (30937, 1289),
    (110233, 1531), (295993, 4111), (316153, 4391), (437497, 18229),
    (629113, 2383), (663097, 3947), (792697, 33029), (934393, 38933),
]


def allowed_groups(rows):
    for count in range(len(rows)):
        for chosen in combinations(rows[1:], count):
            octet = set(rows[0][2])
            for _, _, labels in chosen:
                if octet & labels:
                    break
                octet.update(labels)
            else:
                roots = tuple(p for p, _, _ in chosen)
                odd_low = prod(d for _, d, _ in chosen)
                span = sum(factors(p+1)[2] for p in octet)
                charge = sum(factors(p+1).get(Q, 0) for p in octet)
                gain = prod(Fraction(p+1, p) for p in octet)
                yield roots, odd_low, span, charge, gain


def charge_upper(paid, later):
    for remaining in range(later, 0, -1):
        gap = 0
        while Q**(gap+1) <= remaining:
            gap += 1
        paid = 2*paid+gap
    return paid


def forbid_by_charge(w, groups):
    D = (Q**w).bit_length()-1
    gain_ceiling = Fraction(2**(D+1), Q**w)
    surviving = [item for item in groups if item[2] <= D and item[4] < gain_ceiling]
    forbidden = []
    for roots, odd_low, span, charge, _ in surviving:
        if not roots:
            continue
        paid = w+charge
        # The residual total charge has parity paid. Odd charge consumes
        # an extra dyadic bit, and an odd number of extra low roots needs
        # an additional uncharged high terminal.
        max_later = D-span-paid%2-len(roots)%2
        if max_later < 0 or 4*odd_low > charge_upper(paid, max_later):
            forbidden.append(roots)
    return len(surviving), forbidden


if __name__ == "__main__":
    forbidden = verify_forbidden()
    print("forbidden odd prime factors of m", sorted(forbidden))
    print("count", len(forbidden))
    assert set(range(3, 23, 2)) - forbidden == {9, 15, 21}
    assert positive_closure(BASE_ROOT) == {313, 157, 79}
    rows = low_core_root_rows(2**20, forbidden)
    assert [(p, odd) for p, odd, _ in rows] == EXPECTED
    for p, odd, labels in rows:
        dyadic = sum(factors(r+1)[2] for r in labels)
        charge = sum(factors(r+1).get(Q, 0) for r in labels)
        gain = prod(Fraction(r+1, r) for r in labels)
        assert p % 16 == 9
        assert pow(Q, 4*odd, p**2) != p**2-1
        assert odd == 1 or is_prime(odd)
        print(p, "odd order", odd, "labels", sorted(labels), "dyadic", dyadic,
              "charge", charge, "gain", gain)
    conflict_pairs = [(p, r) for p, _, x in rows for r, _, y in rows if p < r and x & y]
    assert [(p, r) for p, r in conflict_pairs if r <= 2**15] == [
        (11113, 21193), (12073, 21193),
    ]
    print("incompatible terminals", conflict_pairs)
    groups = tuple(allowed_groups(rows))
    assert len(groups) == 50 and max(len(row[0]) for row in groups) == 3
    for w in (14, 15, 20, 21):
        count, forbidden_groups = forbid_by_charge(w, groups)
        print("w", w, "gain/span choices", count, "charge-gap exclusions", len(forbidden_groups),
              forbidden_groups)
