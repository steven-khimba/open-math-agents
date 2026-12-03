"""Replay signed rational separation and first-step overshoot on supplier cuts."""

from fractions import Fraction
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def shift(p, core):
    remaining = p + 1
    dyadic = (remaining & -remaining).bit_length() - 1
    remaining >>= dyadic
    charge = 0
    while remaining % core == 0:
        charge += 1
        remaining //= core
    children = []
    d = 3
    while d*d <= remaining:
        while remaining % d == 0:
            children.append(d)
            remaining //= d
        d += 2
    if remaining > 1:
        children.append(remaining)
    return dyadic, charge, tuple(children)


def support(roots, core):
    seen = set()
    waiting = list(roots)
    while waiting:
        p = waiting.pop()
        if p in seen or p == core:
            return None
        seen.add(p)
        waiting.extend(shift(p, core)[2])
    return sorted(seen)


def check_cut_sequence(vertices, core):
    targets = sorted({Fraction(core**j, 2**k) for j in range(1, 13)
                      for k in range(1, 32) if 1 < Fraction(core**j, 2**k) <= 2})
    gain = Fraction(1)
    span = charge = separations = crossings = 0
    terminals = set()
    for p in vertices:
        b, j, children = shift(p, core)
        previous = gain
        previous_span = span
        previous_charge = charge
        before_product = prod(terminals)
        assert set(children) <= terminals
        terminals.difference_update(children)
        untouched = prod(terminals)
        terminals.add(p)
        gain *= Fraction(p+1, p)
        span += b
        charge += j
        assert gain == Fraction(2**span * core**charge, prod(terminals))
        marked = {p, min(terminals)}
        grid = prod(v for v in terminals if v not in marked)
        grid *= prod((v+1) >> shift(v, core)[0] for v in marked)
        rounded = gain * prod(Fraction(v, v+1) for v in marked)
        assert grid % rounded.denominator == 0
        for target in targets:
            assert rounded != target
            assert abs(target-rounded) >= Fraction(1, target.denominator * grid)
            separations += 1
            if previous < target < gain:
                a = target.numerator
                old_defect = a * before_product - target.denominator * 2**previous_span * core**previous_charge
                new_defect = a * prod(terminals) - target.denominator * 2**span * core**charge
                assert 0 < old_defect and new_defect < 0
                assert new_defect == 2**b * core**j * old_defect - a * untouched
                assert (-new_defect - a * untouched) % 2**b == 0
                if a * untouched < 2**b:
                    assert p * (gain-target) >= target
                crossings += 1
    return separations, crossings


def main():
    checked = crossings = 0
    for core in (3, 5, 7):
        for p in range(11, 1300, 2):
            if not prime(p):
                continue
            vertices = support((p,), core)
            if vertices is None:
                continue
            counts = check_cut_sequence(vertices, core)
            checked += counts[0]
            crossings += counts[1]
    print(f"{checked} signed separation checks and {crossings} exact overshoot checks")


if __name__ == "__main__":
    main()
