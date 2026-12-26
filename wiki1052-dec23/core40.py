"""Finite part of Core40.md. All abundance inequalities are rational."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod
from sympy import factorint, isprime, primerange


@lru_cache(None)
def base(x):
    if not 1 < x < 2**64:
        raise ArithmeticError(x)
    factors = factorint(x)
    if len(factors) != 1:
        return None
    p, e = next(iter(factors.items()))
    assert isprime(p) and p**e == x
    return int(p)


@lru_cache(None)
def chains(x):
    """All prefixes of the chain on x with distinct full block bases."""
    ans, used = [], set()
    y, ratio, blocks = x, F(1), ()
    while True:
        p = base(y)
        if p is None or p in used:
            return tuple(ans)
        used.add(p)
        ratio *= F(y + 1, y)
        blocks += (y,)
        ans.append((ratio, frozenset(used), blocks))
        y = 2*y - 1


def paths(x, used=frozenset()):
    """Forward for inactive paths, including the option to stop at each end."""
    for ratio, primes, blocks in chains(x):
        if primes & used:
            break
        yield ratio, primes, blocks
        p = base(blocks[-1])
        if blocks[-1] > p:
            for a, s, v in paths(2*p - 1, primes | used):
                yield ratio*a, primes | s, blocks + v


def inactive(groups, v=F(1), used=frozenset(), blocks=()):
    if not groups:
        yield v, used, blocks
        return
    yield from inactive(groups[1:], v, used, blocks)
    for a, primes, xs in groups[0]:
        if not (used & primes) and v*a < 2:
            yield from inactive(groups[1:], v*a, used | primes, blocks + xs)


def eligible(x):
    # For odd x >= 5 the only excluded heads are Mersenne heads.
    return x >= 5 and (x & (x + 1)) != 0


def check_small_growth():
    for q in (3, 5, 7):
        x = 2*q - 1
        for z in range(5, 3*q - 2, 2):
            if not eligible(z):
                continue
            for _, used, blocks in chains(z):
                if base(blocks[-1]) == q and blocks[-1] > q:
                    assert base(x) in used  # would repeat a base
    print("small growth checked", (3, 5, 7))


def limit(v):
    return 1 + int(24/(2-v))


best = F(0)
witness = None
counts = Counter()
largest_limit = 0
rejected = 0


def search(v, used, inactive_blocks, reverse=()):
    """The extra path is added from its terminal chain back to its start."""
    global best, witness, largest_limit, rejected
    if v >= 2:
        rejected += 1
        return
    counts[len(reverse)] += 1
    if v > best:
        best, witness = v, (inactive_blocks, reverse)
    if not reverse:
        H = limit(v)
        largest_limit = max(largest_limit, H)
        for x in range(5, H+1, 2):
            if not eligible(x):
                continue
            for a, primes, blocks in chains(x):
                if primes & used or v*a >= 2:
                    break
                search(v*a, used | primes, inactive_blocks, (blocks,))
        return

    x = reverse[-1][0]
    q = (x+1)//2
    if not isprime(q) or q in used:
        return  # the active head is reached or its predecessor is impossible
    H = limit(v)
    largest_limit = max(largest_limit, H)
    e, y = 2, q*q
    while y <= 1 + e*(q+1)*H:
        z = y
        while z % 2:
            if z <= H and eligible(z) and 2*(z-1) >= 3*(x-1):
                for a, primes, blocks in chains(z):
                    if blocks[-1] == y and not (used & primes):
                        search(v*a, used | primes, inactive_blocks, reverse + (blocks,))
                    if blocks[-1] >= y:
                        break
            z = (z+1)//2
        e, y = e+1, y*q


if __name__ == "__main__":
    check_small_growth()
    groups = [tuple(paths(2**t - 1)) for t in primerange(2, 31)
              if base(2**t - 1)]
    # Core39 gives the only two possible cycles.
    groups += [(tuple_item,) for x, y in ((5, 9), (13, 49))
               for tuple_item in chains(x) if tuple_item[2][-1] == y]
    for v, used, inactive_blocks in inactive(groups):
        search(v, used, inactive_blocks)
    print("prefixes by number of extra chains", sorted(counts.items()))
    print("reverse extensions discarded at product >= 2", rejected)
    print("largest head cutoff", largest_limit)
    print("maximum prefix", best)
    print("inactive blocks and reverse path", witness)
    xs = witness[0] + sum(witness[1], ())
    assert len({base(x) for x in xs}) == len(xs)
    assert prod(F(x+1, x) for x in xs) == best
    assert best == F(1475739525896764129280, 737869891662235082491)
    bound = (1 + best/2) / (1 - F(8, 2**31))
    assert bound < F(199999984, 100000000)
    print("upper bound", bound, float(bound))
