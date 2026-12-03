#!/usr/bin/env python3
from functools import lru_cache
from heapq import heappop, heappush
import sys

limit = 2 ** int(sys.argv[1])
forbidden = {3, 5, 7, 17, 67, 83, 331, 661, 26388279066623}
leaves = (11, 19, 23, 31, 47, 127, 383, 8191, 131071, 524287, 2147483647)


@lru_cache(maxsize=250000)
def survives_miller_rabin(p):
    if p < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if p % d == 0:
            return p == d
    power = p - 1
    squarings = 0
    while power % 2 == 0:
        squarings += 1
        power //= 2
    for base in (2, 7, 61):
        if base % p == 0:
            continue
        x = pow(base, power, p)
        if x in (1, p-1):
            continue
        for _ in range(squarings-1):
            x = x*x % p
            if x == p-1:
                break
        else:
            return False
    return True


mask = {p: 1 << i for i, p in enumerate(leaves) if p < limit}
queue = sorted(mask)
known = []
carriers = {}
neutral_children = {}


def insert(p, support, charged, children):
    if p in forbidden or not survives_miller_rabin(p):
        return
    if charged:
        if p in carriers:
            assert carriers[p] == children
        carriers[p] = children
    elif p in mask:
        assert mask[p] == support
    else:
        mask[p] = support
        neutral_children[p] = children
        heappush(queue, p)


def add_groups(product, support, first, children):
    shift = 2 * product
    while shift <= limit:
        insert(shift-1, support, False, children)
        if 3*shift <= limit:
            insert(3*shift-1, support, True, children)
        shift *= 2
    for i in range(first, len(known)):
        child = known[i]
        if 2*product*child > limit:
            break
        if not (support & mask[child]):
            add_groups(product*child, support | mask[child], i+1, children+(child,))


while queue:
    largest = heappop(queue)
    add_groups(largest, mask[largest], 0, (largest,))
    known.append(largest)

by_arity = {arity: sum(len(children)==arity for children in carriers.values())
            for arity in range(1, max(map(len, carriers.values()))+1)}
print('neutral rooted labels', len(known), 'carrier choices', len(carriers), by_arity, file=sys.stderr)
for p in sorted(neutral_children):
    print('N', p, *sorted(neutral_children[p]))
for p in sorted(carriers):
    print('Q', p, *sorted(carriers[p]))
