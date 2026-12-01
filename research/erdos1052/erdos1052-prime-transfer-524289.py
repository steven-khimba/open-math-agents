"""Exclude prime binary transfers in the exact interval [262145, 524289)."""

from fractions import Fraction
from math import gcd
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


LOWER = 262_145
UPPER = 524_289


def verify_common_catalogue(directory, cutoff):
    source = directory / 'erdos1052-prime-transfer-fermat-225983.cpp'
    with TemporaryDirectory(prefix='erdos1052-fermat-catalogue-') as temporary:
        executable = Path(temporary) / 'fermat-candidates'
        run(['c++', '-O3', '-std=c++20', str(source), '-o', str(executable)], check=True)
        result = run([str(executable)], check=True, capture_output=True, text=True)
    root = 2748779069441
    assert result.stdout.splitlines() == [
        f'candidate q=225983 index=36 p={root}',
        f'summary bits=47 cutoff={cutoff} tested=613936504 modular=1',
    ]
    # The p = 5 mod 18 progression was independent of the transfer.
    assert root % 18 == 5
    return ((36, root),)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    base = run_path(str(directory / 'erdos1052-prime-transfer-exact.py'))
    catalogue = run_path(str(directory / 'erdos1052-prime-transfer-262145.py'))
    original = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor = binary['factor_counts']
    verify_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    search_gap = base['find_one_sided_gap']
    primes = tuple(p for p in original['primes_below'](UPPER) if p >= LOWER)
    assert len(primes) == 20390 and all(p.bit_length() == 19 for p in primes)
    width_choices = (*base['GAP_BITS'], 50, 54)
    filters = base['forest_filters'](pure, 0)
    centers = {q: Fraction(3 * q, 4 << (q.bit_length() - 1)) for q in primes}
    widths = {q: search_gap(center, verify_gap, q, *filters, width_choices)
              for q, center in centers.items() if center > 1}
    assert len(widths) == 13451 and max(widths.values()) == 46

    direct = tuple((index, q) for index in range(6, 47) for q in primes
                   if pow(2, 1 << index, q) == q - 1)
    assert direct == ((6, 274177), (11, 319489))
    assert 4 * (1 << 47) + 1 > UPPER
    # The F6 root still supplies 3 twice in the direct 274177 case.
    # In the direct F11 case the named prime and a distinct prime of
    # the coprime divisor each supply 3.
    assert base['KNOWN_ROOTS'][6] != 274177 and base['KNOWN_ROOTS'][6] % 18 == 17
    first, other_divisor = 974849, 3560841906445833920513
    assert factor(first) == {first: 1}
    assert first % 3 == other_divisor % 3 == 2 and gcd(other_divisor, first * 319489) == 1
    assert all(pow(2, 1 << 11, p) == p - 1 for p in (first, other_divisor))

    for index, p in base['KNOWN_ROOTS'].items():
        base['certify_prime'](p)
        assert p >= UPPER and p % 3 == 2 and pow(2, 1 << index, p) == p - 1
        assert p % 18 == 17 or p > 3 << max(widths.values())
    ordinary = {q: width for q, width in widths.items() if width <= 34}
    base['verify_fermat_exclusions'](ordinary, verify_gap, filters)

    known_roots = catalogue['SPECIAL_ROOTS']
    skipped = set(known_roots) | {12}
    assert skipped == {10, 11, 12, 13, 15, 18, 19, 21}
    for index, p in known_roots.items():
        catalogue['certify_root'](p, factor)
        assert p % 3 == 2 and pow(2, 1 << index, p) == p - 1
    conflict = (26_017_793, 63_766_529)
    assert len(set(conflict)) == 2 and not set(conflict) & set(primes)
    for p in conflict:
        assert factor(p) == {p: 1} and p % 3 == 2 and pow(2, 1 << 12, p) == p - 1

    catalogue_cutoff = catalogue['SPECIAL_CUTOFF']
    common = verify_common_catalogue(directory, catalogue_cutoff)
    assert 4 * (1 << 47) + 1 > catalogue_cutoff
    shifted_count = sparse_count = focused_count = maximum = 0
    for q, bits in widths.items():
        if bits <= 34:
            continue
        center = centers[q]
        if bits >= 42:
            bits = search_gap(center, verify_gap, q, *filters, range(bits - 3, bits + 1))
        cutoff = int(center * (1 << bits)) + 1
        assert cutoff <= catalogue_cutoff
        assert center * (Fraction(1, 1 << 1024) + Fraction(1, cutoff)) < Fraction(1, 1 << bits)
        maximum = max(maximum, cutoff)
        focused_count += 1
        # All named factors and the q-independent progression are
        # already covered. The only other residue class is 11 mod 18,
        # which must also be -1 modulo this transfer q.
        roots = [(index, p) for index, p in (*known_roots.items(), *common)
                 if p <= cutoff and (p % 18 == 5 or (p % 18 == 11 and (p + 1) % q == 0))]
        for index in range(14, 47):
            if index in skipped:
                continue
            power = 1 << index
            if 4 * power + 1 > cutoff:
                break
            start = next(1 + 4 * power * t for t in range(1, 10) if (1 + 4 * power * t) % 18 == 11)
            step = 36 * power
            start += step * ((-1 - start) * pow(step, -1, q) % q)
            for p in range(start, cutoff + 1, step * q):
                sparse_count += 1
                if all(p % r for r in (5, 7, 11, 13)) and pow(2, power, p) == p - 1:
                    roots.append((index, p))
        for index, p in roots:
            assert pow(2, 1 << index, p) == p - 1 and p % 18 != 17
            shifted = center * Fraction(p, p + 1)
            if shifted > 1:
                gap = search_gap(shifted, verify_gap, q, *filters, base['SHIFTED_GAP_BITS'])
                assert 1 << index >= gap + 2
            shifted_count += 1
    assert (focused_count, maximum, sparse_count, shifted_count) == (32, 45_064_642_363_393, 332, 67)
    print(f'Fermat catalogue covers {focused_count} targets with {sparse_count} transfer-dependent moduli.')

    layers = {}
    for k in (1, 2):
        filters = base['forest_filters'](pure, k)
        layers[k] = {q: search_gap(original['layer_limit'](q, k), verify_gap, q, *filters, width_choices)
                     for q in primes}
    assert (max(layers[1].values()), max(layers[2].values())) == (46, 54)
    index_primes = tuple(p for p in original['primes_below'](56) if p > 2)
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
