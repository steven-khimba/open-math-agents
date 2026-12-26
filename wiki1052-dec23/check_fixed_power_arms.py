"""Finite residue checks for FixedPowerArms.md, standard Python 3.10+.

Adapted from erdos1052-fixed-seed-prefix.py and
erdos1052-fixed-seed-uniform.py in erdos1052-research/research/erdos1052.
"""
from functools import cache
from math import lcm

PRIMES = (3, 5, 11, 13, 19, 37, 41)
PERIOD = lcm(*(next(k for k in range(1, p) if pow(2, k, p) == 1)
               for p in PRIMES))
K = 54
C = 256
FROZEN = (-1, ())


@cache
def preceding(masks, gap):
    """Bit r stores residue r. For 3 use 1,2 then 3 (zero) then 4,5."""
    result = []
    for p, mask in zip(PRIMES, masks, strict=True):
        inv = pow(2, -gap, p)
        new = 0
        for r in range(1, 6 if p == 3 else p):
            if not (mask >> r) & 1:
                continue
            s = (r + 1) * inv % p
            if p == 3:
                if r == 3 and gap != 2:
                    continue
                if s == 0 and r >= 3:
                    continue
                if not s:
                    s = 3
                elif r >= 3:
                    s += 3
            if s:
                new |= 1 << s
        if not new:
            return None
        result.append(new)
    return tuple(result)


@cache
def options(path):
    if path == FROZEN:
        return FROZEN, None
    age, masks = path
    wait = ((age + 1) % PERIOD, masks)
    if age == 2 and masks[0] & 8:
        # A vertex divisible by 3 must have its next marker here.
        other = masks[0] & ~8
        wait = (3, (other,) + masks[1:]) if other else None
    earlier = preceding(masks, age)
    if earlier is None:
        return wait, None
    if any(p != 3 and mask == 1 << (p - 1)
           for p, mask in zip(PRIMES, earlier, strict=True)):
        return wait, FROZEN
    return wait, (1, earlier)


def start(length, exceptional=True):
    """Path just after length low ones. The first is the endpoint."""
    masks = tuple((1 << p) - 2 for p in PRIMES)
    if not exceptional:
        masks = ((1 << 4) + (1 << 5),) + masks[1:]
    for _ in range(length - 1):
        masks = preceding(masks, 1)
        assert masks is not None
    return (1, masks)


@cache
def additions(left, right, carry, target):
    out = []
    for u, next_left in enumerate(options(left)):
        v = target ^ carry ^ u
        next_right = options(right)[v]
        if next_left is not None and next_right is not None:
            out.append((next_left, next_right, (u + v + carry) >> 1, u, v))
    return tuple(out)


def direct(b, limit):
    """Check (1+2^b)VW = 1 mod 2^limit, extending by one bit."""
    j = b.bit_length()
    seed = (1 << b) + 1
    v = (1 << j) - 1
    assert (seed * v * v - 1) % (1 << j) == 0
    states = [(start(j), start(j, False), v, v)]
    for bit in range(j, limit):
        states = [(a, d, x + (u << bit), y + (v << bit))
                  for left, right, x, y in states
                  for a, d, _, u, v in additions(
                      left, right, 0, ((seed * x * y - 1) >> bit) & 1)]
        if not states:
            return bit + 1
    raise AssertionError((b, len(states)))


def first_zero(length):
    """Starting at the common first zero, lift A+B=2^length AB."""
    states = [(start(length), start(length, False), 1, 1)]
    for j in range(7):
        states = [(a, d, x + (u << j), y + (v << j))
                  for left, right, x, y in states
                  for a, d, _, u, v in additions(
                      left, right, 0, ((x + y - (x * y << length)) >> j) & 1)
                  if j > 0 or u == v == 0]
        if not states:
            return j + 1
    raise AssertionError((length, len(states)))


def prefixes():
    paths = [(start(56), start(56, False), 0, 0, 0)]
    for bit in range(K):
        paths = [(a, d, new, x + (u << bit), y + (v << bit))
                 for left, right, carry, x, y in paths
                 for a, d, new, u, v in additions(
                     left, right, carry, ((C - 2) >> bit) & 1)]
    states = set()
    for left, right, carry, x, y in paths:
        a, d = x + 1, y + 1
        assert a + d == C + (carry << K)
        suffix = (a * d - C * (a + d) - carry) % (1 << K)
        states.add((left, right, 0, carry, suffix))
    print("Prefix pairs, distinct tagged states", len(paths), len(states))
    return frozenset(states)


def advance(states):
    return frozenset((a, d, new, target, suffix)
                     for left, right, carry, target, suffix in states
                     for a, d, new, _, _ in additions(left, right, carry, target))


def accepts_suffix(left, right, carry, suffix):
    states = {(left, right, carry)}
    for bit in range(K):
        states = {(a, d, new) for x, y, c in states
                  for a, d, new, _, _ in additions(x, y, c, (suffix >> bit) & 1)}
        if not states:
            return False
    return True


def verify():
    global PRIMES, PERIOD
    assert PERIOD == 180
    base = PRIMES
    PRIMES = base + (17,)
    PERIOD = lcm(PERIOD, 8)
    assert pow(2, 8, 17) == 1
    for b in (2, 4, 8, 16, 32):
        print("Direct b, rejection precision", b, direct(b, 250))
    PRIMES, PERIOD = base, 180
    for function in (preceding, options, additions):
        function.cache_clear()
    for exceptional in (True, False):
        assert start(36, exceptional) == start(37, exceptional)
    depths = [first_zero(length) for length in range(7, 37)]
    print("First-zero rejection depths for L=7..36", depths)
    assert depths == [7] * 30
    history = [prefixes()]
    cycle, period = 316, 180
    for _ in range(cycle + period):
        history.append(advance(history[-1]))
    assert history[cycle] == history[cycle + period]
    print("Equal reachable sets at", cycle, cycle + period)
    print("Largest reachable set", max(map(len, history)))
    assert pow(2, 12, 45) == 1
    for e in range(6, 21):
        i = (1 << e) - 8 - K
        assert i >= 0
        if e >= 9:
            assert i >= cycle
            i = cycle + (i - cycle) % period
        assert not any(accepts_suffix(x, y, c, z)
                       for x, y, c, _, z in history[i])
        print("Rejected exponent, representative position", e, i)
    print("All checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    verify()
