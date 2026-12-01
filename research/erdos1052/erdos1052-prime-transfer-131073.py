"""Exclude prime binary transfers in the exact interval [112919, 131073)."""

from collections import Counter
from fractions import Fraction
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


LOWER = 112_919
UPPER = 131_073
WIDTH_38 = (112997, 113021, 113797, 113947, 114859)


def focused_roots(executable, bits, transfers, roots, tested):
    result = run([str(executable), str(bits), *(str(q) for q in transfers)],
                 check=True, capture_output=True, text=True)
    expected = [f'candidate q={q} index={index} p={p}' for index, p in roots for q in transfers]
    expected.append(f'summary bits={bits} cutoff={3 << bits} tested={tested} modular={len(roots)}')
    assert result.stdout.splitlines() == expected
    print(f'Fermat width {bits}: {tested:,} moduli checked for {len(transfers)} primes.')


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    base = run_path(str(directory / 'erdos1052-prime-transfer-exact.py'))
    original = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    verify_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    search_gap = base['find_one_sided_gap']
    primes = tuple(p for p in original['primes_below'](UPPER) if p >= LOWER)
    assert len(primes) == 1558 and primes[0] == LOWER
    assert all(p.bit_length() == 17 for p in primes)

    width_choices = (*base['GAP_BITS'][:-1], 43)
    filters = base['forest_filters'](pure, 0)
    centers = {q: Fraction(3 * q, 4 << (q.bit_length() - 1)) for q in primes}
    assert all(1 < center < Fraction(3, 2) for center in centers.values())
    widths = {q: search_gap(center, verify_gap, q, *filters, width_choices)
              for q, center in centers.items()}
    assert tuple(q for q in primes if widths[q] == 38) == WIDTH_38
    assert tuple(q for q in primes if widths[q] == 43) == (LOWER,)
    assert Counter(widths.values()) == {6: 1239, 10: 180, 14: 51, 18: 33, 22: 15,
                                        26: 19, 30: 10, 34: 5, 38: 5, 43: 1}

    # The known root at each index 6 through 9 must supply the simple 3.
    # It either supplies 3 twice or is already above the coarse gap cutoff.
    assert tuple(base['KNOWN_ROOTS']) == (6, 7, 8, 9)
    for index, p in base['KNOWN_ROOTS'].items():
        base['certify_prime'](p)
        assert p >= UPPER and p % 3 == 2 and pow(2, 1 << index, p) == p - 1
        assert p % 18 == 17 or p > 3 << max(widths.values())
    direct = tuple((index, q) for index in range(6, 42) for q in primes
                   if pow(2, 1 << index, q) == q - 1)
    assert direct == ((12, 114689),)
    # The only direct transfer in this range leaves two other seed
    # factors whose simple successors would both supply the prime 3.
    conflict = (26_017_793, 63_766_529)
    assert len(set(conflict)) == 2 and 114689 not in conflict
    for p in conflict:
        assert binary['factor_counts'](p) == {p: 1}
        assert p % 3 == 2 and pow(2, 1 << 12, p) == p - 1
    assert 4 * (1 << 42) + 1 > UPPER

    ordinary = {q: width for q, width in widths.items() if width <= 34}
    base['verify_fermat_exclusions'](ordinary, verify_gap, filters)

    # The narrowest exceptional W needs width 43. At index >=10,
    # the seed correction is at most 2^-1024. This yields a root
    # cutoff inside the existing width-42 enumerator's window.
    center = centers[LOWER]
    cutoff = int(center * (1 << 43)) + 1
    assert cutoff == 11_366_798_721_025
    assert center * (Fraction(1, 1 << 1024) + Fraction(1, cutoff)) < Fraction(1, 1 << 43)
    assert cutoff < 3 << 42 < 4 * (1 << 42) + 1
    assert 3 << 38 < 4 * (1 << 38) + 1

    groups = ((38, WIDTH_38, 25_745_187), (42, (LOWER,), 411_908_590))
    source = directory / 'erdos1052-prime-transfer-fermat-candidates.cpp'
    with TemporaryDirectory(prefix='erdos1052-prime-extension-') as temporary:
        executable = Path(temporary) / 'fermat-candidates'
        run(['c++', '-O3', '-std=c++20', str(source), '-o', str(executable)], check=True)
        for bits, transfers, tested in groups:
            roots = base['FOCUSED_FERMAT_CANDIDATES'][bits]
            focused_roots(executable, bits, transfers, roots, tested)
            for q in transfers:
                for index, p in roots:
                    assert 10 <= index < bits and p <= 3 << bits
                    assert p % 18 != 17 and pow(2, 1 << index, p) == p - 1
                    assert p % 18 != 11 or (p + 1) % q == 0
                    shifted = centers[q] * Fraction(p, p + 1)
                    if shifted > 1:
                        gap = search_gap(shifted, verify_gap, q, *filters, base['SHIFTED_GAP_BITS'])
                        assert 1 << index >= gap + 2
    print('All power-of-two exponents a >= 64 excluded in the extension.')

    layers = {}
    for k in (1, 2):
        filters = base['forest_filters'](pure, k)
        layers[k] = {q: search_gap(original['layer_limit'](q, k), verify_gap, q, *filters, width_choices)
                     for q in primes}
    assert (max(layers[1].values()), max(layers[2].values())) == (43, 38)
    index_primes = tuple(p for p in original['primes_below'](45) if p > 2)
    checked = 0
    for q in primes:
        exponents = {1, 2, 4, 8, 16, 32}
        for k in (1, 2):
            exponents.update(k * p for p in index_primes if k * p <= layers[k][q] + 1)
        for a in sorted(exponents):
            assert binary['binary_group'](a, q, set()) is None, (q, a)
            checked += 1
    print(f'{checked:,} finite binary closures checked, with no survivors.')
    print(f'No unitary perfect number has prime binary transfer {LOWER:,} <= q < {UPPER:,}.')


if __name__ == '__main__':
    verify()
