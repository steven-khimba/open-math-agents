"""Verify the complete seventh-leaf 6143 certificate and its global effect."""

import argparse
import os
from pathlib import Path
from runpy import run_path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'cyclotomic'))
PREFIX = (23, 31, 127, 383, 6143)


def checked_output(name):
    return (HERE / name).read_text().strip()


def replay(checker_dir, executable, args, expected, **settings):
    env = {key: value for key, value in os.environ.items() if not key.startswith('E11_')}
    env.update({key: str(value) for key, value in settings.items()})
    command = [str((checker_dir / executable).resolve()), 'e11-fermat', *map(str, args)]
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == expected


def audit(checker_dir=None):
    menu_for = run_path(str(HERE / 'seventh-menu.py'))['next_leaf_menu']
    cutoff, options = menu_for(PREFIX, 55)
    assert cutoff == 1 << 57 and len(options) == 13
    projected = checked_output('projection-p7-6143.out')
    assert projected == 'proved nodes=225729 splits=0 max_bits=56'
    if checker_dir:
        replay(checker_dir, 'projection-deep', (55, 900000, 0, 1, 0, *PREFIX), projected)
    direct = set()
    capped = set()
    for line in checked_output('eight-6143-330k.out').splitlines():
        label, status, output = line.split(maxsplit=2)
        label = int(label)
        assert label not in direct | capped
        if status == '0':
            assert output.startswith('proved nodes=')
            direct.add(label)
            if checker_dir:
                replay(checker_dir, 'eight', (95, 330000, 0, 1, 0, *PREFIX, label), output)
        else:
            assert status == '2' and output.startswith('incomplete: node limit')
            capped.add(label)
    assert direct | capped == {label for label, _ in options}
    assert capped == {8191, 131071, 524287}
    audit_last = run_path(str(HERE / 'audit-6143.py'))['check']
    assert capped == audit_last()
    if checker_dir:
        replay_charge_cases(checker_dir)
    return PREFIX


def replay_charge_cases(checker_dir):
    for line in checked_output('tight-6143-charge-950k.out').splitlines():
        eighth, optional, status, output = line.split(maxsplit=3)
        if status == '0':
            replay(checker_dir, 'eight-tight', (114, 950000, 0, 1, 0, *PREFIX, eighth), output,
                   E11_OPTIONAL_LEAF_CHARGE=optional)
    for line in checked_output('tight-6143-8191-q2-pattern.out').splitlines():
        kind, status, output = line.split(maxsplit=2)
        assert status == '0'
        replay(checker_dir, 'eight-pattern', (114, 1000000, 0, 1, 0, *PREFIX, 8191), output,
               E11_OPTIONAL_LEAF_CHARGE=2, E11_OPTIONAL_POSITIVE_KIND=kind)
    for line in checked_output('tight-6143-131071-q0-pattern.out').splitlines():
        kind, status, output = line.split(maxsplit=2)
        if status == '0':
            replay(checker_dir, 'eight-pattern', (114, 950000, 0, 1, 0, *PREFIX, 131071), output,
                   E11_OPTIONAL_LEAF_CHARGE=0, E11_NONLEAF_POSITIVE_KIND=kind)
    replay(checker_dir, 'eight-sparse', (114, 1300000, 0, 1, 0, *PREFIX, 8191),
           checked_output('6143-8191-q0-two-sparse.out'), E11_OPTIONAL_LEAF_CHARGE=0, E11_NONLEAF_POSITIVE_KIND=2)
    comparable = checked_output('6143-8191-q0-69-charge-shape.out').splitlines()[0].split(maxsplit=2)[2]
    settings = dict(E11_OPTIONAL_LEAF_CHARGE=0, E11_NONLEAF_POSITIVE_KIND=1, E11_CHARGE_SCREEN_PARENTS=1)
    replay(checker_dir, 'eight-charge-shape', (114, 675000, 14, 1000000, 69, *PREFIX, 8191), comparable,
           E11_CHARGE_SHAPE=1, **settings)
    replay(checker_dir, 'eight-charge-shape-strong', (114, 1050000, 14, 1000000, 69, *PREFIX, 8191),
           checked_output('6143-8191-q0-69-charge-shape-strong.out'), E11_CHARGE_SHAPE=2, **settings)
    frontier = run_path(str(HERE / 'audit-6143-frontier.py'))['check']
    assert frontier('131071-ones', checker_dir / 'eight-ordinal')[0]
    assert frontier('8191-q1', checker_dir / 'eight-sparse-ordinal', checker_dir / 'eight-residue')[0]
    assert frontier('8191-ones', checker_dir / 'eight-sparse-ordinal', checker_dir / 'eight-residue',
                    checker_dir / 'eight-charge-shape-strong', checker_dir / 'eight-marked')[0]


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--checker-dir', type=Path, help='replay using the built executables in this directory')
    cli.add_argument('--global', dest='global_audit', action='store_true', help='also audit and filter the global residual')
    args = cli.parse_args()
    excluded = audit(args.checker_dir)
    print('first-seven prefix excluded:', *excluded)
    if args.global_audit:
        residual_audit = run_path(str(HERE.parent / 'leaf-prefix-residual-audit.py'))['audit']
        residual = residual_audit() - {excluded}
        for case in sorted(residual):
            print(*case)
        print(len(residual), 'first-seven cases across', len({row[:4] for row in residual}), 'first-six prefixes')
