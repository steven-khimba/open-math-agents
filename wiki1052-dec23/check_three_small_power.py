"""Small three-arm full-power replay. Adapted from
erdos1052-three-root-coupled.py and check_fixed_power_arms.py.
"""

from functools import lru_cache
from itertools import product
from math import gcd, lcm

PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
FULL = tuple((1 << p) - 2 for p in PRIMES)


def check_even_powers():
    """Find a reverse vertex with a proper prime factor of multiplicity one."""
    primes = tuple(
        n for n in range(3, 140, 2) if all(n % d for d in range(2, n) if d * d <= n)
    )
    assert tuple(p for p in primes if p <= 43) == (3,) + PRIMES
    total = 0
    for r in (3,) + PRIMES:
        for k in range(3, 41):
            # For i<=k+1 the reverse vertex is
            # 1+(r^(2^k)-1)/2^i. The window already guarantees size >139
            # for k>=4 by r>=3 and (2^k)-i>=11. Check k=3 directly.
            assert 3**8 > 139 * 2**4
            assert k == 3 or (1 << k) - (k + 1) >= 11
            assert any(
                0 < (pow(r, 1 << k, p * p) - 1 + (1 << i)) % (p * p)
                and (pow(r, 1 << k, p) - 1 + (1 << i)) % p == 0
                for p in primes
                for i in range(1, k + 2)
            ), (r, k)
            total += 1
    print(
        f"Even powers: {total} reverse obstructions using primes through 139.",
        flush=True,
    )


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


@lru_cache(maxsize=131072)
def multiply(left, right, prime):
    result = 0
    for x in members(left):
        for y in members(right):
            result |= 1 << (x * y % prime)
    return result


def quotient_residues(b, prime):
    seed = (1 << b) + 1
    modulus = prime * seed if seed % prime == 0 else prime
    order = 1
    while pow(2, b * order, modulus) != 1:
        order += 1
    period = lcm(order, 2)
    result = 0
    for m in range(1, period):
        if gcd(m, period) != 1:
            continue
        num = pow(2, b * m, modulus) + 1
        if modulus != prime:
            assert num % seed == 0
            value = num // seed % prime
        else:
            value = num * pow(seed, -1, prime) % prime
        result |= 1 << value
    return result


@lru_cache(maxsize=131072)
def compatible_at(i, left, middle, right, target):
    p = PRIMES[i]
    if left.bit_count() + middle.bit_count() > p - 1:
        return True
    pair = multiply(left, middle, p)
    if pair.bit_count() + right.bit_count() > p - 1:
        return True
    return bool(multiply(pair, right, p) & target)


@lru_cache(maxsize=16384)
def power_three(p, scale, shift):
    return sum(
        1 << r
        for r in {
            (pow(3, e, p) * scale - shift) % p
            for e in range(1, p - 1)
            if gcd(e, p - 1) == 1
        }
    )


def verify(b, limit=400):
    seed = (1 << b) + 1
    targets = tuple(quotient_residues(b, p) for p in PRIMES)
    tests = tuple(i for i, p in enumerate(PRIMES) if targets[i] != FULL[i])

    # State (shift, last marker, ternary code, top masks, seen zeros at 7 and 31).
    # Code 1 or 2 is the current residue, 3 marks a power of 3,
    # and 4 means residue 1 after the unique power of 3.
    @lru_cache(maxsize=32768)
    def advance(path, j):
        v, last, code, masks, used = path
        gap = j - last
        nxt = ((code + 1) * (-1 if gap % 2 else 1)) % 3
        if code == 3 and gap != 2 or nxt == 0 and code >= 3:
            return None
        if nxt == 0:
            nxt = 3
        elif code >= 3:
            if nxt == 2:
                return None
            nxt += 3
        updated = []
        seen = list(used)
        for i, p in enumerate(PRIMES):
            # For a marker at j the vertex is (P+v)/2^j. The indicated
            # bit marks exactly the top residue giving a zero vertex.
            bit = 1 << (-v % p)
            mask = masks[i]
            if p == 7 or p == 31:
                index = int(p == 31)
                h = p.bit_length()
                # A zero at the last marker requires gap h. Its prefix
                # excluded the bit at last, unlike the current value v.
                if gap != h:
                    mask &= ~(1 << (((1 << last) - v) % p))
                if mask & bit:
                    if used[index] & bit:
                        mask &= ~bit
                    else:
                        seen[index] |= bit
            else:
                mask &= ~bit
            if seed % p == 0:
                mask &= ~(1 << ((-v - (1 << j)) % p))
            if not mask:
                return None
            if nxt == 3:
                mask &= power_three(p, (1 << j) % p, v % p)
                if not mask:
                    return None
            updated.append(mask)
        return (v + (1 << j), j, nxt, tuple(updated), tuple(seen))

    initial = (4 * b if b >= 4 else 2 * b).bit_length() - 1
    start = tuple(m if seed % p else m & ~(1 << (p - 1)) for m, p in zip(FULL, PRIMES))
    first = (1, 0, 1, start, (0, 0))
    for j in range(1, initial):
        first = advance(first, j)
    assert first and (seed * first[0] ** 3 + 1) % (1 << initial) == 0
    states = {(first,) * 3}
    peak = 1
    for j in range(initial, limit):
        new = set()
        for arms in states:
            a, b1, c = arms
            parity = ((seed * a[0] * b1[0] * c[0] + 1) >> j) & 1
            choices = [
                (path if path[2] != 3 or j - path[1] != 2 else None, advance(path, j))
                for path in arms
            ]
            for i, k in product((0, 1), repeat=2):
                x, y, z = choices[0][i], choices[1][k], choices[2][parity ^ i ^ k]
                if not x or not y or not z:
                    continue
                if (x[2] >= 2) + (y[2] >= 2) + (z[2] >= 2) > 1:
                    continue
                for h in tests:
                    l, m, r = x[3][h], y[3][h], z[3][h]
                    if l == FULL[h] or m == FULL[h] or r == FULL[h]:
                        continue
                    if not compatible_at(h, l, m, r, targets[h]):
                        break
                else:
                    new.add(tuple(sorted((x, y, z))))
        states = new
        peak = max(peak, len(states))
        if not states:
            return j + 1, peak
    raise AssertionError((b, len(states)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_even_powers()
    for b in (2, 4, 8, 16, 32, 64):
        precision, peak = verify(b)
        print(
            f"b={b}: rejected at {precision} bits (peak {peak:,} states).", flush=True
        )
