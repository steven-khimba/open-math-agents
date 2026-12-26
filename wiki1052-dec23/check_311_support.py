"""Rank lower bound for four simple primes with five fixed squares."""

from check_28_prefix import character_groups
from check_28_support import feasible
from collections import Counter
from math import isqrt, prod
from itertools import combinations

SQUARES = (11, 17, 19, 31, 311)
BLOCKS = {
    29: (353641,),
    37: (89, 10529),
    61: (6922921,),
    181: (1777, 301993),
    137: (41, 1409, 3049),
    353: (7763701441,),
}


def check():
    assert [p*p+1 for p in SQUARES] == [2*61, 2*5*29, 2*181, 2*13*37, 2*137*353]
    for p, factors in BLOCKS.items():
        assert p**4+1 == 2*prod(factors)
    bases = set(SQUARES) | BLOCKS.keys()
    for factors in BLOCKS.values():
        bases.update(factors)
    assert len(bases) == 21
    assert all(p % q for p in bases for q in range(2, isqrt(p)+1))

    for omit in (None, *BLOCKS):
        known = bases - set(BLOCKS.get(omit, ()))
        if omit == 137:
            # At a=28 the binary output forces one more base.
            assert 2**28+1 == 17*15790321
            assert all(15790321 % q for q in range(2, isqrt(15790321)+1))
            known.add(15790321)
        fixed = {p: p*p for p in SQUARES}
        fixed.update({p: p**4 for p in BLOCKS if p != omit})
        # The values of fixed are only markers for rows we skip.
        # All other known bases may have arbitrary admissible exponents.
        groups = tuple(tuple(sorted(g)) for g in character_groups(fixed, Counter(known), 1))
        assert not feasible((), groups, 3)
        print('Omitted:', omit, 'known bases:', len(known), 'minimum total:', len(known)+4)
        feasible.cache_clear()


    excluded = []
    for omit in combinations(BLOCKS, 2):
        known = bases | {15790321}
        for p in omit:
            known.difference_update(BLOCKS[p])
        if len(known) < 19:
            continue
        fixed = {p: p*p for p in SQUARES}
        fixed.update({p: p**4 for p in BLOCKS if p not in omit})
        groups = tuple(tuple(sorted(g)) for g in character_groups(fixed, Counter(known), 1))
        assert not feasible((), groups, 3), omit
        excluded.append(omit)
        feasible.cache_clear()
    assert len(excluded) == 9
    print('Excluded pairs of omissions at a=28:', excluded)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
