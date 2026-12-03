"""Disk-streamed exact leaf-mask frontier for the seven-leaf Fermat branch."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod
from sys import argv, stderr, stdout
from tempfile import TemporaryFile
import shutil

PROFILES = {
    13: ((5, 7, 13, 17, 19, 103, 617, 398581), F(19683, 16384), 8, 22, 1120000000000000000),
    19: ((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917), F(4782969, 4194304), 13, 34, 3000000000000000000),
}
profile = next((int(arg.split("=", 1)[1]) for arg in argv[4:] if arg.startswith("core=")), 13)
core, R, charge_cap, mixed_multiplier, lower_path_threshold = PROFILES[profile]
CORE = frozenset(core)
B = int(argv[1]) if len(argv) > 1 else 4000
K = int(argv[2]) if len(argv) > 2 else 82
LOW = R - F(1, 2**K)
assert K >= 82
assert B < 2**61
assert B <= 20000  # Bound the records retained in RAM.

with open(argv[3]) as file:
    next(file)
    allowed_tuples = [tuple(map(int, row.split())) for row in file if row.strip()]
fixed=tuple(map(int,(arg for arg in argv[4:] if arg.isdecimal())))
internal_max = charge_cap
for option in argv[4:]:
    if option.startswith("fourth="):
        cap=int(option.split("=")[1])
        allowed_tuples=[row for row in allowed_tuples if row[3]<=cap]
    if option.startswith("internal="):
        internal_max = int(option.split("=", 1)[1])
assert 0 <= internal_max <= charge_cap
if fixed:
    allowed_tuples=[row for row in allowed_tuples if row[1:1+len(fixed)]==fixed]
    assert allowed_tuples
    print("first leaves",(allowed_tuples[0][0],)+fixed,"leaf tuples",len(allowed_tuples),file=stderr,flush=True)
leaf_index = {
    p: 1 << i
    for i, p in enumerate(sorted({p for row in allowed_tuples for p in row if p <= B}))
}
processed_to_pending = defaultdict(list)
acceptable_masks = {0}
for row in allowed_tuples:
    processed = tuple(p for p in row if p <= B)
    pending = tuple(p for p in row if p > B)
    processed_to_pending[sum(leaf_index[p] for p in processed)].append(pending)
    for size in range(1,len(processed)+1):
        for part in combinations(processed,size):
            acceptable_masks.add(sum(leaf_index[p] for p in part))

prime_mask = bytearray(b"\x01") * (B + 1)
prime_mask[:2] = b"\0\0"
for p in range(2, isqrt(B)+1):
    if prime_mask[p]:
        prime_mask[p*p:B+1:p] = b"\0" * ((B-p*p)//p+1)
small_primes = [p for p in range(5,isqrt(B+1)+1) if p <= B and prime_mask[p]]

def factor_odd(n):
    factors = []
    for p in small_primes:
        if p*p > n:
            break
        if n%p == 0:
            n //= p
            if n%p == 0:
                return None
            factors.append(p)
    if n > 1:
        factors.append(n)
    return factors

def charge_of(p):
    z = p+1
    result = 0
    while z % 3 == 0:
        result += 1
        z //= 3
    return result

def path(p):
    return F(p+1,p-1)

@lru_cache(None)
def leaf_charge(mask):
    return sum(charge_of(p) for p, bit in leaf_index.items() if mask & bit)

components = {}
for p in range(5,B+1,2):
    if not prime_mask[p] or p in CORE:
        continue
    odd = p+1
    while odd%2 == 0:
        odd //= 2
    charge = 0
    while odd%3 == 0:
        charge += 1
        odd //= 3
    if charge > charge_cap:
        continue
    children = factor_odd(odd)
    if children is None or any(q not in components for q in children):
        continue
    leaves = 0
    gain = F(p+1,p)
    for q in children:
        lc,c,g = components[q]
        if leaves & lc:
            break
        leaves |= lc
        charge += c
        gain *= g
    else:
        if not leaves:
            leaves = leaf_index.get(p,0)
        if (leaves in acceptable_masks and leaves and charge <= charge_cap and gain < R
                and (internal_max == charge_cap or charge - leaf_charge(leaves) <= internal_max)):
            components[p] = (leaves,charge,gain)

print("cutoff", B, "rooted components", len(components), flush=True)
pool = [(p,*data) for p,data in components.items()]
entries = [defaultdict(list) for _ in range(3)]
entries[0][0,0] = [(F(1),())]
for p,leaf,c,g in pool:
    entries[1][leaf,c].append((g,(p,)))
for i,(p,l,c,g) in enumerate(pool):
    for q,m,d,h in pool[i+1:]:
        if l&m or l|m not in acceptable_masks or c+d > charge_cap or g*h >= R:
            continue
        if internal_max < charge_cap and c+d-leaf_charge(l|m) > internal_max:
            continue
        entries[2][l|m,c+d].append((g*h,(p,q)))
for n in (1,2):
    print("records", n, sum(map(len,entries[n].values())), flush=True)
for groups in entries:
    for group in groups.values():
        group.sort()
axes = [{key: tuple(record[0] for record in group) for key,group in groups.items()}
        for groups in entries]


COUNT_ONLY = 'count' in argv[4:]
checkpoint = TemporaryFile(mode='w+t') if not COUNT_ONLY else None
count=0
alternatives=0
by_width=defaultdict(int)
tail=path(B+1)
assert tail**7<LOW

@lru_cache(None)
def charge_of(p):
    z=p+1
    result=0
    while z % 3 == 0:
        result+=1
        z//=3
    return result


@lru_cache(None)
def leaf_names(mask):
    return tuple(p for p,m in leaf_index.items() if mask&m)


@lru_cache(None)
def pending_caps(mask,budget):
    return tuple(sorted((
        (prod(path(p) for p in row), row, sum(charge_of(p) for p in row))
        for row in processed_to_pending[mask]
        if sum(charge_of(p) for p in row)<=budget
    ),reverse=True))


@lru_cache(maxsize=25000)
def prime_candidate(p):
    if p<=B:
        return bool(prime_mask[p])
    if p<2 or p%2==0:
        return p==2
    return all(p%d for d in range(3,isqrt(p)+1,2))


@lru_cache(None)
def open_cap(p,budget):
    """First-parent cutoff with composite unary parents removed."""
    bound=min(lower_path_threshold+1,max(B+1,mixed_multiplier*p-1))
    for j in range(budget+1):
        m=p*3**j
        value=2*m
        while value<=B+1:
            value*=2
        while value-1<bound:
            q=value-1
            if q not in CORE and prime_candidate(q):
                bound=q
                break
            value*=2
    return path(bound)


def write_record(roots,mask,charge,gain,pending,refined):
    global count,alternatives
    names=leaf_names(mask)
    rows=[]
    for upper,row,cost in pending:
        tail_cap=prod(open_cap(p,charge_cap-charge-cost) for p in roots) if refined else tail**len(roots)
        if gain*upper*tail_cap>=LOW:
            rows.append(row)
    if not rows:
        return
    if checkpoint is not None:
        checkpoint.write(' '.join(map(str,roots))+' leaves '+' '.join(map(str,names))
                         +f' charge {charge} gain {gain} pending '
                         +';'.join(','.join(map(str,row)) for row in rows)+'\n')
    count+=1
    alternatives+=len(rows)
    by_width[len(roots)]+=1


for width in range(1,5):
    m=width//2
    n=width-m
    cutoff_upper=tail**width
    for (a,c),left in entries[m].items():
        for (b,d),right in entries[n].items():
            if a&b or c+d>charge_cap or a|b not in processed_to_pending:
                continue
            possible=pending_caps(a|b,charge_cap-c-d)
            if not possible:
                continue
            lower=LOW/(cutoff_upper*possible[0][0])
            axis=axes[n][b,d]
            for g,roots in left:
                lo=bisect_left(axis,lower/g)
                hi=bisect_left(axis,R/g)
                for h,others in right[lo:hi]:
                    if not roots or roots[-1]<others[0]:
                        write_record(roots+others,a|b,c+d,g*h,possible,True)
    print("width",width,"checkpoints",by_width[width],file=stderr,flush=True)

singles=defaultdict(list)
sizes=defaultdict(int)
for (mask,charge), records in entries[1].items():
    singles[mask].append((charge,records,axes[1][mask,charge]))
    sizes[mask]+=len(records)

@lru_cache(maxsize=64)
def pairs(a,b):
    buckets=defaultdict(list)
    for c,left,_ in singles[a]:
        for d,right,_ in singles[b]:
            if c+d>charge_cap:
                continue
            if internal_max < charge_cap and c+d-leaf_charge(a|b) > internal_max:
                continue
            for g,roots in left:
                for h,others in right:
                    if g*h<R:
                        buckets[c+d].append((g*h,roots+others))
    result=[]
    for charge,rows in buckets.items():
        rows.sort()
        result.append((charge,rows,tuple(row[0] for row in rows)))
    return result


def partitions(union,width):
    if width == 0:
        if not union:
            yield ()
        return
    if bin(union).count("1") < width:
        return
    pivot=union&-union
    available=union^pivot
    rest=available
    while True:
        block=pivot|rest
        if sizes[block]:
            for remaining in partitions(union^block,width-1):
                yield (block,)+remaining
        if rest==0:
            break
        rest=(rest-1)&available


def joined_records(group_choices,lower):
    length=len(group_choices)
    minima=[F(1)]*(length+1)
    maxima=[F(1)]*(length+1)
    for i in range(length-1,-1,-1):
        axis=group_choices[i][2]
        minima[i]=minima[i+1]*axis[0]
        maxima[i]=maxima[i+1]*axis[-1]

    def rec(i,scale,roots):
        if i==length:
            yield scale,tuple(sorted(roots))
            return
        _, records, axis = group_choices[i]
        lo=bisect_left(axis,lower/(scale*maxima[i+1]))
        hi=bisect_left(axis,R/(scale*minima[i+1]))
        for g, local in records[lo:hi]:
            yield from rec(i+1,scale*g,roots+local)

    yield from rec(0,F(1),())


for width in (5,6,7):
    cutoff_upper=tail**width
    for union in processed_to_pending:
        for masks in partitions(union,width):
            ordered=sorted(masks,key=lambda m:(sizes[m],m))
            tables=[]
            if width%2:
                tables.append(singles[ordered[0]])
                ordered=ordered[1:]
            tables.extend(pairs(ordered[i],ordered[-i-1]) for i in range(len(ordered)//2))
            tables.sort(key=lambda t:sum(len(rows) for _,rows,_ in t))
            for chosen in product(*tables):
                charge=sum(item[0] for item in chosen)
                if charge>charge_cap:
                    continue
                possible=pending_caps(union,charge_cap-charge)
                if not possible:
                    continue
                lower=LOW/(cutoff_upper*possible[0][0])
                for gain,roots in joined_records(chosen,lower):
                    write_record(roots,union,charge,gain,possible,True)
    print("width",width,"checkpoints",by_width[width],file=stderr,flush=True)

print("prefix checkpoints",count,flush=True)
print("pending alternatives",alternatives,file=stderr,flush=True)
if checkpoint is not None:
    checkpoint.seek(0)
    shutil.copyfileobj(checkpoint, stdout)
