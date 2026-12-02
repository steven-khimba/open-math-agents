"""Certify forced suppliers at high mantissas for powers-of-five transfers."""

from collections import Counter
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run


DIRECTORY = Path(__file__).parent
UPPER = Fraction(3, 2)
PREFIX = frozenset((7, 13, 19, 31, 37, 61, 73, 79, 103, 127, 157, 199))
OCCUPIED = {7: 13, 13: 103, 19: 37, 37: 73, 31: 61, 79: 157}
BLOCKS = ((7, 13, 103), (19, 37, 73), (31, 61), (79, 157, 313),
          (127,), (199, 397), (499,))
ODD_SEED_PATHS = {
    7: (43, 11),
    13: (2731, 683),
    19: (174763, 43691),
    31: (715827883, 59),
    37: (25781083, 920753),
    43: (2932031007403, 83),
    61: (768614336404564651, 2833, 109, 11),
    67: (7327657, 281833, 41),
    73: (1753, 877, 439, 11),
    79: (201487636602438195784363, 43, 11),
    97: (971,),
}

# Each seed prime is coefficient * 2**power + 1 in the Fermat Search catalogue.
# The following vertices are forced simple successors until the occupied child.
FERMAT_PATHS = (
    (64, 17853639, 67, (7,)), (66, 7551, 69, (7,)),
    (86, 20018578522347, 88, (7,)), (147, 3125, 149, (7,)),
    (150, 5439, 154, (13,)), (160, 43390164659167, 164, (31,)),
    (166, 2674670937447, 171, (7,)), (172, 20569603303, 174, (13,)),
    (207, 3, 209, (7,)), (226, 15, 229, (79,)),
    (256, 36986355, 258, (151, 19)), (268, 21, 276, (379, 19)),
    (299, 272392805475, 304, (139, 7)), (316, 7, 320, (13,)),
    (452, 27, 455, (1579, 79)), (480, 5673968845, 484, (7,)),
    (579, 63856313, 581, (7,)), (667, 491628159, 669, (31,)),
    (885, 16578999, 887, (7,)), (906, 57063, 908, (31,)),
    (1082, 82165, 1084, (7,)), (1114, 11618577, 1116, (7,)),
    (1493, 623619365837, 1495, (7,)), (2059, 591909, 2063, (7,)),
    (2456, 85, 2458, (31,)), (3056, 3370842847, 3058, (97, 7)),
    (3135, 36812439837, 3144, (7,)), (3345, 6604326057, 3347, (2671, 167, 7)),
    (3576, 1132007355, 3578, (7,)), (3703, 262254673, 3706, (13,)),
    (3730, 1127899657, 3732, (19,)), (3850, 787703529, 3854, (19,)),
    (4184, 465917283, 4189, (7,)), (4250, 173373, 4252, (1231, 7)),
    (4260, 209161375, 4262, (7,)), (4332, 2466157, 4334, (677, 113, 19)),
    (4724, 29, 4727, (19,)),
)


def visible_forests(pure, groups, terminals, cutoff, terminal_tail, root_tail, lower):
    tail = terminal_tail(cutoff, True)
    for _, abundance, vertices, root_count in pure.forests(groups, (1 << len(terminals)) - 1, upper=UPPER):
        if abundance < lower * (1 - tail - Fraction(2 * root_count, cutoff)):
            continue
        roots = tuple(sorted(q for q in vertices if not any((p + 1) % q == 0 for p in vertices if p > q)))
        assert len(roots) == root_count
        if abundance >= lower * (1 - tail - root_tail(roots, cutoff)):
            yield (cutoff, abundance, roots, vertices)


def extension_rows(last, abundance, roots, lower, upper, terminal_bound, next_rows, root_tail):
    cutoff = max(last, int(abundance / (upper - abundance)))
    deficit = 1 - abundance / lower
    if root_tail(roots, cutoff) + terminal_bound(cutoff) < deficit:
        return

    horizon = 2 * cutoff
    while Fraction(2 * len(roots), horizon) + terminal_bound(horizon) >= deficit:
        horizon *= 2
    low = cutoff
    for _ in range(3):
        mid = (low + horizon) // 2
        if root_tail(roots, mid) + terminal_bound(mid) < deficit:
            horizon = mid
        else:
            low = mid
    yield from next_rows(roots, cutoff, horizon, True)


def exclude_extensions(states, lower, terminal_tail, next_rows, root_tail, omitted=()):
    pending = list(states)
    visited = 0
    while pending:
        last, abundance, roots, vertices = pending.pop()
        visited += 1
        assert abundance < lower, (abundance, vertices)
        for p, children, _ in extension_rows(last, abundance, roots, lower, UPPER,
                                             lambda limit: terminal_tail(limit, True), next_rows, root_tail):
            new_abundance = abundance * Fraction(p + 1, p)
            if p not in omitted and new_abundance < UPPER:
                new_roots = tuple(sorted((set(roots) - set(children)) | {p}))
                pending.append((p, new_abundance, new_roots, vertices | {p}))
    return visited


