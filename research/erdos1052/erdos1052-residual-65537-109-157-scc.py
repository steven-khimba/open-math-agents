"""Verify the successor graph after 3, 5, 7, 13, 109, 157."""

from fractions import Fraction
from itertools import combinations
from math import ceil, floor, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor = binary['factor_counts']
    twos = binary['twos']
    q = 65537
    prefix = (3, 5, 7, 13, 109, 157)
    total_cost = 17
    abundance = lambda value: Fraction(value + 1, value)
    residual_target = Fraction(1 << total_cost, q)
    assert binary['binary_group'](16, q, set()) == set()
    assert all(factor(value) == {value: 1} for value in prefix)
    assert residual_target < 2

    # A future atom contributes at most the entire abundance left by
    # the fixed prefix, since all other abundance factors exceed one.
    # Thus the lower bound is independent of every later exclusion.
    remaining = residual_target / prod(map(abundance, prefix))
    low = ceil(1 / (remaining - 1))
    width = total_cost - sum(twos(value + 1) for value in prefix)
    assert (remaining, low, width) == (Fraction(56952064, 56951653), 138569, 8)

    # Every source SCC needs an incoming odd factor. Otherwise its
    # abundance would be a positive dyadic cost times an odd product,
    # an integer at least two. The only external odd input is q, so
    # the unique source contains its repeated power. The four named
    # terminal vertices cannot reach q and hence are outside it.
    terminals = prefix[:4]
    assert tuple(tuple(p for p in factor(value + 1) if p != 2) for value in terminals) == (
        (), (3,), (), (7,),
    )
    anchors = prefix[4:]
    hits = []
    for size in range(len(anchors) + 1):
        for present in combinations(anchors, size):
            lower = q * prod(map(abundance, present))
            for count in range(1, width + 1):
                upper = lower * abundance(low)**count
                # The source abundance times q is 2^cost times an
                # odd output product. Cost is at least its count.
                multiple = 1 << (size + count)
                integers = range(floor(lower / multiple) + 1, floor(upper / multiple) + 1)
                hits.extend((present, count, integer * multiple) for integer in integers)
    assert hits == [(anchors, count, 66560) for count in range(2, 9)]

    # The source cost 10 exhausts every unit left outside the terminal
    # chains. Each other residual vertex has positive cost.
    assert twos(66560) == total_cost - sum(twos(value + 1) for value in terminals) == 10
    assert 66560 >> 10 == 65
    print(f'{prefix}: every vertex outside {terminals} belongs to the source component.')


if __name__ == '__main__':
    verify()
