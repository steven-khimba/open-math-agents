"""Finite check for FourLargePower.md. Uses the three-path residue states."""

from functools import lru_cache
from itertools import product
from math import gcd, prod

import check_three_large_power as t


@lru_cache(maxsize=250000)
def choices(i):
    wait, mark = t.choices(i)
    state, seven = t.paths[i]
    if mark is not None and seven and state[1][0] == 4:
        gap = state[0]
        residue = sum(
            1 << ((r + 1) * pow(2, -gap, 7) % 7)
            for r in range(1, 7)
            if (seven >> r) & 1
        )
        residue &= (1 << 3) | (1 << 5)
        mark = t.label((t.paths[mark][0], residue)) if residue else None
    return wait, mark


@lru_cache(maxsize=50000)
def triples(ids):
    a, b, c = map(choices, ids)
    out = [[], []]
    for i, j, k in product((0, 1), repeat=3):
        if None not in (a[i], b[j], c[k]):
            out[i ^ j ^ k].append(((a[i], b[j], c[k]), (i, j, k)))
    return out


AUX = (17, 23, 29, 43, 47, 53, 59, 67, 71, 73, 79, 83, 89, 97)


@lru_cache(maxsize=100000)
def valid(word):
    # At a marked bit j, the prefix below j cannot equal -P modulo p.
    for p in AUX:
        if word.bit_count() < p:
            break
        seen = 0
        low = 0
        bits = word
        while bits:
            seen |= 1 << (low % p)
            one = bits & -bits
            low |= one
            bits ^= one
        if seen == (1 << p) - 1:
            return False
    return True


@lru_cache(maxsize=250000)
def payments(x, length):
    used = 0
    z = x - 1
    a = 1
    while z:
        bit = z & -z
        z ^= bit
        a += bit
        due = 0
        for p in (3, 5, 11, 13, 19, 37, 61):
            if p - 1 > length:
                break
            if a % p == 0:
                if due or (used >> p) & 1:
                    return -1
                due = 1 << p
        used |= due
    return used


def unique(values, length):
    paid = 0
    for v in values:
        uses = payments(v, length)
        if uses < 0 or paid & uses:
            return False
        paid |= uses
    return True


EXP = [i for i in range(720) if gcd(i, 720) == 1]
MODS = (7, 11, 5, 41, 17, 13, 19, 37, 61, 73, 181)
MASK = {}
for q in (*MODS, 2, 4, 8, 16, 32, 64):
    mask = [0] * q
    for i, e in enumerate(EXP):
        mask[pow(3, e, q)] |= 1 << i
    MASK[q] = mask


@lru_cache(maxsize=100000)
def three(x, width, length):
    z = x - 1
    a = 1
    while z:
        bit = z & -z
        z ^= bit
        if a % 3 == 0:
            limit = 1 << min(6, width - bit.bit_length() + 1)
            possible = MASK[limit][((a - x) // bit) % limit]
            word = (x << length) - 1
            prev = (a << length) - 1
            for q in MODS:
                if not possible:
                    return False
                inv = pow(bit << length, -1, q)
                low, left = 0, word
                while left and possible:
                    possible &= ~MASK[q][((prev - low) * inv) % q]
                    one = left & -left
                    low |= one
                    left ^= one
            return bool(possible)
        a += bit
    return True


def adjust(path, r, length):
    state, seven = t.paths[path]
    age, masks = state
    x = ((r - 1) * pow(2, 1 - length, 13) + 1) % 13
    assert (masks[3] >> x) & 1
    if x == 12:
        return t.label((t.t.FROZEN, 0))
    return t.label(((age, masks[:3] + (1 << x,) + masks[4:]), seven))


def compatible_13(length, vals):
    used = False
    for v, r in vals:
        due = r == 4
        low = 1
        z = v - 1
        while z:
            bit = z & -z
            z ^= bit
            low += bit
            if (r - 1 + (low << length)) % 13 == 0:
                if due or (low % 3 == 0 or low % 5 == 0 or low % 11 == 0):
                    return False
                due = True
        if due:
            if used:
                return False
            used = True
    return True


def residue_rows(length):
    if length > 11:
        return [(1,) * 4]  # 13 is covered by the primitive-root test.
    assert length == 10
    allowed = {
        (pow(2, 256 * m, 13) + 1) * pow(pow(2, 256, 13) + 1, -1, 13) % 13
        for m in (1, 2)
    }
    roots = [
        r for r in range(1, 13) if all((r - 1 + pow(2, j, 13)) % 13 for j in range(10))
    ]
    assert roots == [1, 4, 7]
    # The first arm has the possible 3-power. Order the other arms.
    return [
        v
        for v in product(roots, repeat=4)
        if prod(v) % 13 in allowed and v.count(4) <= 1 and v[1] <= v[2] <= v[3]
    ]


def check(length, early_limit):
    start = t.initial(length)
    states = set()
    for row in residue_rows(length) if length == 10 else [(1,) * 4]:
        states.add(
            tuple(
                (adjust(p, r, length), 1, r) if length == 10 else (p, 1, r)
                for p, r in zip((*start, start[-1]), row)
            )
        )
    peak = 1
    for j in range(early_limit):
        after = set()
        for state in states:
            ids, a, r = zip(*state, strict=True)
            if j < length:
                parity = (sum(a) >> j) & 1
            else:
                parity = ((prod((x << length) - 1 for x in a) - 1) >> (length + j)) & 1
            group = triples(ids[:3])
            for i, last in enumerate(choices(ids[3])):
                if last is None:
                    continue
                for first, bits in group[parity ^ i]:
                    if not j and i and bits == (1, 1, 1):
                        continue
                    nxt = first + (last,)
                    if all(t.paths[k][0] == t.t.FROZEN for k in nxt):
                        continue
                    values = tuple(
                        x + (v << j) for x, v in zip(a, bits + (i,), strict=True)
                    )
                    if not unique(values, length):
                        continue
                    if not all(three(x, j + 1, length) for x in values):
                        continue
                    if length == 10 and not compatible_13(length, zip(values, r)):
                        continue
                    if length < 24 and not all(
                        valid((x << length) - 1) for x in values
                    ):
                        continue
                    after.add(tuple(sorted(zip(nxt, values, r, strict=True))))
        states = after
        peak = max(peak, len(states))
        if not states:
            print("Length, depth, peak", length, j + 1, peak, flush=True)
            return
    raise AssertionError((length, len(states)))


def verify():
    assert all(pow(2, 180, q) == 1 for q in (*t.t.PRIMES, 7))
    assert all(pow(3, 720, q) == 1 for q in (*MODS, 64))
    for p in (3, 5, 11, 13, 19, 37, 61):
        assert len({pow(2, j, p) for j in range(p - 1)}) == p - 1
    print("Root assignments modulo 13 at length 10", residue_rows(10))
    for length in range(10, 61):
        check(length, 55 if length == 60 else 190)
    print("All checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    verify()