def verify_forced_forest():
    source = run_path(str(DIRECTORY / 'erdos1052-five-odd-forest.py'))
    sole = source['load_sole']()
    fifth = sole.load_helper('fifth-core')
    cutoff = source['CUTOFF']
    data = source['forest_bounds'](sole, fifth)

    loose = UPPER - Fraction(1, 1 << 10)
    prefixes = list(visible_forests(*data[:3], cutoff, data[3], data[5], loose))
    assert len(prefixes) == 4 and sum(state[3] == PREFIX for state in prefixes) == 1
    counts = sorted(exclude_extensions([state], loose, *data[3:]) for state in prefixes if state[3] != PREFIX)
    assert counts == [5, 5, 7]
    assert all((parent + 1) % child == 0 and {parent, child} <= PREFIX
               for child, parent in OCCUPIED.items())
    print('The only near-maximum prefix through 300 has twelve simple primes.', flush=True)

    tight = UPPER - Fraction(1, 1 << 14)
    prefixes = list(visible_forests(*data[:3], cutoff, data[3], data[5], tight))
    assert len(prefixes) == 3
    assert [exclude_extensions(prefixes, tight, *data[3:], omitted={p}) for p in (313, 397, 499)] == [59, 255, 36]
    assert 314 == 2 * 157 and 398 == 2 * 199 and 500 == 4 * 5**3
    print('The tighter interval forces 313, 397 and 499.', flush=True)

    for mantissa, root_floor, lower in ((Fraction(1999, 1000), 8193, loose),
                                        (Fraction(39999, 20000), 65537, tight)):
        center = 3 * mantissa / 4
        assert center / (1 + Fraction(1, 1 << 16)) > lower
        assert center / ((1 + Fraction(1, 1 << 64)) * (1 + Fraction(1, root_floor))) > lower
    return data[4:]


