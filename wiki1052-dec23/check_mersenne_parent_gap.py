"""Prefix tests on the q scale after removing the Mersenne leaf 2^p−1."""
from fractions import Fraction
from math import gcd
from check_mixed_offsets import allowed, MODULUS, PERIOD


def possible(p, q, d, last=18):
    """d=2p-q is odd. Start a path at an offset e from q, not p."""
    m = (pow(2, p + PERIOD, MODULUS) - 1) % MODULUS
    h = (q - p) % PERIOD
    z = m * pow(2, h + PERIOD, MODULUS) % MODULUS
    # A path is (offset, weight, current residue, next cost parity).
    def visit(e, rem, paths, charge, parent):
        if rem <= 0:
            return False
        if e > last:
            return True
        cap = sum((2 if (e-j) % 2 == parity else 1) * b
                  for j, b, x, parity in paths)
        cap += 8 if e % 2 == 0 else 4
        if parent:
            cap += 6 if e % 2 == 1 else 3
        if charge:
            cap += 2
        if rem > cap:
            return False

        def extend(i, updated, left, c, f):
            if left <= 0:
                return False
            if i == len(paths):
                if f:
                    if e % 2:
                        x = ((z << e) - 1) % MODULUS
                        if allowed(x) and extend(i, updated + [(e, 3, x, 1)], left-3, c, False):
                            return True
                    if c:
                        x = (3*(z << e) - 1) % MODULUS
                        if allowed(x) and extend(i, updated + [(e, 1, x, 0)], left-1, False, False):
                            return True
                if c:
                    x = (3 * pow(2, q + PERIOD + e, MODULUS) - 1) % MODULUS
                    if allowed(x) and visit(e+1, 2*(left-1), updated+[(e, 1, x, 0)], False, f):
                        return True
                if e >= 2 and e % 2 == 0 and gcd(q + e, PERIOD) == 1:
                    x = (pow(2, q + PERIOD + e, MODULUS) - 1) % MODULUS
                    if visit(e+1, 2*(left-3), updated+[(e, 3, x, 1)], c, f):
                        return True
                return visit(e+1, 2*left, updated, c, f)
            j, b, x, parity = paths[i]
            if (e-j) % 2 == parity:
                y = ((x << (e-j)) - 1) % MODULUS
                if allowed(y) and extend(i+1, updated+[(e, b, y, 1)], left-b, c, f):
                    return True
            if c:
                y = (3*(x << (e-j)) - 1) % MODULUS
                if allowed(y) and extend(i+1, updated+[(e, 1, y, 0)], left-1, False, f):
                    return True
            return extend(i+1, updated+[paths[i]], left, c, f)

        return extend(0, [], rem, charge, parent)

    full = 3 - Fraction(3, 2**d)
    if d >= 3:
        x = (3 * pow(2, q + PERIOD - 1, MODULUS) - 1) % MODULUS
        if allowed(x) and visit(0, full-2, [(-1, 1, x, 0)], False, True):
            return True
        x = (3 * m * pow(2, h + PERIOD - 1, MODULUS) - 1) % MODULUS
        if allowed(x) and visit(0, full-2, [(-1, 1, x, 0)], False, False):
            return True
    return visit(0, full, [], True, True)


def candidates(d):
    return [p for p in range(1, PERIOD, 2) if gcd(p * (2*p-d), PERIOD) == 1]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    residues = candidates(1)
    assert len(residues) == 1620
    survivors = [p for p in residues if possible(p, (2*p-1) % PERIOD, 1)]
    assert not survivors
    print("All 1,620 classes excluded for q = 2p - 1.")
