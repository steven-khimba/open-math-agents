"""Exclude the fixed 139753, 16349197 prefix in the transfer-65537 branch."""

from fractions import Fraction
from math import ceil, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109, 157, 139753, 16349197)
TRANSFER = 65537


def abundance(value):
    return Fraction(value + 1, value)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    factor, twos = binary['factor_counts'], binary['twos']
    supplied = {TRANSFER: 1}
    for value in PREFIX:
        assert factor(value) == {value: 1}
        for p, exponent in factor(value + 1).items():
            if p != 2:
                supplied[p] = supplied.get(p, 0) + exponent
    assert all(supplied.get(p, 0) <= 1 for p in PREFIX)
    saturated = {p for p in PREFIX if supplied.get(p, 0) == 1}
    assert {3, 5, 7} <= saturated
    forced = supplied.keys() - set(PREFIX)
    assert forced == {TRANSFER, 11, 79, 69877, 8174599}
    assert 17 - sum(twos(value + 1) for value in PREFIX) == 6

    target = Fraction(1 << 17, TRANSFER) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    assert low == 2_233_472_153_790 > max(forced | set(PREFIX))

    # The saturated bases 3 and 5 force the transfer exponent to be divisible
    # by four. Its odd cyclotomic factor lies entirely on new bases, and the
    # five compulsory bases leave only one slot for that entire factor.
    known = forced | set(PREFIX)
    transfer_phase = caps['transfer_phase']
    assert (TRANSFER % 3, TRANSFER % 5, TRANSFER**2 % 5) == (2, 2, 4)
    assert all(transfer_phase(p) in (None, 0, 1) for p in known - {TRANSFER})
    optional = (TRANSFER**4 + 1) // 2
    floors = [TRANSFER**4, optional]

    # Each first possible power would require two additional distinct bases.
    for p, first, witnesses, raised in (
        (11, 12, (7321, 10657), 14),
        (79, 8, (17, 97), 10),
        (69877, 4, (89, 761), 5),
        (8174599, 2, (17, 61), 4),
    ):
        assert all(p**e < low or any((p**e + 1) % r == 0 for r in saturated)
                   for e in range(1, first))
        assert len(set(witnesses)) == 2 and not set(witnesses) & known
        assert all(factor(r) == {r: 1} and (p**first + 1) % r == 0 for r in witnesses)
        assert all(any((p**e + 1) % r == 0 for r in saturated)
                   for e in range(first + 1, raised))
        floors.append(p**raised)
    assert len(floors) == 6 and prod(map(abundance, floors)) < target
    print(f'{PREFIX}: excluded by exponent floors and the single optional base.')


if __name__ == '__main__':
    verify()
