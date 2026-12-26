"""Two exclusions at a=28, s=67 from character and cardinality bounds."""

from math import gcd, prod, isqrt
from functools import lru_cache
from check_four_simple import character_vectors


D = {11, 17, 19, 29, 31, 37, 41, 59, 61, 67, 181, 421, 449, 1741, 1861, 15790321}
MINIMUM = {
    17: (4, {41761}),
    181: (2, {16381}),
    449: (2, {100801}),
    1741: (2, {1515541}),
    1861: (2, {1229, 1409}),
    37: (4, {89, 10529}),
    421: (4, {97, 137, 1181969}),
    15790321: (2, {233, 257, 50778401}),
}
SECOND = {
    17: (8, {18913, 184417}),
    181: (4, {1777, 301993}),
    449: (4, {20321481601}),
    1741: (4, {3457, 1328818633}),
    1861: (4, {185897, 1897729}),
    421: (8, {264289, 1867014467578129}),
    15790321: (4, {65537, 514859953, 921208994271281}),
}


def column(value, targets):
    return sum(1 << i for i, q in enumerate(targets)
               if pow(value, (q-1)//2, q) == q-1)


def check_blocks():
    assert 2**28+1 == 17*15790321
    assert all(all(p % d for d in range(2, isqrt(p)+1)) for p in D)
    assert all(all(p % d for d in range(2, isqrt(p)+1))
               for source in (421, 15790321) for p in MINIMUM[source][1])
    known = {11, 19, 29, 31, 41, 59, 61, 67, 17, 15790321}
    for p in (11, 19, 29, 31, 41, 59, 61, 67):
        odd = (p*p+1)//2
        for q in D | {5, 13}:
            while odd % q == 0:
                known.add(q)
                odd //= q
        assert odd == 1
    assert known - {5, 13} == D
    for p in (17, 181, 449, 1741, 1861):
        assert any((p+1) % q == 0 for q in (3, 5, 7, 13))
    for p in (17, 37, 421):
        assert any((p*p+1) % q == 0 for q in (5, 13))
    for table in (MINIMUM, SECOND):
        used = prod(D)
        for p, (power, block) in table.items():
            odd = (p**power+1)//2
            for q in D:
                while odd % q == 0:
                    odd //= q
            assert odd == prod(block)
            for q in block:
                assert gcd(q, used) == 1
                used *= q
    assert (421+1)//2 == 211
    assert (15790321+1)//2 == 1361*5801
    assert gcd(211*1361*5801, prod(D)) == 1


def canonical_basis(vectors):
    basis = ()
    for value in vectors:
        basis = add_vector(basis, value)
    return basis


def add_vector(basis, value):
    x = value
    for b in basis:
        if x & (1 << (b.bit_length() - 1)):
            x ^= b
    if not x:
        return basis
    pivot = 1 << (x.bit_length() - 1)
    reduced = [b ^ x if b & pivot else b for b in basis]
    reduced.append(x)
    reduced.sort(key=int.bit_length, reverse=True)
    return tuple(reduced)


def dependent(basis, value):
    return add_vector(basis, value) == basis


@lru_cache(maxsize=None)
def feasible(basis, groups, limit):
    """Can one vector per group lie in a span of dimension at most limit?"""
    remaining = []
    for group in groups:
        if any(dependent(basis, value) for value in group):
            continue
        remaining.append(group)
    if not remaining:
        return True
    if len(basis) >= limit:
        return False

    # Branch on the group producing the fewest distinct span extensions.
    choices = []
    for i, group in enumerate(remaining):
        extensions = {add_vector(basis, value) for value in group}
        choices.append((len(extensions), i, extensions))
    _, chosen, extensions = min(choices, key=lambda x: x[0])
    rest = tuple(remaining[:chosen] + remaining[chosen + 1:])
    return any(feasible(new_basis, rest, limit) for new_basis in extensions)


def fit(fixed, groups, targets):
    if len(fixed) > 6:
        return False
    # Each coprime block costs at least one base. Its character
    # vector lies in the span of those bases even if composite.
    basis = canonical_basis(column(q, targets) for q in fixed)
    return feasible(basis, tuple(tuple(sorted(g)) for g in groups),
                    len(basis) + 6 - len(fixed))


def check_case(source):
    other = 15790321 if source == 421 else 421
    fixed = MINIMUM[source][1]
    primary = (17, 181, 449, 1741, 1861)
    targets = tuple(sorted(D - {1741}))
    higher = {p: character_vectors(p, targets, D, 2*power)
              for p, (power, _) in MINIMUM.items()}
    survivors = []
    for mask in range(32):
        known = fixed.copy()
        groups = []
        for i, p in enumerate(primary):
            if mask & (1 << i):
                known |= MINIMUM[p][1]
            else:
                groups.append(higher[p])
        for b37 in range(3):
            for b in range(3):
                extra = known.copy()
                tests = groups.copy()
                for p, mode in ((37, b37), (other, b)):
                    if mode == 0:
                        if p == 421:
                            extra.add(211)
                        elif p == 15790321:
                            extra.update((1361, 5801))
                    elif mode == 1:
                        extra |= MINIMUM[p][1]
                    else:
                        tests.append(higher[p])
                if fit(extra, tests, targets):
                    survivors.append((mask, b37, b))
    assert survivors == ([(0, 0, 2)] if source == 421 else [(0, 0, 2), (0, 2, 2)])

    targets = tuple(sorted(D))
    sources = primary + (other,)
    higher = {p: character_vectors(p, targets, D, 2*SECOND[p][0])
              for p in sources}
    for mask in range(1, 64):
        known = fixed.copy()
        groups = []
        for i, p in enumerate(sources):
            if mask & (1 << i):
                known |= SECOND[p][1]
            else:
                groups.append(higher[p])
        assert not fit(known, groups, targets)

    support = D | fixed
    targets = ((11, 19, 29, 31, 37, 41, 59, 61, 67, 97, 137, 1181969)
               if source == 421 else (11, 17, 19, 29, 31, 37, 41, 59, 61, 67, 181, 421))
    groups = [character_vectors(p, targets, support, 2*SECOND[p][0]) for p in sources]
    for p in fixed:
        assert any((p+1) % q == 0 for q in (3, 5, 7, 13))
        start = 4 if any((p*p+1) % q == 0 for q in (5, 13)) else 2
        groups.append(character_vectors(p, targets, support, start))
    assert not feasible((), tuple(tuple(sorted(g)) for g in groups), 3)
    print(f"Excluded v2(e_{source})={MINIMUM[source][0].bit_length()-1}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_blocks()
    check_case(421)
    check_case(15790321)