def verify_fermat_paths():
    assert len(FERMAT_PATHS) == len({row[0] for row in FERMAT_PATHS}) == 37
    for stage, coefficient, power, successors in FERMAT_PATHS:
        assert stage >= 14 and len(successors) >= 1
        root = (coefficient << power) + 1
        assert coefficient % 2 == 1 and coefficient < 1 << power
        assert pow(2, 1 << stage, root) == root - 1
        # A Proth prime needs one base attaining -1 at the half exponent.
        assert any(pow(base, (root - 1) // 2, root) == root - 1 for base in range(2, 64))
        for q in successors:
            assert q > 5 and all(q % d != 0 for d in range(2, isqrt(q) + 1))
        path = (root, *successors)
        assert all((p + 1) % q == 0 and p > q for p, q in zip(path, path[1:]))
        assert OCCUPIED[path[-1]] != path[-2]
    print('The forced suppliers exclude 37 additional Fermat stages at high mantissa.', flush=True)


def verify_primes(primes):
    result = run(['gp', '-fq'], input=f'v={sorted(set(primes))};print(prod(i=1,#v,isprime(v[i])));\n',
                 capture_output=True, text=True, check=True)
    assert not result.stderr.strip() and result.stdout.strip() == '1', result.stderr


def charge(p):
    exponent = 0
    successor = p + 1
    while successor % 5 == 0:
        exponent += 1
        successor //= 5
    return exponent


def block_assignments(lo, hi, transfer):
    weight = tuple(prod(Fraction(p + 1, p) for p in block) for block in BLOCKS)
    budget = tuple(sum(map(charge, block)) for block in BLOCKS)
    spare = UPPER / prod(weight)
    assignments = []
    for mask in range(1 << len(BLOCKS)):
        indices = [i for i in range(len(BLOCKS)) if mask & (1 << i)]
        if sum(budget[i] for i in indices) > transfer:
            continue
        part = prod(weight[i] for i in indices)
        scale = Fraction(5**transfer)
        while scale * lo < part:
            scale *= 2
        while scale * hi >= part:
            if scale * lo < part * spare:
                assignments.append((mask, scale))
            scale /= 2
    return assignments


def one_charge_terminal_bound(cutoff, remaining):
    # Pure terminals start at an odd exponent of at least 13, with ratio at most 1/4.
    power = max(13, (cutoff + 1).bit_length())
    power += 1 - power % 2
    bound = Fraction(8, 3 * ((1 << power) - 2))
    if remaining:
        # There can be only one charged terminal. Its first eligible even exponent is 8.
        power = max(8, ((cutoff + 1) // 5).bit_length())
        power += power % 2
        bound += Fraction(2, (5 << power) - 2)
    return bound


def verify_odd_layer_budget(next_rows, root_tail):
    admissible = [q for q in range(7, 103, 6) if all(q % d for d in range(2, isqrt(q) + 1))]
    assert list(ODD_SEED_PATHS) == admissible
    verify_primes(p for path in ODD_SEED_PATHS.values() for p in path)
    for q, path in ODD_SEED_PATHS.items():
        assert all(p > 5 for p in path)
        assert pow(2, q, path[0]) == path[0] - 1 and path[-1] % 3 == 2
        assert all((p + 1) % child == 0 for p, child in zip(path, path[1:]))
    print('Every prime factor of an odd binary exponent is at least 103.')

    assert frozenset(p for block in BLOCKS for p in block) == PREFIX | {313, 397, 499}
    assert all((p + 1) % child == 0 for block in BLOCKS for child, p in zip(block, block[1:]))
    error = Fraction(1, 1 << 102)
    positive = (Fraction(2, 3), Fraction(2, 3) / (1 - error))
    negative = (Fraction(3, 2) * (1 - error), UPPER)
    nonsquarefree = (1 - error, 1 / (1 - error))
    assert [block_assignments(*positive, h) for h in range(1, 5)] == [[]] * 4
    assert [block_assignments(*negative, h) for h in range(1, 5)] == [[], [], [(15, Fraction(125, 128))], []]
    assert [block_assignments(*nonsquarefree, h) for h in range(1, 7)] == [[(1, Fraction(5, 4))]] + [[]] * 5

    assert (2**9 - 1) == 7 * 73 and (2**11 - 1) == 23 * 89 and 5 * 2**6 - 1 == 11 * 29
    min_single = Fraction(5, 4) * (1 - error)
    assert 2 * 103 - 1 == 5 * 41 and 8 * 103 - 1 == 823
    assert Fraction(128, 103) < min_single * (1 - Fraction(2, 822) - one_charge_terminal_bound(300, 1))

    # Only the first four blocks can lie in the layer with three charges.
    assert 307 + 1 == 4 * 7 * 11 and 311 % 3 == 2
    weight = prod(Fraction(p + 1, p) for block in BLOCKS[:4] for p in block)
    available = tuple(sorted(block[-1] for block in BLOCKS[:4]))
    assert sum(charge(p) for block in BLOCKS[:4] for p in block) == 2
    upper = Fraction(375, 256)
    lower = upper * (1 - error)
    pending = [(313, weight, available, 1)]
    visited = 0
    while pending:
        last, abundance, roots, remaining = pending.pop()
        visited += 1
        assert abundance < lower, (last, abundance, roots, remaining)
        candidates = extension_rows(last, abundance, roots, lower, upper,
                                    lambda limit: one_charge_terminal_bound(limit, remaining), next_rows, root_tail)
        for p, children, _ in candidates:
            spent = charge(p)
            new_abundance = abundance * Fraction(p + 1, p)
            if p not in (397, 499) and spent <= remaining and new_abundance < upper:
                new_roots = tuple(sorted((set(roots) - set(children)) | {p}))
                pending.append((p, new_abundance, new_roots, remaining - spent))
    assert visited == 12316
    print('Every noninitial squarefree layer spends at least 5, and every nonsquarefree layer at least 7.')


def verify_abundance_example():
    primes = (
        7, 13, 19, 31, 37, 61, 73, 79, 103, 127, 157, 199, 313, 397, 487, 499,
        823, 997, 1249, 1279, 1459, 1993, 1999, 2503, 2539, 2557, 2917, 31249,
        3895999, 99649999, 7939999999, 158560549999, 8388607999999, 480138199999999,
        3276799999999999999, 488607117978124999999, 104582426814041932803199,
        3346637658049341849702367, 79719999199999999999999999, 483888397213745117187499999,
        9821707019199979543999999999, 62031249992187499999999999999,
    )
    verify_primes(primes)

    incoming = Counter()
    transfer = 0
    for p in primes:
        assert p % 3 == 1
        odd = p + 1
        odd //= odd & -odd
        while odd % 5 == 0:
            transfer += 1
            odd //= 5
        for q in primes:
            while odd % q == 0:
                assert q < p
                incoming[q] += 1
                odd //= q
        assert odd == 1
    assert len(primes) == 42 and transfer == 151 and max(incoming.values()) == 1
    assert len(set(primes) - incoming.keys()) == 7
    abundance = prod(Fraction(p + 1, p) for p in primes)
    assert 0 < UPPER - abundance < Fraction(1, 1 << 96)
    print('Certified a 42-row forest with abundance within 2^-96 of 3/2 and transfer 5^151.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    rows, tail = verify_forced_forest()
    verify_fermat_paths()
    verify_odd_layer_budget(rows, tail)
    verify_abundance_example()
