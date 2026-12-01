"""Exclude the simple-first continuation after 109,157,138577."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    bounds = run_path(str(directory / 'erdos1052-residual-65537-109-first-repeat.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    local = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    floors, huge = bounds['verify_first_optional_simple']()
    transfer = local['TRANSFER']
    prefix = local['NARROW_PREFIX']
    factor = binary['factor_counts']
    abundance = local['abundance']

    assert prefix == (3, 5, 7, 13, 109, 157, 138577)
    assert floors == {transfer: 128, 11: 18, 79: 14, 6299: 16}
    assert transfer == 65537 and huge == transfer**40
    incoming = Counter({transfer: 1})
    for value in prefix:
        assert factor(value) == {value: 1}
        incoming.update(factor(value + 1))
    saturated = {p for p in prefix if incoming[p]}
    assert saturated == {3, 5, 7} and all(incoming[p] == 1 for p in saturated)
    available = set(prefix) - saturated
    assert available == {13, 109, 157, 138577}
    assert set(prefix) | floors.keys() == {3, 5, 7, 11, 13, 79, 109, 157, 6299, 65537, 138577}

    target = Fraction(131072, transfer) / prod(map(abundance, prefix))
    maximum = abundance(huge) * prod(abundance(p**e) for p, e in floors.items())
    low, high = ceil(1 / (target - 1)), floor(2 * target / (target - maximum))
    assert target == Fraction(3946123086464, 3946123084717)
    assert (low, high) == (2_258_799_706, 4_517_599_413)
    assert Fraction(low + 1, low) < target and high < huge
    assert high < 68_000**2 and isqrt(high) < 68_000
    assert maximum < 1 + Fraction(2, 10**19)

    # The first prime's half-successor has either zero, one or two
    # new bases. With any named base, either the middle's base is
    # named and its powers can be enumerated, or the only named
    # base is the huge recipient and the middle successor is smooth.
    # The C++ replay uses the conservative 1+2/10^19 abundance cap,
    # rounds its reciprocal upward, and emits all unexcluded pairs.
    source = directory / 'erdos1052-residual-65537-109-simple-candidates.cpp'
    with TemporaryDirectory(prefix='erdos1052-stalled-109-') as temporary:
        executable = Path(temporary) / 'enumerate'
        run(['c++', '-O3', '-std=c++20', str(source), '-o', str(executable)], check=True)
        result = run([str(executable)], check=True, capture_output=True, text=True)
    assert result.stderr.splitlines() == [
        'smooth 2394',
        'nprime 16100243 nzero 1 nsupport 4205197 nfinite 31968 nwide 0 nopen 0',
    ]
    assert result.stdout.splitlines() == ['no-extra 4253162341']

    support = sorted([(p, None) for p in floors] + [(p, 1) for p in available])
    zero_new = {
        w for w in shared['smooth_choices'](support, low, high, 1)
        if w % 12 == 1 and gcd(w * (w + 1), 35) == 1 and factor(w) == {w: 1}
    }
    assert zero_new == {4_253_162_341}
    first, = zero_new
    relative = target / abundance(first)
    second_low = max(first + 2, ceil(1 / (relative - 1)))
    second_high = floor(1 / (relative / maximum - 1))
    assert (second_low, second_high) == (4_817_098_792, 4_817_098_795)
    assert second_low + (1 - second_low) % 12 > second_high
    print(f'{prefix}: excluded after checking 16,100,243 first-simple candidates.')


if __name__ == '__main__':
    verify()
