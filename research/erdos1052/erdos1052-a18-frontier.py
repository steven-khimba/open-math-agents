"""Replay additional sixth-row exclusions at binary exponent 18."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13)
CLOSED_67 = {
    1543, 1747, 1783, 1831, 1951, 2143, 2161, 2203, 2221, 2311, 2377,
    2383, 2437, 2503, 2551, 2647, 2671, 2683, 2713, 2767, 2791, 2851,
    2887, 2971, 3001, 3187, 3271, 3307, 3463, 3511,
    3547, 3571, 3607, 3631, 3643, 3673, 3853, 3907, 3931, 3943, 4027,
    4051, 4093, 4201, 4231, 4243, 4327, 4363, 4483, 4567, 4597, 4603,
    4651, 4723, 4813, 4903, 4933, 4951, 4987, 4993, 5041, 5077, 5101,
    5107, 5113, 5197, 5227, 5233, 5281, 5323, 5413, 5437, 5443, 5521, 5527,
    5581, 5653, 5701, 5737, 5821, 5827, 5857, 5881, 5923, 6037, 6043,
    6067, 6073, 6091, 6121, 6133, 6211, 6217, 6241, 6277, 6301, 6337,
    6361,
}
OPEN_73 = {
    541, 547, 577, 613, 631, 661, 673, 691, 733, 757, 787, 823, 841,
    877, 907, 967, 997, 1033, 1051, 1093, 1123, 1153, 1171, 1201,
    1213, 1237, 1297, 1321, 1381, 1453, 1597, 1621, 1657, 1681, 1753, 1873,
}


def verify(fifths):
    module = run_path(str(Path(__file__).with_name("erdos1052-fixed-exponent-abundance.py")))
    frontier = module["a18_next_rows"]
    enumerate_rows = module["enumerate_unitary_perfect_numbers"]
    expected_closed = {67: 134, 73: 73, 121: 2}
    for fifth in fifths:
        _, candidates = frontier((*PREFIX, fifth), reserve_supplier=True)
        candidates = set(candidates)
        if fifth == 67:
            closed = CLOSED_67 | {row for row in candidates if row >= 6373}
        elif fifth == 73:
            assert OPEN_73 <= candidates
            closed = candidates - OPEN_73
        else:
            closed = {193, 211}
        assert closed <= candidates and len(closed) == expected_closed[fifth]
        for sixth in sorted(closed):
            solutions, states = enumerate_rows(
                18, fixed=(*PREFIX, fifth, sixth), minima={109: 4}, ordered_fixed=True
            )
            if solutions:
                raise AssertionError((fifth, sixth, solutions))
            print(f"{fifth}, {sixth}: excluded in {states} states", flush=True)
        print(f"fifth row {fifth}: verified {len(closed)} further exclusions", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("fifths", metavar="FIFTH", type=int, nargs="+", choices=(67, 73, 121))
    verify(parser.parse_args().fifths)
