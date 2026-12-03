"""Write the original 70 high-slice residual tuples for the rank-cut replay."""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

from check_q3_e19_t2_prime_leaves import leaf_charge, survives_compositeness_tests

GROUPS = (
    (4620, (3, 4, 8, 11, 12, 15, 17, 18, 19, 22, 24, 25, 27, 28)),
    (4624, (0, 4, 7, 8, 11, 13, 14, 15, 18, 20, 21, 23, 24)),
    (4629, (9, 15, 19)),
    (4687, (4, 14, 20, 24)),
    (5129, (0, 3, 6, 11, 12, 16, 20, 21, 23, 28, 30, 31, 33, 34)),
    (5136, (4, 5, 9, 13, 14, 16, 21, 23, 24, 26, 27)),
    (5230, (4, 5, 9, 13, 14, 16, 21, 23, 24, 26, 27)),
)


def main(source):
    text = source.read_bytes()
    assert sha256(text).hexdigest() == "b72c4d8ee2b625cc494e5e1b6debe5499439763e2ff7b307f8c75ef2a45252e4"
    rows = [line.split() for line in text.decode().splitlines()]
    assert len(rows) == 22258 and sum(len(options) for _, options in GROUPS) == 70
    target = Fraction(9034497, 8388608)
    for bits in (40, 48, 55, 64):
        assert Fraction(1, 2**128) + 18*target/(2**(bits+5)-1) < Fraction(1, 2**bits)
    assert Fraction(1, 2**128) + 10*target/(2**59-1) < Fraction(1, 2**55)
    mersenne61 = 2**61 - 1
    charge_bounds = (
        (4, 2**78, 75),
        (4, 2**58, 55),
        (2, mersenne61, 59),
        (1, mersenne61, 60),
        (3, 2**63, 60),
        (5, 2**59, 55),
        (3, 2**73, 70),
    )
    for paths, threshold, bits in charge_bounds:
        loss = Fraction(3*paths, 2) * target/(threshold-1)
        assert Fraction(1, 2**128) + loss < Fraction(1, 2**bits)
    for group, indices in GROUPS:
        row = rows[group]
        assert row[0] == "8" and max(indices) < int(row[9])
        retained_charge = sum(leaf_charge(int(p)) for p in row[1:9])
        if group in (4620, 4624, 4629, 4687):
            assert retained_charge == 8
        columns = row[:9] + [str(len(indices))]
        for k in indices:
            choice = row[10+3*k:13+3*k]
            assert retained_charge + int(choice[1]) >= 7
            if group in (4629, 4687):
                assert int(choice[1]) == 0
            if group == 4629:
                p = int(choice[0])
                assert p >= mersenne61 and p % 3 == 1
                assert not any(survives_compositeness_tests((p << b)-1) for b in range(1, 13, 2))
            columns.extend(choice)
        print(*columns)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
