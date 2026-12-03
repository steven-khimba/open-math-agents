"""Verify coverage for seventh label 131071 of the hard prefix."""

import argparse
from pathlib import Path
import re
from runpy import run_path
from audit_charge import check

ROOT = Path(__file__).parent
PREFIX = (23, 31, 127, 383, 131071)
menu = run_path(str(ROOT.parent / 'leaf-prefix-seventh-audit.py'))['menu']


def audit(checker):
    projected = (ROOT / 'projection-131071-58.out').read_text().strip()
    assert re.fullmatch(r'proved nodes=\d+ splits=0 max_bits=\d+', projected)
    _, choices = menu(PREFIX, 58)
    excluded = set()
    for name in ('eight-131071-300k.out', 'eight-131071-1300k.out'):
        for entry in (ROOT / name).read_text().splitlines():
            label, status, output = entry.split(maxsplit=2)
            label = int(label)
            assert label in choices
            if status == '0':
                assert re.fullmatch(r'proved nodes=\d+ splits=0 max_bits=\d+', output)
                excluded.add(label)
            else:
                assert status == '2' and output.startswith('incomplete: node limit')
    calls, nodes = check(checker)
    assert set(choices) - excluded == {524287}
    print(f'Last eighth leaf excluded in four charge classes, {calls} depth-eleven calls, {nodes} replay nodes')
    print('first-seven prefix excluded:', *PREFIX)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checker', type=Path)
    audit(parser.parse_args().checker)
