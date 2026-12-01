"""Certify dyadic-cost bounds in the direct transfer-65537 continuations."""

from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 65537
PREFIX = (3, 5, 7, 13)


def abundance(value):
    return Fraction(value + 1, value)


def ordered_pair_exists(lower, upper, low, first_class, second_class):
    """Relax prime powers to ordered integers in the two residue classes."""
    first_residue, first_modulus = first_class
    second_residue, second_modulus = second_class
    start = max(low, ceil(1 / (upper - 1)))
    # Alpha(first)^2 bounds both factors. Its reciprocal deficit is < 2/first.
    end = floor(2 * lower / (lower - 1))
    for first in range(start + (first_residue - start) % first_modulus, end + 1, first_modulus):
        if (first + 1) % 7 == 0:
            continue
        second_upper = upper / abundance(first)
        if second_upper <= 1:
            continue
        second = max(first + 1, ceil(1 / (second_upper - 1)))
        second += (second_residue - second) % second_modulus
        if abundance(second) >= lower / abundance(first):
            return True
    return False


def verify_pair_bands(target, classes, q_value, recipient):
    low = ceil(1 / (target - 1))
    for exponent in range(2, 9):
        # All exponents beyond the checked singleton powers have lower
        # abundance than 37^8. Their joint lower bound is one.
        mass_upper = abundance(37**exponent)
        mass_lower = mass_upper if exponent < 8 else 1
        lower = target / (mass_upper * abundance(q_value) * abundance(recipient))
        upper = target / mass_lower
        assert upper > lower > 1
        for first, second in (classes, classes[::-1]):
            assert not ordered_pair_exists(lower, upper, low, first, second)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    factor, twos, phase_at = binary['factor_counts'], binary['twos'], caps['transfer_phase']
    q = TRANSFER
    assert q % 3 == 2 and q % 4 == 1
    assert tuple(twos(w + 1) for w in PREFIX) == (2, 1, 3, 1)
    assert factor(5 + 1) == {2: 1, 3: 1} and factor(13 + 1) == {2: 1, 7: 1}
    phase_one = (8681, 49477)
    assert factor(q**2 + 1) == {2: 1, 5: 1, 8681: 1, 49477: 1}
    targets = {}
    for fifth, required, odd_factors in ((73, 37, {37: 1}), (109, 11, {5: 1, 11: 1})):
        prefix = (*PREFIX, fifth)
        assert factor(fifth + 1) == {2: 1, **odd_factors}
        known = {*prefix, required}
        assert required < fifth and twos(required + 1) <= 2
        assert not set(phase_one) & known
        assert all(phase_at(p) in (None, 0, 1) for p in known)
        target = targets[fifth] = Fraction(1 << 17, q) / prod(map(abundance, prefix))
        assert target.numerator % 3 == -target.denominator % 3 != 0
        assert 17 - sum(twos(w + 1) for w in prefix) == 9

    # The simple 3 is full, so every future value is 1 mod 3 and the
    # future count is odd. The compulsory q exponent is even. At least
    # one new prime must receive its odd cyclotomic factor, and every
    # such prime is 1 mod 4. A cost >=6 atom is at a different base
    # from q, the other forced base, and the new q recipient. The only
    # possible budget is cost 6 with those three other components of
    # cost one, which gives the forbidden even count four.
    print(f'{PREFIX}: after fifth 73 or 109, every later component costs at most five.')

    # After 73 both compulsory repeats have cost one. When a cost-five
    # atom is present, the odd future count must be five with every
    # other atom of cost one. At most two new q recipients fit.
    target = targets[73]
    low = ceil(1 / (target - 1))
    assert low == 531
    known = {*PREFIX, 73, 37, q}
    large = fermat['verify_phase_two_factor'](factor)
    assert (8681 % 3, 17 % 3, large % 3) == (2, 2, 2) and 17**2 < low
    assert not {17, large} & known
    for phase, roots in ((3, (257, 311537, 70569649)), (6, (641, 2689, 21377))):
        assert len(set(roots)) == 3 and not set(roots) & known
        assert all(factor(r) == {r: 1} and pow(q, 1 << phase, r) == r - 1 for r in roots)
    phase_four = (4365089, 58689313)
    assert all(factor(r) == {r: 1} and r not in known for r in phase_four)
    leftover, remainder = divmod(q**16 + 1, 2 * prod(phase_four))
    assert not remainder and leftover > 1 and gcd(leftover, 2 * prod(phase_four) * prod(known)) == 1

    for q_floor, recipients in ((q**2, (8681**2, 49477)), (q**4, (17**4, large**2))):
        cap = prod(map(abundance, (q_floor, 37**2, *recipients)))
        assert target > cap
        high = floor(1 / (target / cap - 1))
        assert tuple(w for w in range(low, high + 1) if w % 192 == 31) == (607, 799)
    assert factor(799) == {17: 1, 47: 1}
    assert factor(607 + 1) == {2: 5, 19: 1}
    assert 19 not in known | set(phase_one) | {17, large} and 607 % 19

    # At high phase one of the at most two recipients exceeds q^15.
    # The last two values would have costs five and one respectively.
    assert (q**32 + 1) // 2 > (q**15)**2
    verify_pair_bands(target, ((31, 192), (1, 12)), q**32, q**15)

    # With a cost-four component, the odd count is again five. The
    # final two values must have costs four and two, so the sole
    # eligible optional q receiver carries the entire odd factor.
    # The same single-recipient argument applies to two cost-three atoms.
    assert (q**32 + 1) // 2 > q**31
    verify_pair_bands(target, ((79, 96), (19, 24)), q**32, q**31)
    verify_pair_bands(target, ((7, 48), (7, 48)), q**32, q**31)

    # Three compulsory cost-one components forbid a three-atom
    # completion. Five atoms and total cost nine would require either
    # cost 4 or 5, the two cost-three atoms just excluded, or more
    # than two non-unit costs. Thus the odd count is seven or nine.
    print(f'{(*PREFIX, 73)}: seven or nine future components, each of cost at most three.')


if __name__ == '__main__':
    verify()
