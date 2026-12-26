"""Replay ThreeLargePower.md with the path states of check_fixed_power_arms.

Adapts erdos1052-three-root-uniform.py in
erdos1052-research/research/erdos1052, including its constant-block method.
"""
from functools import cache, lru_cache
from itertools import product
from math import gcd

import check_fixed_power_arms as t

t.PRIMES = (3, 5, 11, 13, 19, 37, 61, 181, 41)
K = 140
R = 11
C = 1 << R
POWERS = [tuple(1 << pow(3, e, p) for p in t.PRIMES[1:])
          for e in range(360) if gcd(e, 360) == 1]

# Before a zero at 3 the last vertex is 2^g 3^e - 1.
def reverse_masks():
    table = {}
    for g in range(180):
        for row in POWERS:
            residues = tuple(1 << ((pow(2, g, p)*(v.bit_length()-1)-1) % p)
                             for p, v in zip(t.PRIMES[1:], row, strict=True))
            table.setdefault(residues[:-1], set()).add(residues[-1])
    return table


BEFORE = reverse_masks()


def may_enter(masks):
    key = masks[1:-1]
    if any(v.bit_count() != 1 for v in key):
        return True
    return any(v & masks[-1] for v in BEFORE.get(key, ()))


@cache
def reduce_masks(masks):
    allowed = [0] * len(POWERS[0])
    for row in POWERS:
        if all(a & b for a, b in zip(row, masks[1:], strict=True)):
            for j, a in enumerate(row):
                allowed[j] |= a
    return (1, (8, *allowed)) if all(allowed) else None


# Index path states by integers, for sorting and hashing.
paths = []
index = {}


def label(state):
    if state is not None and state[0] == t.FROZEN:
        state = (t.FROZEN, 0)
    if state is None:
        return None
    if state not in index:
        index[state] = len(paths)
        paths.append(state)
    return index[state]


@cache
def choices(path):
    old, seven = paths[path]
    wait, mark = t.options(old)
    if mark is not None:
        if old[1][0] == 4:
            # Residue 2 before the exception. New vertex must be 3^e.
            if mark == t.FROZEN:
                # The mandatory next marker two bits away is impossible.
                mark = None
            else:
                masks = mark[1]
                assert masks[0] == 8
                mark = reduce_masks(masks)
        elif mark != t.FROZEN and mark[1][0] == 4 and not may_enter(mark[1]):
            mark = t.FROZEN
        elif mark != t.FROZEN and mark[1][0] == 32:
            # Residue 2 with no exception available.
            mark = t.FROZEN
    before = seven
    if mark and seven and old[1][0] == 4:
        inv = pow(2, -old[0], 7)
        allowed = sum(1 << ((r+1)*inv % 7) for r in range(1, 7) if (seven >> r) & 1)
        if not (allowed & ((1 << 3) | (1 << 5))):
            mark = None
        seven = 0
    if mark and seven:
        inv = pow(2, -old[0], 7)
        seven = sum(1 << ((r+1)*inv % 7) for r in range(1, 7) if (seven >> r) & 1) & ~1
        if not seven:
            mark = None
    return label((wait, before)) if wait else None, label((mark, seven)) if mark else None


def initial(length):
    m = 126
    for _ in range(length-1):
        m = sum(1 << ((r+1)*4 % 7) for r in range(1, 7) if (m >> r) & 1) & ~1
    return tuple(label((t.start(length, i == 0),m)) for i in range(3))


@lru_cache(maxsize=80000)
def extensions(triple, parity):
    a, b, c = map(choices, triple)
    out = []
    for i, j in product((0, 1), repeat=2):
        k = parity ^ i ^ j
        after = a[i], b[j], c[k]
        if None not in after and not all(paths[r][0] == t.FROZEN for r in after):
            out.append((after, (i, j, k)))
    return tuple(out)


