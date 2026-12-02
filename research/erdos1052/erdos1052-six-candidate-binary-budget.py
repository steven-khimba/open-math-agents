"""Exclude small indirect binary supplies in the fixed-167772161 branch."""

from functools import cache
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path
from runpy import run_path


R, Z = 3967, 167772161
PHASE = 1 << 23
EXPECTED = {
    15391: (20, 1540, 4856),
    15619: (28, 4060, 13925),
    16651: (31, 5456, 40464),
    17029: (19, 1330, 4253),
    17839: (40, 11480, 36541),
    18121: (23, 2300, 29907),
}
SEARCH = run_path(str(Path(__file__).with_name('erdos1052-low-transfer-exact.py')))['search_phase']


class ForbiddenRows:
    def __init__(self, roots, parents):
        self.fixed = frozenset(roots) | (frozenset(range(7, 2224, 2)) - {7, 19, 223, 607})
        self.incoming = parents + ((31, R),)

    def __contains__(self, p):
        return (p in self.fixed or (p != 5 and p % 3 == 2)
                or any((p + 1) % child == 0 and p != parent for child, parent in self.incoming))


def certify(w, cutoff):
    roots = (R, w, Z)
    parents = ((3, 5), (5, 19), (19, 607), (607, 19423), (7, 223), (8191, 16381))
    if w != 15391:
        parents += ((7933, 63463), (2*w - 1, 4*w - 3))
    assert all((parent + 1) % child == 0 for child, parent in parents)
    excluded = ForbiddenRows(roots, parents)

    @cache
    def factor_budget(value):
        factors = {}
        for prime in roots:
            while value % prime == 0:
                factors[prime] = factors.get(prime, 0) + 1
                value //= prime
        assert value == 1
        return factors

    candidates = states = 0
    for copies in range(cutoff):
        for factors in combinations_with_replacement(roots, copies):
            budget = prod(factors)
            transfer = Z * budget
            status, visited = SEARCH(
                transfer, transfer.bit_length() - 1, budget, excluded, PHASE, PHASE,
                state_limit=25000, factor_budget=factor_budget, required_parents=parents, initial_cutoff=1,
            )
            assert status == 'GAP', (w, factors, status, visited)
            candidates += 1
            states += visited
    return candidates, states


def check_wall_seed():
    class OutsideWallForest:
        def __contains__(self, p):
            return p not in {3, 7, 11, 13, 19, 37, 109}

    # This known binary forest contains simple 3 and must survive the phase search.
    assert SEARCH(125, 6, 25, OutsideWallForest(), 2, 18, initial_cutoff=1,
                  required_parents=((3, 11), (7, 13), (11, 109), (19, 37))) == ('HIT', 10)


def verify():
    assert pow(2, PHASE, Z) == Z - 1
    assert R < 2*PHASE and all(w < 2*PHASE for w in EXPECTED)
    check_wall_seed()
    for w, (minimum, candidates, states) in EXPECTED.items():
        assert certify(w, minimum) == (candidates, states)
        print(f'{w}: at least {minimum} indirect binary copies, {candidates} transfers excluded in {states} states',
              flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
