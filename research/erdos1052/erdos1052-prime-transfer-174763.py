"""Exclude the residual after the binary closure (a,q)=(19,174763)."""

from fractions import Fraction
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor, twos, bound = (binary[key] for key in ('factor_counts', 'twos', 'upper_abundance'))
    q = 174763
    width = q.bit_length()
    target = Fraction(1 << width, q)
    assert binary['binary_group'](19, q, set()) == {3}

    simple = set()
    repeated = {q: 2}
    saturated = {3}

    def forbid_simple(p):
        return p % 3 != 1 or any((p + 1) % r == 0 for r in saturated)

    def require_simple(p):
        assert factor(p) == {p: 1} and not forbid_simple(p)
        assert bound(width, repeated, simple, {3, p}, forbid_simple) < target
        assert bound(width, repeated | {p: 2}, simple, {3}, forbid_simple) < target
        simple.add(p)

    # The initial binary forest has supplied 3. Force the smallest
    # simple vertices, accounting for all repeat possibilities in
    # the abundance overestimate.
    for p in (7, 13, 19, 37):
        require_simple(p)
    assert factor(13 + 1) == {2: 1, 7: 1}
    assert factor(19 + 1) == {2: 2, 5: 1}
    assert factor(37 + 1) == {2: 1, 19: 1}
    saturated.update((7, 19))
    assert 5 % 3 == 2
    repeated[5] = 2
    for p in (43, 61):
        require_simple(p)
    assert factor(43 + 1) == {2: 2, 11: 1}
    assert factor(61 + 1) == {2: 1, 31: 1}
    assert 11 % 3 == 2
    repeated[11] = 2
    # A simple 31 would consume five dyadic units. Both 5 and 11
    # have even exponents, and raising either to four is too costly
    # in abundance once the 31 component is known to repeat.
    assert bound(width, repeated, simple | {31}, {3}, forbid_simple) < target
    repeated[31] = 2
    for p in (5, 11):
        assert bound(width, repeated | {p: 4}, simple, {3}, forbid_simple) < target
    assert factor(5**2 + 1) == {2: 1, 13: 1}
    assert factor(11**2 + 1) == {2: 1, 61: 1}
    saturated.update((13, 61))
    assert (31**2 + 1) % 13 == (31**3 + 1) % 7 == 0
    repeated[31] = 4
    require_simple(73)
    assert factor(73 + 1) == {2: 1, 37: 1}
    saturated.add(37)

    def abundance(value):
        return Fraction(value + 1, value)

    fixed_values = simple | {5**2, 11**2}
    remaining = target / prod(map(abundance, fixed_values))
    remaining_cost = width - sum(twos(w + 1) for w in fixed_values)
    assert remaining == Fraction(5_524_640, 5_417_653) and remaining_cost == 5
    mandatory_upper = abundance(q**2) * abundance(31**4)
    occupied = simple | set(repeated)

    def first_free(value, budget, last):
        # q and 31 occupy separate slots. If there are m<=budget
        # free components, each is no smaller than the first one x.
        # Thus their abundance is at most (1+1/x)^m.
        assert value > mandatory_upper
        low = max(last + 2, ceil(1 / (value - 1)))
        high = int(budget * value / (value - mandatory_upper))
        candidates = []
        for w in range(low + (1 - low) % 6, high + 1, 6):
            if gcd(w + 1, prod(saturated)) != 1 or twos(w + 1) > budget:
                continue
            bases = factor(w)
            if len(bases) == 1 and not bases.keys() & occupied:
                candidates.append(w)
        return low, high, candidates

    assert first_free(remaining, 3, 1) == (51, 154, [67, 109])
    assert factor(67 + 1) == {2: 2, 17: 1} and 17 % 3 == 2
    assert remaining / abundance(67) > mandatory_upper * abundance(17**2)
    assert factor(109 + 1) == {2: 1, 5: 1, 11: 1}
    saturated.update((5, 11))
    after_109 = remaining / abundance(109)
    assert first_free(after_109, 2, 109) == (111, 192, [157, 163])
    assert factor(157 + 1) == {2: 1, 79: 1} and 79 < 157
    assert after_109 / abundance(157) > mandatory_upper * abundance(79**2)
    assert factor(163 + 1) == {2: 2, 41: 1}
    assert 41 not in occupied and remaining_cost - twos(109 + 1) - twos(163 + 1) == 2
    print('The (a,q)=(19,174763) residual is excluded by two finite abundance bands.')


if __name__ == '__main__':
    verify()
