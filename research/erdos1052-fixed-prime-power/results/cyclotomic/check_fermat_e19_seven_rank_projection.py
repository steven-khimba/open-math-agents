"""Generate and check rank- and charge-dependent projections of seven-leaf tuples."""

from collections import Counter
from fractions import Fraction
from pathlib import Path
import subprocess
from sys import argv

TARGET = Fraction(4782969, 4194304)
CUTOFF = 3000000000000000000
NEUTRAL_CAPS = {
    1: Fraction(2),
    2: Fraction(13, 8),
    3: Fraction(5, 4),
    4: Fraction(29, 16),
}


def charge(p):
    z = p + 1
    n = 0
    while z % 3 == 0:
        n += 1
        z //= 3
    return n


def path_loss(p):
    coefficient = Fraction(3, 2) if p % 3 == 2 else NEUTRAL_CAPS[p % 5]
    return TARGET * coefficient / (p - 1)


def write_frontier(frontier, prefixes):
    with frontier.open("w") as out:
        print("cutoff 1 rooted components 0", "records 1 0", "records 2 0",
              f"prefix checkpoints {len(prefixes)}", sep="\n", file=out)
        for prefix in prefixes:
            print(" leaves  charge 0 gain 1 pending " + ",".join(map(str, prefix)), file=out)



def write_tuples(path, label, rows):
    with path.open("w") as out:
        print(label, file=out)
        for row in rows:
            print(*row, file=out)

def replay(solver, frontier, idx, cap, bit, leaf_cap):
    args = (frontier, CUTOFF, bit, idx, idx + 1, leaf_cap, cap, 19)
    result = subprocess.run([solver, *map(str, args)], capture_output=True, text=True)
    if result.returncode not in (0, 1):
        raise RuntimeError(result.stderr)
    return result.returncode == 0


def project(rows, rank, max_bit, solver, work):
    budgets = {}
    for row in rows:
        budgets.setdefault(row[:rank], set()).add(13 - sum(map(charge, row[rank:])))
    frontier = work / f"retained-{rank}.frontier"
    prefixes = sorted(budgets)
    write_frontier(frontier, prefixes)
    bits = {}
    for idx, prefix in enumerate(prefixes):
        for cap in sorted(budgets[prefix]):
            left, right = 0, max_bit + 1
            while right - left > 1:
                mid = (left + right) // 2
                if replay(solver, frontier, idx, cap, mid, prefix[-1]):
                    right = mid
                else:
                    left = mid
            if right <= max_bit:
                bits[prefix, cap] = right

    retained = []
    for row in rows:
        budget = 13 - sum(map(charge, row[rank:]))
        bit = bits.get((row[:rank], budget))
        loss = Fraction(1, 2**128) + sum(map(path_loss, row[rank:]))
        if bit is None or loss >= Fraction(1, 2**bit):
            retained.append(row)
    with (work / f"rank-{rank}-gaps.txt").open("w") as out:
        for (prefix, cap), bit in bits.items():
            print(*prefix, cap, bit, file=out)
    write_tuples(work / f"rank-{rank}-tuples.txt", f"Seven-leaf tuples after rank {rank}", retained)
    if rank == 4:
        for cap in (11, 12, 13):
            rows_at_cap = (r for r in retained if sum(map(charge, r)) == cap)
            write_tuples(work / f"charge-{cap}-tuples.txt", f"Leaf charge {cap}", rows_at_cap)
    if rank == 5:
        residual = (r for r in retained if sum(map(charge, r)) <= 10)
        write_tuples(work / "residual-tuples.txt", "Leaf charge at most ten", residual)
    charge_counts = Counter(sum(map(charge, row)) for row in retained)
    print("rank", rank, "tuples", len(rows), "to", len(retained), "next leaf at most",
          max(row[rank] for row in retained), "charges", sorted(charge_counts.items()), flush=True)
    return retained


if __name__ == "__main__":
    envelope, solver, work = Path(argv[1]), argv[2], Path(argv[3])
    work.mkdir(parents=True, exist_ok=True)
    with envelope.open() as source:
        next(source)
        rows = [tuple(map(int, line.split())) for line in source if line.strip()]
    maximum_rank = int(argv[4]) if len(argv) > 4 else 4
    for rank, max_bit in ((3, 28), (4, 43), (5, 58)):
        if rank <= maximum_rank:
            rows = project(rows, rank, max_bit, solver, work)