def early(length):
    states = {(initial(length), (1, 1, 1))}
    limit = 36 if length < 36 else 12
    for bit in range(limit):
        after = set()
        for triple, values in states:
            a, b, c = values
            expr = a+b+c - ((a*b+b*c+c*a) << length) + (a*b*c << (2*length))
            for nxt, bits in extensions(triple, (expr >> bit) & 1):
                if bit == 0 and bits == (1, 1, 1):
                    continue
                new = tuple(x + (v << bit) for x, v in zip(values, bits, strict=True))
                after.add((nxt, new))
        states = after
        if not states:
            return bit + 1
    raise AssertionError((length, len(states)))


def direct():
    b = 128
    length = b - R
    states = {tuple((p, 1) for p in initial(length))}
    for j in range(170):
        after = set()
        for state in states:
            triple, (a, d, c) = zip(*state, strict=True)
            expr = a+d+c - ((a*d+d*c+a*c) << length) + (a*d*c << (2*length))
            parity = ((expr + (expr << b) - C) >> j) & 1
            for nxt, bits in extensions(triple, parity):
                new = tuple(sorted((p, x + (v << j))
                                   for p, x, v in zip(nxt, (a,d,c), bits, strict=True)))
                after.add(new)
        states = after
        if not states:
            return j + 1
    raise AssertionError(len(states))


def prefixes():
    states = {tuple((path, 1) for path in initial(180))}
    for j in range(K):
        after = set()
        for state in states:
            triple, values = zip(*state, strict=True)
            parity = ((sum(values) - C) >> j) & 1
            for nxt, bits in extensions(triple, parity):
                new = tuple(sorted((p, x + (v << j))
                                   for p, x, v in zip(nxt, values, bits, strict=True)))
                after.add(new)
        states = after
    tagged = set()
    for state in states:
        triple, (a, b, c) = zip(*state, strict=True)
        s = a + b + c
        carry, remainder = divmod(s - C, 1 << K)
        assert not remainder and 0 <= carry <= 2
        constant = int(carry > 0)
        suffix = (a*b + b*c + c*a - C*s - constant) % (1 << K)
        for nxt, bits in extensions(triple, carry & 1):
            tagged.add((tuple(sorted(nxt)), sum(bits) >> 1, constant, suffix))
    print("Final prefixes, tagged states", len(states), len(tagged))
    return tagged


@lru_cache(maxsize=150000)
def additions(triple, carry, target):
    return tuple((tuple(sorted(nxt)), (sum(bits) + carry) >> 1)
                 for nxt, bits in extensions(triple, target ^ (carry & 1)))


def advance(states):
    return {(nxt, new, constant, suffix)
            for triple, carry, constant, suffix in states
            for nxt, new in additions(triple, carry, constant)}


def accepts(triple, carry, suffix):
    states = {(triple, carry)}
    for j in range(K):
        bit = (suffix >> j) & 1
        states = {new for paths, c in states for new in additions(paths, c, bit)}
        if not states:
            return False
    return True


def verify():
    assert t.PERIOD == 180 and all(pow(2, 180, p) == 1 for p in (*t.PRIMES, 7))
    assert all(360 % (p-1) == 0 for p in t.PRIMES[1:])
    assert initial(180) == initial(181)
    print("First-zero depths at lengths 9 through 180", [early(i) for i in range(9, 181)])
    print("b=128 direct rejection depth", direct())
    states = prefixes()
    start, period = 429, 180
    indices = {}
    for exponent in range(8, 22):
        i = (1 << exponent) - R - K - 1
        if exponent >= 10:
            assert i >= start
            i = start + (i - start) % period
        indices.setdefault(i, []).append(exponent)
    assert pow(2, 12, 45) == 1 and min(indices) >= 0 and max(indices) < start + period
    peak = 0
    for i in range(start + period + 1):
        peak = max(peak, len(states))
        if i == start:
            saved = states
        if i in indices:
            found = any(accepts(x, c, s) for x, c, _, s in states)
            print("Position, exponents, states, accepts", i, indices[i], len(states), found)
            assert not found
        if i % 50 == 0:
            print("Checkpoint", i, len(states), len(paths))
        if i < start + period:
            states = advance(states)
    assert states == saved
    print("Equal sets at", start, start + period, "peak", peak)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    verify()
