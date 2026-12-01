"""Exclude prime binary transfers in the exact interval [131073, 262145)."""

from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


LOWER = 131_073
UPPER = 262_145
EXCEPTION = 225983
SPECIAL_CUTOFF = 450_000_000_000_000
WIDTH_38 = (181913, 206251, 206263, 206407, 207953, 208759, 209579, 209581, 209767,
            211349, 224299, 224443, 225829, 227593, 227629, 229699, 230143)
SPECIAL_ROOTS = {
    10: 45592577, 11: 974849, 13: 2710954639361, 15: 2327042503868417,
    18: 13631489, 19: 70525124609, 21: 4485296422913,
}
PRIME_WITNESSES = {
    2710954639361: (3, ((2, 16), (5, 1), (11, 1), (752107, 1))),
    2327042503868417: (3, ((2, 17), (14431, 1), (1230263, 1))),
    70525124609: (3, ((2, 21), (33629, 1))),
    4485296422913: (3, ((2, 23), (503, 1), (1063, 1))),
}


def certify_root(p, factor):
    if p not in PRIME_WITNESSES:
        assert factor(p) == {p: 1}
        return
    witness, factors = PRIME_WITNESSES[p]
    assert prod(r**exponent for r, exponent in factors) == p - 1
    assert pow(witness, p - 1, p) == 1
    for r, _ in factors:
        assert factor(r) == {r: 1}
        assert gcd(pow(witness, (p - 1) // r, p) - 1, p) == 1


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    base = run_path(str(directory / 'erdos1052-prime-transfer-exact.py'))
    earlier = run_path(str(directory / 'erdos1052-prime-transfer-131073.py'))
    original = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    verify_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    search_gap = base['find_one_sided_gap']
    primes = tuple(p for p in original['primes_below'](UPPER) if p >= LOWER)
    assert len(primes) == 10749 and all(p.bit_length() == 18 for p in primes)
    width_choices = (*base['GAP_BITS'], 50)
    filters = base['forest_filters'](pure, 0)
    centers = {q: Fraction(3 * q, 4 << (q.bit_length() - 1)) for q in primes}
    widths = {q: search_gap(center, verify_gap, q, *filters, width_choices)
              for q, center in centers.items() if center > 1}
    assert len(widths) == 7103
    assert {q: b for q, b in widths.items() if b > 38} == {
        206251: 42, 209687: 46, 211231: 46, 225983: 50, 229819: 42,
    }
    assert tuple(q for q in primes if widths.get(q) == 38 or q == 206251) == WIDTH_38

    # For index >=10 the very small seed correction makes additional
    # root cutoffs possible even where the initial widths are larger.
    tailored = {
        206251: 3 << 38, 209687: 7 << 41, 211231: 7 << 41,
        229819: 3 << 40, EXCEPTION: SPECIAL_CUTOFF,
    }
    gaps = {q: Fraction(1, 1 << bits) for q, bits in widths.items()}
    for q, cutoff in tailored.items():
        center = centers[q]
        gaps[q] = center * (Fraction(1, 1 << 1024) + Fraction(1, cutoff))
        lower = center - gaps[q]
        assert lower > 1
        verify_gap(lower, center, *filters, base=q, omit_three=True)
    assert tailored[206251] < 4 * (1 << 38) + 1
    assert tailored[229819] < 4 * (1 << 40) + 1
    assert tailored[209687] == tailored[211231] < 3 << 43 < 4 * (1 << 43) + 1
    assert SPECIAL_CUTOFF < 4 * (1 << 47) + 1

    for index in range(6, 47):
        assert all(pow(2, 1 << index, q) != q - 1 for q in primes)
    assert 4 * (1 << 47) + 1 > UPPER
    for index, p in base['KNOWN_ROOTS'].items():
        base['certify_prime'](p)
        assert p >= UPPER and p % 3 == 2 and pow(2, 1 << index, p) == p - 1
        if p % 18 != 17:
            for q in widths:
                error = centers[q] * (Fraction(1, 1 << (1 << index)) + Fraction(1, p))
                assert error < gaps[q]

    ordinary = {q: width for q, width in widths.items() if width <= 34}
    base['verify_fermat_exclusions'](ordinary, verify_gap, filters)

    def check_root(q, index, p):
        assert p % 3 == 2 and pow(2, 1 << index, p) == p - 1
        if p % 18 == 17 or (p % 18 == 11 and (p + 1) % q):
            return
        shifted = centers[q] * Fraction(p, p + 1)
        if shifted > 1:
            gap = search_gap(shifted, verify_gap, q, *filters, base['SHIFTED_GAP_BITS'])
            assert 1 << index >= gap + 2

    # The named simple factors fix the root that supplies 3 for these
    # indices. At index 12 two factors would both supply 3 instead.
    assert set(SPECIAL_ROOTS) | {12} == {10, 11, 12, 13, 15, 18, 19, 21}
    for index, p in SPECIAL_ROOTS.items():
        certify_root(p, binary['factor_counts'])
        check_root(EXCEPTION, index, p)
    conflict = (26_017_793, 63_766_529)
    assert len(set(conflict)) == 2 and EXCEPTION not in conflict
    for p in conflict:
        certify_root(p, binary['factor_counts'])
        assert p % 3 == 2 and pow(2, 1 << 12, p) == p - 1

    both = base['FOCUSED_FERMAT_CANDIDATES'][38]
    four = base['FOCUSED_FERMAT_CANDIDATES'][42]
    groups = ((38, WIDTH_38, both, 25_746_076),
              (40, (229819,), (*both, four[-1]), 102_976_696),
              (43, (209687, 211231), four, 823_817_753))
    with TemporaryDirectory(prefix='erdos1052-prime-extension-') as temporary:
        executable = Path(temporary) / 'fermat-candidates'
        source = directory / 'erdos1052-prime-transfer-fermat-candidates.cpp'
        run(['c++', '-O3', '-std=c++20', str(source), '-o', str(executable)], check=True)
        for bits, transfers, roots, tested in groups:
            earlier['focused_roots'](executable, bits, transfers, roots, tested)
            for q in transfers:
                for index, p in roots:
                    assert 10 <= index < bits and p <= 3 << bits
                    check_root(q, index, p)

        special = directory / 'erdos1052-prime-transfer-fermat-225983.cpp'
        run(['c++', '-O3', '-std=c++20', str(special), '-o', str(executable)], check=True)
        result = run([str(executable)], check=True, capture_output=True, text=True)
        *candidates, summary = result.stdout.splitlines()
        values = dict(part.split('=', 1) for part in summary.split()[1:])
        assert summary.startswith('summary ') and set(values) == {'bits', 'cutoff', 'tested', 'modular'}
        assert int(values['bits']) == 47 and int(values['cutoff']) == SPECIAL_CUTOFF
        assert int(values['modular']) == len(candidates) and int(values['tested']) > 0
        for line in candidates:
            fields = dict(part.split('=', 1) for part in line.split()[1:])
            assert line.startswith('candidate ') and set(fields) == {'q', 'index', 'p'}
            q, index, p = (int(fields[key]) for key in ('q', 'index', 'p'))
            assert q == EXCEPTION and 14 <= index < 47 and index not in SPECIAL_ROOTS
            assert p <= SPECIAL_CUTOFF
            check_root(q, index, p)
        print(f"Fermat q={EXCEPTION}: {int(values['tested']):,} moduli checked.")
    print('All power-of-two exponents a >= 64 excluded in the extension.')

    layers = {}
    for k in (1, 2):
        filters = base['forest_filters'](pure, k)
        layers[k] = {q: search_gap(original['layer_limit'](q, k), verify_gap, q, *filters, width_choices)
                     for q in primes}
    assert (max(layers[1].values()), max(layers[2].values())) == (50, 42)
    index_primes = tuple(p for p in original['primes_below'](52) if p > 2)
    viable = []
    checked = 0
    for q in primes:
        exponents = {1, 2, 4, 8, 16, 32}
        for k in (1, 2):
            exponents.update(k * p for p in index_primes if k * p <= layers[k][q] + 1)
        for a in sorted(exponents):
            group = binary['binary_group'](a, q, set())
            if group is not None:
                viable.append((q, a, group))
            checked += 1
    assert viable == [(174763, 19, {3})]
    print(f'{checked:,} finite binary closures checked, with one residual case.')
    residual = run_path(str(directory / 'erdos1052-prime-transfer-174763.py'))
    residual['verify']()
    print(f'No unitary perfect number has prime binary transfer {LOWER:,} <= q < {UPPER:,}.')


if __name__ == '__main__':
    verify()
