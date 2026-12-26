"""Three small-seed paths with terminal heads, adapted from check_three_small_power.py."""
from functools import lru_cache
from itertools import product
from check_three_small_power import (
    FULL, PRIMES, check_even_powers, compatible_at, power_three, quotient_residues,
)


def verify(b, limit=400):
    seed = (1 << b) + 1
    targets = tuple(quotient_residues(b, p) for p in PRIMES)
    tests = tuple(i for i, p in enumerate(PRIMES) if targets[i] != FULL[i])

    # State (shift, last marker, ternary code, top masks, seen zeros at 7 and 31).
    # Code 1 or 2 is the current residue, 3 marks a power of 3,
    # and 4,5 mean residues 1,2 after the unique power of 3.
    # A 2 at the end may be terminal. Only count actual multiples of 3.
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
            if not mask:
                return None
            if nxt == 3:
                mask &= power_three(p, (1 << j) % p, v % p)
                if not mask:
                    return None
            updated.append(mask)
        return (v + (1 << j), j, nxt, tuple(updated), tuple(seen))

    initial = (4 * b if b >= 4 else 2 * b).bit_length() - 1
    start = FULL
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
                if (x[2] >= 3) + (y[2] >= 3) + (z[2] >= 3) > 1:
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
    for b in (4, 8, 16, 32, 64):
        precision, peak = verify(b)
        print(
            f"b={b}: rejected at {precision} bits (peak {peak:,} states).", flush=True
        )
