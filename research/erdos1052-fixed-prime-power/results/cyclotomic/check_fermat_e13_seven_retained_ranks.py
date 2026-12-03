"""Rebuild exact leaf-rank cuts and solver inputs for the e=13 seven-leaf branch."""

from collections import Counter
from fractions import Fraction as F
from sys import argv

R = F(19683, 16384)
TERMINAL_FLOOR = 84657701406932872530
A, C = (11, 23, 31), (11, 31, 47)
THREE = {A: (10, 16, 19, 22, 22, 27, 28), C: (11, 16, 23, 23, 29, 29, 32)}
FOUR = {A: (20, 20, 28, 30, 34, 40, 46), C: (20, 24, 28, 36, 40, 42, 50)}
FIVE = {A: (30, 30, 36, 40, 44, 50, 56), C: (30, 36, 40, 48, 52, 52, 56)}
GAMMA = {1: F(2), 2: F(13, 8), 3: F(5, 4), 4: F(29, 16)}


def charge(p):
    z, result = p + 1, 0
    while z % 3 == 0:
        z //= 3
        result += 1
    return result


def gamma(p):
    return F(3, 2) if p % 3 == 2 else GAMMA[p % 5]


def survives(row, rank, table):
    removed = row[rank:]
    cap = 8 - sum(map(charge, removed))
    if cap < sum(map(charge, row[:rank])):
        return False
    loss = R * (sum(gamma(p) / (p - 1) for p in removed)
                + F(1, TERMINAL_FLOOR)) + F(1, 2**128)
    return loss >= F(1, 2**table[row[:3]][cap - 2])


def report(rows, label):
    print(label, len(rows))
    for row in rows:
        print(*row)


def counts(rows):
    hist = Counter(row[:3] for row in rows)
    return hist[A], hist[C]


def starter(shape):
    print("cutoff 1 rooted components 0")
    print("records 1 0")
    print("records 2 0")
    print("prefix checkpoints 1")
    print(" leaves  charge 0 gain 1 pending " + ",".join(map(str, shape)))


def split_frontier(path, shape):
    with open(path) as source:
        header = [next(source).strip() for _ in range(4)]
        rows = []
        for line in source:
            names = tuple(map(int, line.split(" leaves ", 1)[1].split(" charge ", 1)[0].split()))
            if names[:3] == shape:
                rows.append(line.rstrip("\n"))
    assert len(rows) == {A: 5299, C: 2900}[shape]
    print(*header[:3], ("prefix checkpoints " + str(len(rows))), *rows, sep="\n")


def project_envelope(path, mode):
    with open(path) as source:
        next(source)
        rows = [tuple(map(int, line.split())) for line in source if line.strip()]
    initial = [row for row in rows if row[:3] in THREE and row[3] <= 169869311]
    assert counts(initial) == (19524, 16591)
    three = [row for row in initial if survives(row, 3, THREE)]
    assert counts(three) == (17075, 14356)
    assert max(row[3] for row in three) == 786431
    if mode == "four-tuples":
        prefixes = sorted({row[:4] for row in three})
        assert len(prefixes) == 51
        report(prefixes, "first four tuples")
        return
    four = [row for row in three if survives(row, 4, FOUR)]
    assert counts(four) == (15943, 13657)
    assert tuple(max(row[4] for row in four if row[:3] == shape) for shape in (A, C)) == (
        2**31 - 1, 824633720831,
    )
    if mode in ("charge7", "charge8"):
        cost = int(mode[-1])
        selected = [row for row in four if sum(map(charge, row)) == cost]
        assert len(selected) == {7: 8746, 8: 11381}[cost]
    elif mode.startswith("five-"):
        shape = {"five-A": A, "five-C": C}[mode]
        prefixes = sorted({row[:5] for row in four if row[:3] == shape})
        assert len(prefixes) == {A: 319, C: 331}[shape]
        report(prefixes, "first five tuples")
        return
    elif mode in ("remaining", "remaining-forward", "remaining-lift"):
        selected = [row for row in four if sum(map(charge, row)) <= 6]
        assert counts(selected) == (5107, 4366)
        selected = [row for row in selected if survives(row, 5, FIVE)]
        assert counts(selected) == (4769, 4203)
        assert tuple(max(row[5] for row in selected if row[:3] == shape) for shape in (A, C)) == (
            26388279066623, 79164837199871,
        )
        if mode in ("remaining-forward", "remaining-lift"):
            selected = [
                row for row in selected
                if (row[6] != 2**61 - 1 or row[5] <= 524287)
                and (row[6] != 3 * 2**55 - 1 or row[5] < 2**31 - 1)
            ]
            assert counts(selected) == (3693, 3043)
        if mode == "remaining-lift":
            selected = [
                row for row in selected
                if charge(row[6]) <= 1
                and (row[6] != 3 * 2**55 - 1 or row[5] <= 524287)
            ]
            assert counts(selected) == (3015, 2442)
    else:
        assert mode == "seven-tuples"
        selected = four
    report(selected, "seven leaf tuples")


if __name__ == "__main__":
    mode = argv[1]
    shapes = {"A": A, "C": C}
    if mode == "starter":
        starter(shapes[argv[2]])
    elif mode == "split-four":
        split_frontier(argv[2], shapes[argv[3]])
    else:
        project_envelope(argv[2], mode)
