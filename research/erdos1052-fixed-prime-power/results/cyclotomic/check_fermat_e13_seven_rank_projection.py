"""Rebuild the four retained-three prefixes for the large fourth-leaf cut."""

from sys import argv

M31,M61=2**31-1,2**61-1
shape=(11,31,47)
factors={37:223,41:13367,43:431,47:2351,53:6361,59:179951}
assert all(1<d<2**b-1 and (2**b-1)%d==0 for b,d in factors.items())

upper_divisors={
    (47,8):7,(48,7):107857,(48,8):5,(49,7):29,(50,6):5,(51,6):7,
    (52,5):13,(53,4):1607,(53,5):5,(54,4):137,(55,3):5,(56,2):7,
    (56,3):11,(57,2):17,(58,1):23,(59,1):19,(60,0):3,
}
for b in range(1,62):
    for j in range(9):
        p=2**b*3**j-1
        if 2**59<p<=2**61 and (b,j)!=(61,0):
            d=upper_divisors[b,j]
            assert 1<d<p and p%d==0
for m,d in ((2,37),(4,3),(6,5),(8,7),(12,11),(16,3)):
    assert (m*M61-1)%d==0


with open(argv[1]) as file:
    next(file)
    envelope=[tuple(map(int,line.split())) for line in file if line.strip()]

def charge(p):
    z,result=p+1,0
    while z%3==0:
        z//=3
        result+=1
    return result

pending=[]
for tup in envelope:
    if tup[:3]!=shape or tup[3]<=2**29 or tup[3]>2**31:
        continue
    if M31 in tup[3:] and M61 in tup[3:] and sum(map(charge,tup[3:]))==2:
        pending.append(tup[3:])
assert len(pending)==6
assert all(row[0]==M31 and row[-1]==M61 for row in pending)

with open(argv[2]) as file:
    lines=[line.strip() for line in file]
assert lines[-1].startswith("Cutoff 1073741824 gap bits 27")
assert lines[-1].endswith("unfinished 5")
rows=[]
for line in lines:
    if not line.startswith("Unresolved"):
        continue
    _, rest=line.split(" fixed ",1)
    leaves,rest=rest.split(" open ",1)
    if tuple(map(int,leaves.split()))!=shape:
        continue
    roots,rest=rest.split(" remaining charge ",1)
    remaining,gain=rest.split(" gain ",1)
    rows.append((roots,leaves,6-int(remaining),gain))
assert len(rows)==4
print("cutoff",2**30,"rooted components",0)
print("records 1 0")
print("records 2 0")
print("prefix checkpoints",len(rows))
tails=";".join(",".join(map(str,row)) for row in pending)
for roots,leaves,spent,gain in rows:
    print(roots,"leaves",leaves,"charge",spent,"gain",gain,"pending",tails)

remaining_shapes={(23,31),(23,47),(31,47)}
assert max(row[3] for row in envelope if row[1:3] in remaining_shapes and row[3]<=2**29)==169869311
