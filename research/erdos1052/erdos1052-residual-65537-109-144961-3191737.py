"""Exclude the fixed 144961, 3191737 prefix in the transfer-65537 branch."""

from fractions import Fraction
from math import ceil, floor, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109, 157, 144961, 3191737)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    phase_five = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-q5.py'))
    phase_five['verify']()
    factor, twos, phase_at = binary['factor_counts'], binary['twos'], caps['transfer_phase']
    q, abundance = caps['TRANSFER'], caps['abundance']
    assert all(factor(w) == {w: 1} for w in PREFIX)
    supplied = {q: 1}
    for value in PREFIX:
        for p, exponent in factor(value + 1).items():
            if p != 2:
                supplied[p] = supplied.get(p, 0) + exponent
    assert all(supplied.get(p, 0) <= 1 for p in PREFIX)
    assert supplied[7] == 1
    required = supplied.keys() - set(PREFIX)
    assert required == {q, 11, 79, 72481}
    assert 17 - sum(twos(w + 1) for w in PREFIX) == 6
    target = Fraction(1 << 17, q) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    assert low == 202_878_926 > 72481

    # The first possible exponent at 72481 would consume three outside
    # slots. Its cube is also impossible because 7 is already supplied.
    known = supplied.keys() | set(PREFIX)
    witnesses = (53, 97, 510941)
    assert len(set(witnesses)) == 3 and not set(witnesses) & known
    assert all(factor(p) == {p: 1} and (72481**2 + 1) % p == 0 for p in witnesses)
    assert (72481**3 + 1) % 7 == 0

    # Both slots available to the cyclotomic factor at 65537 are new.
    # Its odd divisor at every remaining phase exceeds (q^63)^2.
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})
    heavy = q**63
    assert (q**128 + 1) // 2 > heavy**2
    cap = prod(map(abundance, (q**128, 11**26, 79**42, 72481**4, heavy)))
    assert target > cap
    assert floor(1 / (target / cap - 1)) == low - 1
    print(f'{PREFIX}: excluded by exponent floors and the two optional slots.')


if __name__ == '__main__':
    verify()
