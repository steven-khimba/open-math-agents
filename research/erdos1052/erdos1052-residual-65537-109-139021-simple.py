"""Close the 139021 branch after checking the high-phase optional pair."""

from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).parent
    bounds = run_path(str(directory / 'erdos1052-residual-65537-109-139021.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    repeat = run_path(str(directory / 'erdos1052-residual-65537-109-first-repeat.py'))
    factor = binary['factor_counts']
    floors, huge = bounds['verify']()
    prefix = bounds['PREFIX']
    q = 65537

    def abundance(value):
        return Fraction(value + 1, value)

    assert prefix == (3, 5, 7, 13, 109, 157, 139021)
    assert floors == {q: 128, 11: 16, 79: 12, 5347: 8} and huge == q**60
    spent = (3, 5, 7, 13)
    available = set(prefix) - set(spent)
    known = set(prefix) | floors.keys()
    assert available == {109, 157, 139021}
    assert known == {3, 5, 7, 11, 13, 79, 109, 157, 5347, 65537, 139021}

    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    maximum = abundance(huge) * prod(abundance(p**e) for p, e in floors.items())
    low, high = ceil(1 / (target - 1)), floor(2 * target / (target - maximum))
    assert target == Fraction(304520495744, 304520488591)
    assert (low, high) == (42_572_416, 85_144_833)
    assert abundance(low) < target and high < min(huge, 10_000**2)
    assert maximum < 1 + Fraction(3, 10**17)

    tried, fits = repeat['check_repeated_first'](target, floors, huge, available, spent=spent)
    assert (tried, fits) == (129, 59)

    source = directory / 'erdos1052-residual-65537-109-simple-candidates.cpp'
    with TemporaryDirectory(prefix='erdos1052-stalled-139021-') as temporary:
        executable = Path(temporary) / 'enumerate'
        run(['c++', '-O3', '-std=c++20', '-DERDOS1052_RESIDUAL_139021',
             str(source), '-o', str(executable)], check=True)
        result = run([str(executable)], check=True, capture_output=True, text=True)
    assert result.stderr.splitlines() == [
        'smooth 1348',
        'nprime 339401 nzero 2 nsupport 108926 nfinite 894 nwide 0 nopen 0',
    ]
    assert result.stdout.splitlines() == ['no-extra 43652593', 'no-extra 77900161']

    def allowed(value):
        return value % 12 == 1 and gcd(value * (value + 1), 455) == 1

    support = sorted([(p, None) for p in floors] + [(p, 1) for p in available])
    zero_new = {
        w for w in shared['smooth_choices'](support, low, high, 1)
        if allowed(w) and factor(w) == {w: 1}
    }
    assert zero_new == {43_652_593, 77_900_161}
    survivors = {}
    for first in sorted(zero_new):
        relative = target / abundance(first)
        middle_low = max(first + 2, ceil(1 / (relative - 1)))
        middle_high = floor(1 / (relative / maximum - 1))
        survivors[first] = tuple(
            w for w in range(middle_low, middle_high + 1) if allowed(w) and w % 8 != first % 8
        )
    assert survivors == {43_652_593: (1_720_454_773, 1_720_454_797), 77_900_161: ()}
    assert factor(1_720_454_797) == {61: 1, 1319: 1, 21383: 1}
    assert factor(1_720_454_773) == {1_720_454_773: 1}
    assert factor(1_720_454_773 + 1).keys() - known - {43_652_593, 2} == {17, 50_601_611}
    # The prime candidate requires two new bases with only the huge
    # slot left. The other candidate is not a prime power.
    print(f'{prefix}: excluded after checking 129 repeated and 339,401 simple first atoms.')


if __name__ == '__main__':
    verify()
