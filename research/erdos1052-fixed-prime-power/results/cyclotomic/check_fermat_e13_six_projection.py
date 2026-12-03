"""Project exact-six supports with a very large sixth leaf to five-leaf endpoints."""

from sys import argv

CUTOFF = 2**54

with open(argv[1]) as file:
    stage = [line.strip() for line in file]
assert stage[-1].startswith(f"Cutoff {CUTOFF} gap bits 52 rows 0 86113 nodes ")
assert stage[-1].endswith("unfinished 15")

with open(argv[2]) as file:
    next(file)
    allowed = {}
    for line in file:
        row = tuple(map(int,line.split()))
        assert len(row) == 6
        if row[-1] > CUTOFF:
            allowed.setdefault(row[:-1], []).append(row[-1])

rows = []
for line in stage:
    if not line.startswith("Unresolved"):
        continue
    _, rest = line.split(" leaves ",1)
    leaves, rest = rest.split(" open ",1)
    roots, rest = rest.split(" remaining charge ",1)
    remaining, gain = rest.split(" gain ",1)
    pending = allowed.get(tuple(map(int,leaves.split())),[])
    if pending:
        rows.append((roots,leaves,8-int(remaining),gain,pending))
assert len(rows) == 15
assert {p for _,_,_,_,pending in rows for p in pending} == {108086391056891903}
print("cutoff", CUTOFF, "rooted components", 0)
print("records 1 0")
print("records 2 0")
print("prefix checkpoints",len(rows))
for roots,leaves,spent,gain,pending in rows:
    print(roots,"leaves",leaves,"charge",spent,"gain",gain,
          "pending",";".join(map(str,pending)))
