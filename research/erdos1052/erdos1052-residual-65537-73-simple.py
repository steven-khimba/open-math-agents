"""Close the residual prefix (3, 5, 7, 13, 73, 541, 27361)."""

from fractions import Fraction
from math import ceil, floor, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


def verify_stalled_prefix():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    bounds = run_path(str(directory / 'erdos1052-residual-65537-73-27361.py'))
    first_check = run_path(str(directory / 'erdos1052-residual-65537-73-first-repeat.py'))
    first_check['verify_first_optional_simple']()
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor_counts = binary['factor_counts']
    prefix = bounds['PREFIX']
    transfer = bounds['TRANSFER']
    # The preceding replay verifies these necessary floors. The huge
    # optional atom and the first simple one are distinct.
    floors = {37: 11, 271: 6, transfer: 32, 13681: 4}

    def abundance(value):
        return Fraction(value + 1, value)

    def remaining_cap(floors):
        return abundance(transfer**10) * prod(abundance(p**e) for p, e in floors.items())

    target = Fraction(131072, transfer) / prod(map(abundance, prefix))
    maximum = remaining_cap(floors)
    assert target == Fraction(8990325535360, 8990325485819)
    assert (ceil(1 / (target - 1)), floor(2 * target / (target - maximum))) == (
        181_472_427, 362_945_023,
    )
    assert maximum < 1 + Fraction(3, 10**15)

    # This sieve uses the weaker 1 + 3/10^15 bound in its 128-bit
    # arithmetic and emits every unresolved pair of optional values.
    source = directory / 'erdos1052-residual-65537-73-simple-candidates.cpp'
    with TemporaryDirectory(prefix='erdos1052-stalled-73-') as temporary:
        executable = Path(temporary) / 'enumerate'
        run(['c++', '-O3', '-std=c++20', str(source), '-o', str(executable)], check=True)
        result = run([str(executable)], check=True, capture_output=True, text=True)
    assert result.stderr.splitlines() == [
        'smooth 15145',
        'nprime 1948162 nsupport 582910 nfinite 16833 unbounded 1 nopen 45',
    ]

    available_return = {5, 13, 73, 541, 27361}
    raw = result.stdout.splitlines()
    exceptional = [line for line in raw if line.startswith('unbounded ')]
    assert exceptional == ['unbounded 181472509 1 18147251 0']
    finite = [line for line in raw if line not in exceptional]
    assert len(finite) == 45 and all(line.startswith('free-middle ') for line in finite)
    retained = 0
    for line in finite:
        first, middle, _ = map(int, line.split()[1:])
        if len(factor_counts(middle)) != 1:
            continue
        retained += 1
        left = factor_counts(first + 1)
        right = factor_counts(middle + 1)
        assert any(left.get(p, 0) + right.get(p, 0) > 1 for p in available_return)
    assert retained == 7

    # In the exceptional first-prime case the single new base is
    # distinct from the huge recipient and is 2 mod 3, so its
    # optional component must be an even power at least the square.
    first, base = 181472509, 18147251
    assert factor_counts(first + 1) == {2: 1, 5: 1, base: 1}
    assert base % 64 != 1 and base % 3 == 2
    relative = target / abundance(first)
    low_after_first = ceil(1 / (relative - 1))
    assert low_after_first == 399_626_932_096_005
    assert max(271**6, base**2) < low_after_first
    # Odd exponents at 271 cost four rather than one.
    assert binary['twos'](271 + 1) == 4
    assert remaining_cap(floors | {271: 8, base: 4}) < relative
    print(f'{prefix}: excluded after 1,948,162 first-simple candidates.')


if __name__ == '__main__':
    verify_stalled_prefix()
