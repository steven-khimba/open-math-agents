"""Generate and exhaust selected core ownership cells at binary charge 27."""

from argparse import ArgumentParser
from collections import Counter
from math import gcd
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

from check_q5_e556_anchor_core import check_core
from check_q5_e556_low_binary_charge import (
    CORE_EXPONENT,
    PRIMITIVE,
    PRIMITIVE_CUTOFF,
    subtrees,
)
from check_q5_s2_exact_core import leaf_sieve


BITS = 14
CUTOFF = 1 << BITS
TRACKED = frozenset({61, 127, 139, 199, 223, 277, 431, 433, 487, 499})
CASES = {
    '61-223': ({61, 223}, set(), 20, 3459, 9410951),
    '61-139': ({61, 139}, set(), 20, 3080, 17901982),
    '127-139-199-277-499': ({127, 139, 199, 277, 499}, set(), 20, 189, 2799228),
    'charge16-core499': ({61, 499}, {127, 139, 199, 223}, 36, 4231, 11347590),
}


def write_cuts(required, stream, forbidden=frozenset()):
    catalog = subtrees(CUTOFF)
    counts = Counter()
    accepted = 0

    def consume(frontier, span, charge, gain):
        nonlocal accepted
        labels = set().union(*(catalog[p].labels for p in frontier))
        counts[frozenset(labels & TRACKED)] += 1
        if stream is None or not required <= labels or forbidden & labels:
            return

        roots = ' '.join(map(str, frontier))
        stream.write(
            f'{CUTOFF} {len(frontier)} {span} {charge} '
            f'{gain.numerator} {gain.denominator} {roots}\n'
        )
        accepted += 1

    assert check_core(
        27, {7, 31}, {19, 79}, positive=True, cut_consumer=consume,
    ) == (775506, 124665, 0)
    assert len(counts) == 23 and sum(counts.values()) == 124665
    assert all(
        499 in labels
        for labels in counts
        if 61 in labels and not labels & {127, 199, 139, 223}
    )
    markers = {127, 199, 499}
    assert all(
        labels & markers
        for labels in counts
        if not (61 in labels and labels & {139, 223})
    )
    for own, expected in ((127, 6365), (199, 17084), (499, 4231)):
        alone = [
            labels for labels in counts
            if labels & markers == {own} and not labels & {139, 223}
        ]
        assert all(61 in labels for labels in alone)
        assert sum(counts[labels] for labels in alone) == expected
    return accepted, counts


def main():
    parser = ArgumentParser()
    parser.add_argument('branch', choices=('catalog', *CASES))
    case = parser.parse_args().branch
    assert gcd(2, PRIMITIVE) == 1 and pow(2, PRIMITIVE - 1, PRIMITIVE) != 1
    assert pow(5, CORE_EXPONENT, 313**2) != 313**2 - 1
    for p in range(1113, PRIMITIVE_CUTOFF + 1, 1112):
        assert PRIMITIVE % p

    if case == 'catalog':
        _, counts = write_cuts(frozenset(), None)
        for signature in sorted(counts, key=lambda group: sorted(group)):
            print(tuple(sorted(signature)), counts[signature])
        return

    required, forbidden, cutoff_bits, expected_cuts, expected_nodes = CASES[case]
    flags = check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'], text=True).split()
    source = Path(__file__).with_name('check_q5_e556_fixed_tail.cpp')
    with TemporaryDirectory(prefix='q5-e556-w27-') as name:
        work = Path(name)
        tails = work / 'leaf-caps'
        labels, caps = leaf_sieve()
        with tails.open('w') as stream:
            stream.write(f'{len(labels)}\n')
            for label, cap in zip(labels, caps):
                stream.write(f'{label} {cap}\n')
            stream.write(f'{caps[-1]}\n')
        cuts = work / 'cuts'
        with cuts.open('w') as stream:
            accepted, _ = write_cuts(required, stream, forbidden)
        assert accepted == expected_cuts
        print('required core labels', sorted(required), 'retained cuts', accepted, flush=True)

        binary = work / 'fixed-tail'
        run(['c++', '-O3', '-std=c++17', str(source), *flags, '-o', str(binary)], check=True)
        args = [str(binary), str(tails), str(cuts)]
        if cutoff_bits == 36:
            # Uses the separate check_q5_e556_factor_sweep.cpp replay at 36.
            args.append('36')
        output = check_output(args, text=True)
        print(output, end='')
        cases, nodes, completed = map(int, output.splitlines()[-1].split()[1:])
        assert (cases, nodes, completed) == (expected_cuts, expected_nodes, 0)


if __name__ == '__main__':
    main()
