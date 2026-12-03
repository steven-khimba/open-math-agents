"""Verify eighth-leaf menus and continuation exclusions from seven-leaf cuts."""

import argparse
from pathlib import Path
from runpy import run_path
import subprocess


ROOT = Path(__file__).parent
SHARED = run_path(str(ROOT / 'leaf-prefix-seventh-audit.py'))
menu, PROVED, CAPPED = (SHARED[name] for name in ('menu', 'PROVED', 'CAPPED'))
CAP = 450_000
RETRY_CAP = 2_200_000


def replay(executable, prefix, bits, count, output):
    task = [executable.resolve(), 'e11-fermat', str(bits), str(count),
            '0', '1', '0', *map(str, prefix)]
    result = subprocess.run(task, capture_output=True, text=True, check=True)
    assert result.stdout.strip() == output


def derive_menus(projection):
    allowed = set()
    for line in (ROOT / 'leaf-prefix-seventh-menu.out').read_text().splitlines()[:-1]:
        fields = line.split()
        prefix = tuple(map(int, fields[:4]))
        allowed.update((*prefix, int(leaf)) for leaf in fields[11:])
    menus = {}
    seen = set()
    for line in (ROOT / 'leaf-prefix-exact-seven.out').read_text().splitlines():
        *prefix, bits, status, output = line.split(maxsplit=7)
        prefix = tuple(map(int, prefix))
        assert prefix in allowed and prefix not in seen
        seen.add(prefix)
        if status != '0':
            match = CAPPED.fullmatch(output)
            assert status == '2' and match and int(match[1]) == 400_001
            continue
        bits = int(bits)
        match = PROVED.fullmatch(output)
        assert match and 0 < int(match[1]) <= 400_000
        if projection:
            replay(projection, prefix, bits, match[1], output)
        bound, leaves = menu(prefix, bits)
        menus[prefix] = set(leaves)
        print(*prefix, 'gap', bits, 'leaf bits', bound, 'options', len(leaves), *leaves)
    return menus


def audit_batch(ledger, cap, menus, checker, excluded):
    seen = set()
    for line in ledger.read_text().splitlines():
        *prefix, leaf, status, output = line.split(maxsplit=7)
        prefix, leaf = tuple(map(int, prefix)), int(leaf)
        key = (*prefix, leaf)
        assert prefix in menus and leaf in menus[prefix] and key not in seen
        assert leaf not in excluded[prefix]
        seen.add(key)
        if status == '0':
            match = PROVED.fullmatch(output)
            assert match and 0 < int(match[1]) <= cap
            excluded[prefix].add(leaf)
            if checker:
                replay(checker, key, 95, match[1], output)
        else:
            match = CAPPED.fullmatch(output)
            assert status == '2' and match and int(match[1]) == cap + 1


def audit_continuations(menus, checker):
    excluded = {prefix: set() for prefix in menus}
    audit_batch(ROOT / 'leaf-prefix-eighth-continuations.out', CAP, menus, checker, excluded)
    audit_batch(ROOT / 'leaf-prefix-eighth-retry.out', RETRY_CAP, menus, checker, excluded)
    print('bounded eighth-leaf menus:', len(menus))
    print('excluded eighth-leaf options:', sum(map(len, excluded.values())))
    for prefix, leaves in excluded.items():
        if leaves == menus[prefix]:
            print('first-seven prefix excluded:', *prefix)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--projection', type=Path)
    parser.add_argument('--checker', type=Path)
    args = parser.parse_args()
    audit_continuations(derive_menus(args.projection), args.checker)
