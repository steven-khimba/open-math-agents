"""Replay pure gaps and measure the resulting prime-transfer exclusion intervals."""

from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


# Endpoints in thousandths. Both searches certify half-open pure gaps.
LOW_GAPS = (
    (1001, 1007), (1009, 1032), (1034, 1040), (1042, 1049), (1050, 1051),
    (1052, 1057), (1060, 1142), (1144, 1147), (1149, 1151), (1153, 1157),
    (1158, 1179), (1184, 1185), (1188, 1189), (1193, 1194), (1197, 1199),
    (1203, 1204), (1212, 1213), (1218, 1230), (1232, 1240), (1245, 1252),
    (1253, 1254), (1255, 1270), (1273, 1280), (1287, 1291), (1297, 1301),
    (1307, 1308), (1309, 1314),
)
PURE_GAPS = LOW_GAPS + (
    (1319, 1333), (1334, 1336), (1339, 1340), (1341, 1343), (1346, 1347),
    (1352, 1361), (1362, 1363), (1365, 1372), (1373, 1374), (1375, 1376),
    (1386, 1387), (1421, 1428), (1432, 1433), (1435, 1436), (1446, 1447),
    (1456, 1459), (1470, 1471), (1479, 1480), (1481, 1488), (1489, 1500),
    (1504, 1513), (1516, 1523), (1525, 1526), (1552, 1554), (1567, 1568),
    (1859, 1860),
)
NO_THREE_GAPS = LOW_GAPS + ((1319, 2000),)
MINIMUM_TRANSFER = 10_000


def union(intervals):
    result = []
    for lower, upper in sorted(intervals):
        lower, upper = max(Fraction(1), lower), min(Fraction(2), upper)
        if lower >= upper:
            continue
        # Open intervals that touch do not include their common endpoint.
        if result and lower < result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], upper))
        else:
            result.append((lower, upper))
    return result


def intersection(left, right):
    return [(max(a, c), min(b, d)) for a, b in left for c, d in right
            if max(a, c) < min(b, d)]


def prime_transfer_intervals():
    inflation = Fraction(MINIMUM_TRANSFER, MINIMUM_TRANSFER - 1)

    def scaled(gaps, scale):
        return union([(Fraction(1), scale)] +
                     [(scale * inflation * Fraction(a, 1000), scale * Fraction(b, 1000))
                      for a, b in gaps])

    all_shapes = scaled(PURE_GAPS, Fraction(1))
    isolated_three = scaled(NO_THREE_GAPS, Fraction(4, 3))
    fixed_two_vertex_chain = scaled(NO_THREE_GAPS, Fraction(8, 5))
    return union(all_shapes + intersection(isolated_three, fixed_two_vertex_chain))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='List exact open mantissa intervals')
    args = parser.parse_args()
    verify_gap = run_path(str(Path(__file__).with_name('erdos1052-pure-prime-layer-gap.py')))[
        'verify_gap'
    ]
    total = 0
    for gaps, omit_three in ((PURE_GAPS, False), (NO_THREE_GAPS, True)):
        for a, b in gaps:
            count, _ = verify_gap(Fraction(a, 1000), Fraction(b, 1000), omit_three=omit_three)
            total += count
        print(f'Certified {len(gaps)} pure gaps, omit_three={omit_three}')
    intervals = prime_transfer_intervals()
    length = sum((b - a for a, b in intervals), Fraction(0))
    assert length == Fraction(39_646_883, 49_995_000)
    print(f'{total:,} states. Prime-transfer exclusion length: {length} ({float(length):.2%})')
    if args.list:
        for lower, upper in intervals:
            print(f'({lower}, {upper})')


if __name__ == '__main__':
    main()
