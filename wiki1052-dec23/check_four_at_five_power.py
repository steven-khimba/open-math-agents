"""FourAtFivePower finite checks. Adapts the reverse transitions of
check_three_small_power.py, using the signed factor in place of a Fermat seed.
"""

from functools import lru_cache
from itertools import product
from math import lcm, prod

from check_three_small_power import (
    FULL,
    PRIMES,
    check_even_powers,
    compatible_at,
    power_three,
)


def check_orders():
    qs = (3, 5, 11, 13, 19, 29, 67)
    for q in qs:
        assert all(q % d for d in range(2, q))
        assert next(i for i in range(1, q) if pow(2, i, q) == 1) == q - 1
    period = lcm(*(q - 1 for q in qs))
    assert period == 13860
    for p in PRIMES:
        modulus = 25 if p == 5 else p
        assert pow(2, period, modulus) == (16 if p == 17 else 1)
    print(f"Primitive primes {qs} give period {period}.", flush=True)


def verify(arity, limit=205):
    seed = 5
    # In the triple case the raw singleton forces product residue 1
    # for all these primes except 17. Bit 1 is the mask for residue 1.
    tests = tuple(i for i, p in enumerate(PRIMES) if p != 17) if arity == 3 else ()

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

    initial = 2
    start = tuple(m if seed % p else m & ~(1 << (p - 1)) for m, p in zip(FULL, PRIMES))
    first = (1, 0, 1, start, (0, 0))
    for j in range(1, initial):
        first = advance(first, j)
    assert first and (seed * first[0] ** arity - (-1) ** arity) % (1 << initial) == 0
    states = {(first,) * arity}
    peak = 1
    for j in range(initial, limit):
        new = set()
        for arms in states:
            parity = ((seed * prod(t[0] for t in arms) - (-1) ** arity) >> j) & 1
            choices = [
                (path if path[2] != 3 or j - path[1] != 2 else None, advance(path, j))
                for path in arms
            ]
            if arity <= 2:
                for bits in product((0, 1), repeat=arity):
                    if sum(bits) % 2 != parity:
                        continue
                    cand = [choice[bit] for choice, bit in zip(choices, bits)]
                    if all(cand) and sum(x[2] >= 2 for x in cand) <= 1:
                        new.add(tuple(sorted(cand)))
                continue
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
                    if not compatible_at(h, l, m, r, 1 << 1):
                        break
                else:
                    new.add(tuple(sorted((x, y, z))))
        states = new
        peak = max(peak, len(states))
        if not states:
            return j + 1, peak
    raise AssertionError((arity, len(states)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_even_powers()
    check_orders()
    for arity, expected in enumerate(((9, 1), (25, 13), (205, 5692)), 1):
        precision, peak = verify(arity, 205 if arity == 3 else 25)
        assert (precision, peak) == expected
        print(
            f"Tops in scaled factor = {arity}, first empty precision = {precision}, peak states = {peak:,}.",
            flush=True,
        )
