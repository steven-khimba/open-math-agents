"""Residue search for the two small unlifted mixed-index gaps.

This is the offset search from check_mixed_offsets.py with 47, 53 and the
closed-tree base 131 added to the unavailable bases.  The two six-payment
groups outside the mixed group meet {17, 47} and {17, 53}; disjointness puts
17, 47 and 53 outside the mixed group.
"""
from math import gcd, lcm, prod


FORBIDDEN = (5, 7, 11, 13, 17, 23, 31, 47, 53, 127, 131)
ORDERS = (4, 3, 10, 12, 8, 11, 5, 23, 52, 7, 130, 18)
PERIOD = lcm(*ORDERS)
MODULUS = prod(FORBIDDEN) * 19 * 8
LAST = 40


def allowed(x):
    if any(x % r == 0 for r in FORBIDDEN):
        return False
    # A power of 19 could only have even exponent, since 19+1 pays 5.
    return x % 19 != 0 or (x % 8 == 1 and x % 5 == 1)


def _choices(e, paths):
    choices = []
    for i, (j, weight, row) in enumerate(paths):
        if (e - j) % 2:
            successor = ((row << (e - j)) - 1) % MODULUS
            if allowed(successor):
                choices.append((i, weight, successor))
    return choices


def possible_six(p, last=LAST):
    """Return whether the h=6 offset constraints survive through ``last``."""
    gap = 6

    def visit(e, deficit, paths):
        if deficit < 0:
            return False
        if e > last:
            return True
        capacity = sum((2 if (e-j) % 2 else 1) * b
                       for j, b, row in paths)
        # A leaf starting now can contribute its own weight and one more
        # weight from its unary tail.  Sum this over all future even starts.
        capacity += 4 if e % 2 else 8
        if deficit > capacity:
            return False
        choices = _choices(e, paths)
        can_start = e % 2 == 0 and gcd(p + e, PERIOD) == 1

        def extend(i, left, updated):
            # Before offset six the omitted 2^-6 term is still fractional.
            if left < 0 and not (e == gap - 1 and left == -1):
                return False
            if i == len(choices):
                extra = 3 if e == gap - 1 else 0
                if can_start:
                    leaf = (pow(2, p + e, MODULUS) - 1) % MODULUS
                    if visit(e + 1, 2 * (left - 3) + extra,
                             updated + [(e, 3, leaf)]):
                        return True
                return visit(e + 1, 2 * left + extra, updated)
            index, weight, successor = choices[i]
            advanced = updated.copy()
            advanced[index] = (e, weight, successor)
            return (extend(i + 1, left - weight, advanced)
                    or extend(i + 1, left, updated))

        return extend(0, deficit, paths)

    leaf = (pow(2, p + 2, MODULUS) - 1) % MODULUS
    if p % 12 == 5:
        charged = (3 * pow(2, p - 1, MODULUS) - 1) % MODULUS
        parent = (16 * charged - 1) % MODULUS
        return (allowed(charged) and allowed(parent)
                and visit(4, 2, [(3, 1, parent), (2, 3, leaf)]))
    charged = (3 * pow(2, p, MODULUS) - 1) % MODULUS
    parent = (4 * charged - 1) % MODULUS
    grandparent = (2 * parent - 1) % MODULUS
    m_parent = (2 * leaf - 1) % MODULUS
    m_grandparent = (2 * m_parent - 1) % MODULUS
    rows = (charged, parent, grandparent, m_parent, m_grandparent)
    return (all(map(allowed, rows))
            and visit(5, 10, [(3, 1, grandparent),
                              (4, 3, m_grandparent)]))


def possible_two(p, last=LAST):
    """Return whether the h=2 offset constraints survive through ``last``."""

    def visit(e, deficit, paths):
        # Here the target 5/4 has already been inserted.  Equality is excluded
        # by alpha < 5/4, so a nonpositive integral deficit is impossible.
        if deficit <= 0:
            return False
        if e > last:
            return True
        capacity = sum((2 if (e-j) % 2 else 1) * b
                       for j, b, row in paths)
        capacity += 4 if e % 2 else 8
        if deficit > capacity:
            return False
        choices = _choices(e, paths)
        can_start = e % 2 == 0 and gcd(p + e, PERIOD) == 1

        def extend(i, left, updated):
            if left <= 0:
                return False
            if i == len(choices):
                if can_start:
                    leaf = (pow(2, p + e, MODULUS) - 1) % MODULUS
                    if visit(e + 1, 2 * (left - 3),
                             updated + [(e, 3, leaf)]):
                        return True
                return visit(e + 1, 2 * left, updated)
            index, weight, successor = choices[i]
            advanced = updated.copy()
            advanced[index] = (e, weight, successor)
            return (extend(i + 1, left - weight, advanced)
                    or extend(i + 1, left, updated))

        return extend(0, deficit, paths)

    charged = (3 * pow(2, p - 1, MODULUS) - 1) % MODULUS
    leaf = (pow(2, p + 2, MODULUS) - 1) % MODULUS
    # The first charged-path cost is even.  Costs at least six leave less
    # than the lower bound.  Cost four is additionally possible when
    # p == 5 (mod 12); for p == 11 (mod 12) its parent is divisible by 5.
    parent_two = (4 * charged - 1) % MODULUS
    with_two = (all(map(allowed, (charged, parent_two, leaf)))
                and visit(3, 4, [(1, 1, parent_two), (2, 3, leaf)]))
    parent_four = (16 * charged - 1) % MODULUS
    with_four = (p % 12 == 5
                 and all(map(allowed, (charged, parent_four, leaf)))
                 and visit(3, 7, [(3, 1, parent_four), (2, 3, leaf)]))
    return with_two or with_four


def candidates(gap):
    return [p for p in range(5, PERIOD, 6)
            if gcd(p * (p + 2) * (p + gap), PERIOD) == 1]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert PERIOD == 8288280
    assert pow(2, PERIOD, MODULUS // 8) == 1
    for gap, test in ((2, possible_two), (6, possible_six)):
        initial = candidates(gap)
        survivors = [p for p in initial if test(p)]
        print(gap, len(initial), len(survivors), survivors[:20])
    # These are the Mersenne exponents m below the published GIMPS milestone
    # for which p=m-2 is prime, as checked in check_mixed_parents.py.
    known_p = (59, 1277, 4421, 110501, 132047, 20996009,
               24036581, 74207279)
    assert not any(possible_two(p % PERIOD) for p in known_p)
    assert not any(possible_six(p % PERIOD) for p in known_p)
    print("known Mersenne candidates excluded", len(known_p))
