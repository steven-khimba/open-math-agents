"""First 20 scales of the mixed index pq, when the leaf 2^p−1 is absent."""
from math import gcd, prod


PERIOD = 27720
FORBIDDEN = (5, 7, 11, 13, 17, 23, 31, 127)
MODULUS = prod(FORBIDDEN) * 19 * 8
LAST = 20


def allowed(x):
    if any(x % r == 0 for r in FORBIDDEN):
        return False
    # A power of 19 could only have even exponent, since 19+1 pays 5.
    return x % 19 != 0 or (x % 8 == 1 and x % 5 == 1)


def possible(p, gap, last=LAST):
    # At offset e, deficit is measured in units 1/(3*2^e).
    # A path records its last offset, weight (1 or 3) and row residue.
    def visit(e, deficit, paths):
        if deficit < 0:
            return False
        if e > last:
            return True
        capacity = sum((2 if (e-j) % 2 else 1) * b for j, b, x in paths)
        capacity += 4 if e % 2 else 8
        if deficit > capacity:
            return False
        choices = []
        for i, (j, b, x) in enumerate(paths):
            if (e-j) % 2:
                y = ((x << (e-j)) - 1) % MODULUS
                if allowed(y):
                    choices.append((i, b, y))
        can_start = e % 2 == 0 and gcd(p + e, PERIOD) == 1

        def extend(i, left, updated):
            if left < 0 and not (e == gap - 1 and left == -1):
                return False
            if i == len(choices):
                extra = 3 if e == gap - 1 else 0
                if can_start:
                    leaf = (pow(2, p + e, MODULUS) - 1) % MODULUS
                    if visit(e + 1, 2 * (left - 3) + extra, updated + [(e, 3, leaf)]):
                        return True
                return visit(e + 1, 2 * left + extra, updated)
            index, b, y = choices[i]
            advanced = updated.copy()
            advanced[index] = (e, b, y)
            return extend(i + 1, left - b, advanced) or extend(i + 1, left, updated)

        return extend(0, deficit, paths)

    leaf = (pow(2, p + 2, MODULUS) - 1) % MODULUS
    if p % 12 == 5:
        x = (3 * pow(2, p - 1, MODULUS) - 1) % MODULUS
        y = (16*x - 1) % MODULUS
        return allowed(x) and allowed(y) and visit(4, 2, [(3, 1, y), (2, 3, leaf)])
    x = (3 * pow(2, p, MODULUS) - 1) % MODULUS
    y = (4*x - 1) % MODULUS
    z = (2*y - 1) % MODULUS
    u = (2*leaf - 1) % MODULUS
    v = (2*u - 1) % MODULUS
    return all(map(allowed, (x, y, z, u, v))) and visit(5, 10, [(3, 1, z), (4, 3, v)])


def candidates():
    return [p for p in range(5, PERIOD, 6)
            if gcd(p * (p + 2), PERIOD) == 1 and (p % 12 == 11 or p % 60 == 17)]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert pow(2, PERIOD, MODULUS // 8) == 1
    initial = candidates()
    assert len(initial) == 1080
    for gap in range(6, 24, 2):
        residues = [p for p in initial if gap > LAST or gcd(p + gap, PERIOD) == 1]
        survivors = [p for p in residues if possible(p, gap)]
        print(gap, len(survivors), survivors[:20])
        if gap >= 8:
            assert not survivors
