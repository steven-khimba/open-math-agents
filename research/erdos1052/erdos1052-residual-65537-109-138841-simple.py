"""Exclude the simple-first continuation after 109,157,138841."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    bounds = run_path(str(directory / 'erdos1052-residual-65537-109-138841.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    floors, huge = bounds['verify']()
    prefix = bounds['PREFIX']
    factor = binary['factor_counts']
    abundance = bounds['abundance']
    q = 65537

    assert prefix == (3, 5, 7, 13, 109, 157, 138841)
    assert floors == {q: 128, 11: 16, 79: 16, 6311: 16} and huge == q**40
    incoming = Counter({q: 1})
    for value in prefix:
        assert factor(value) == {value: 1}
        incoming.update(factor(value + 1))
    saturated = {p for p in prefix if incoming[p]}
    assert saturated == {3, 5, 7} and all(incoming[p] == 1 for p in saturated)
    available = set(prefix) - saturated
    assert available == {13, 109, 157, 138841}
    assert set(prefix) | floors.keys() == {3, 5, 7, 11, 13, 79, 109, 157, 6311, 65537, 138841}

    target = Fraction(131072, q) / prod(map(abundance, prefix))
    maximum = abundance(huge) * prod(abundance(p**e) for p, e in floors.items())
    low, high = ceil(1 / (target - 1)), floor(2 * target / (target - maximum))
    assert target == Fraction(3953640758912, 3953640702913)
    assert (low, high) == (70_601_988, 141_203_977)
    assert abundance(low) < target and high < min(huge, 12_000**2)
    assert maximum < 1 + Fraction(3, 10**17)

    # The shared enumerator treats the middle prime power either as a
    # base named by the first successor or by its smooth successor
    # when only the huge receiver is named by the first. Its abundance
    # arithmetic overestimates the middle bound.
    source = directory / 'erdos1052-residual-65537-109-simple-candidates.cpp'
    with TemporaryDirectory(prefix='erdos1052-stalled-138841-') as temporary:
        executable = Path(temporary) / 'enumerate'
        run(['c++', '-O3', '-std=c++20', '-DERDOS1052_RESIDUAL_138841',
             str(source), '-o', str(executable)], check=True)
        result = run([str(executable)], check=True, capture_output=True, text=True)
    assert result.stderr.splitlines() == [
        'smooth 2394',
        'nprime 597624 nzero 1 nsupport 187134 nfinite 1423 nwide 0 nopen 0',
    ]
    assert result.stdout.splitlines() == ['no-extra 77900161']

    support = sorted([(p, None) for p in floors] + [(p, 1) for p in available])
    zero_new = {
        w for w in shared['smooth_choices'](support, low, high, 1)
        if w % 12 == 1 and gcd(w * (w + 1), 35) == 1 and factor(w) == {w: 1}
    }
    assert zero_new == {77_900_161}
    first, = zero_new
    relative = target / abundance(first)
    second_low = max(first + 2, ceil(1 / (relative - 1)))
    second_high = floor(1 / (relative / maximum - 1))
    assert (second_low, second_high) == (753_600_382, 753_600_394)
    admissible_residues = tuple(range(second_low + (1 - second_low) % 12, second_high + 1, 12))
    assert admissible_residues == (753_600_385,) and admissible_residues[0] % 5 == 0
    print(f'{prefix}: excluded after checking 597,624 first-simple candidates.')


if __name__ == '__main__':
    verify()
