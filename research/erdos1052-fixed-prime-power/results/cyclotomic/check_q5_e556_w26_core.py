"""Generate exact charge-26 cuts and replay the compiled fixed-core continuation."""

from argparse import ArgumentParser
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
from check_q5_e556_w26_ownership import check_ownership, compatible_core31_masks
from check_q5_s2_exact_core import leaf_sieve


CUTOFF = 1 << 14


def write_cuts(mode, output):
    accepted = 0
    if mode == '31':
        positive_leaves, masks = compatible_core31_masks()
        trees = subtrees(CUTOFF)
        root_masks = {
            p: sum(1 << i for i, leaf in enumerate(positive_leaves) if leaf in t.labels)
            for p, t in trees.items()
        }

    def consume(frontier, span, charge, gain):
        nonlocal accepted
        if mode == '31':
            covered = 0
            for p in frontier:
                covered |= root_masks[p]
            if not any(covered & mask == 0 for mask in masks):
                return
        roots = ' '.join(map(str, frontier))
        output.write(
            f'{CUTOFF} {len(frontier)} {span} {charge} '
            f'{gain.numerator} {gain.denominator} {roots}\n'
        )
        accepted += 1

    if mode == '31':
        counts = check_core(
            26, {3, 31}, {7, 19, 43, 79, 109, 127, 199},
            positive=False, supplier=11, cut_consumer=consume,
        )
        assert counts == (78575, 15086, 0) and accepted == 2462
    else:
        counts = check_core(
            26, {3}, {7, 19, 31, 79},
            positive=False, supplier=11, arm=43, cut_consumer=consume,
        )
        assert counts == (34933, 6656, 0) and accepted == 6656
    return accepted


def main():
    parser = ArgumentParser()
    parser.add_argument('branch', choices=('31', '43'))
    mode = parser.parse_args().branch
    check_ownership()
    assert gcd(2, PRIMITIVE) == 1 and pow(2, PRIMITIVE - 1, PRIMITIVE) != 1
    assert pow(5, CORE_EXPONENT, 313**2) != 313**2 - 1
    for p in range(1113, PRIMITIVE_CUTOFF + 1, 1112):
        assert PRIMITIVE % p

    flags = check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'], text=True).split()
    source = Path(__file__).with_name('check_q5_e556_fixed_tail.cpp')
    with TemporaryDirectory(prefix='q5-e556-w26-') as name:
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
            accepted = write_cuts(mode, stream)
        binary = work / 'fixed-tail'
        run(['c++', '-O3', '-std=c++17', str(source), *flags, '-o', str(binary)], check=True)
        output = check_output([str(binary), str(tails), str(cuts)], text=True)
        print(output, end='')
        cases, nodes, completed = map(int, output.splitlines()[-1].split()[1:])
        assert cases == accepted and completed == 0
        assert nodes == {'31': 1522053, '43': 25800601}[mode]


if __name__ == '__main__':
    main()
