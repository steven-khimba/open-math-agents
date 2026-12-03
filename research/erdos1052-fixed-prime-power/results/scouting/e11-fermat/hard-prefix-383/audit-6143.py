"""Combine the charge-pattern and frontier certificates for seventh leaf 6143."""

import hashlib
from pathlib import Path
import re
from runpy import run_path


HERE = Path(__file__).parent
PROVED = re.compile(r'proved nodes=\d+ splits=0 max_bits=\d+')


def direct(name, keys):
    closed = set()
    checked = set()
    for line in (HERE / name).read_text().splitlines():
        parts = line.split(maxsplit=keys+1)
        key = tuple(map(int, parts[:keys]))
        status, output = parts[keys:]
        assert key not in checked
        checked.add(key)
        if status == '0':
            assert PROVED.fullmatch(output)
            closed.add(key)
        else:
            assert status == '2' and output.startswith('incomplete: node limit')
    return closed


def check():
    assert hashlib.sha256((HERE / 'eight-tight.cpp').read_bytes()).hexdigest() == 'afb0f3b4bb4f042ac296ba53e1914c867450910d37128193ebed4bdf9b0d0274'
    assert hashlib.sha256((HERE / 'eight-pattern.cpp').read_bytes()).hexdigest() == 'ad0cc51167487de8ec2a3241f604c211fd9125e1bf858a89999b9c25d81e321e'
    assert hashlib.sha256((HERE / 'eight-sparse.cpp').read_bytes()).hexdigest() == 'dd7519e03cd9e89cd3b890e5c923d7e3e24eb0205ae7b6752e04cf1eda4f0183'
    frontier = run_path(str(HERE / 'audit-6143-frontier.py'))['check']
    closed = direct('tight-6143-charge-950k.out', 2)
    assert closed <= {(p, j) for p in (8191, 131071, 524287) for j in (0, 1, 2)}
    if direct('tight-6143-8191-q2-pattern.out', 1) == {(1,), (2,)}:
        closed.add((8191, 2))
    if (2,) in direct('tight-6143-131071-q0-pattern.out', 1) and frontier('131071-ones')[0]:
        closed.add((131071, 0))
    if frontier('8191-q1')[0]:
        closed.add((8191, 1))
    if PROVED.fullmatch((HERE / '6143-8191-q0-two-sparse.out').read_text().strip()) and frontier('8191-ones')[0]:
        closed.add((8191, 0))
    return {p for p in (8191, 131071, 524287) if all((p, j) in closed for j in (0, 1, 2))}


if __name__ == '__main__':
    closed = check()
    print('excluded residual eighth labels', *sorted(closed))
    print('remaining eighth labels', *sorted({8191, 131071, 524287}-closed))
