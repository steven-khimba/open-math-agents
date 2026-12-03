"""Disk-streamed exact leaf-mask frontier for the five-leaf Fermat branch."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod
from sys import argv, stdout
from tempfile import TemporaryFile
import shutil

PROFILES = {
    13: ((5, 7, 13, 17, 19, 103, 617, 398581), F(19683, 16384), 8, 52),
    19: ((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917), F(4782969, 4194304), 13, 60),
}
core, R, charge_cap, min_bits = PROFILES[int(argv[4]) if len(argv) > 4 else 13]
CORE = frozenset(core)
B = int(argv[1]) if len(argv) > 1 else 10000
K = int(argv[2]) if len(argv) > 2 else min_bits
LOW = R - F(1, 2**K)
assert K >= min_bits or ("projection" in argv[5:] and K > 0)
assert B < 2**53
assert B <= 10**5  # Keep the low join demonstrably bounded.

with open(argv[3]) as file:
    next(file)
    allowed_tuples = [tuple(map(int, row.split())) for row in file if row.strip()]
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
        if leaves in acceptable_masks and leaves and charge <= charge_cap and gain < R:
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
        entries[2][l|m,c+d].append((g*h,(p,q)))
for n in (1,2):
    print("records", n, sum(map(len,entries[n].values())), flush=True)
for groups in entries:
    for group in groups.values():
        group.sort()
axes = [{key: tuple(record[0] for record in group) for key,group in groups.items()}
        for groups in entries]

# Never keep the emitted frontier in RAM.
checkpoint = TemporaryFile(mode="w+t")
count = 0
tail = path(B+1)
assert tail**5 < LOW

def leaf_names(mask):
    return tuple(p for p,m in leaf_index.items() if mask&m)

def write_record(roots, mask, charge, gain, pending):
    global count
    names = leaf_names(mask)
    checkpoint.write(" ".join(map(str,roots)) + " leaves " + " ".join(map(str,names))
                     + f" charge {charge} gain {gain} pending "
                     + ";".join(",".join(map(str,branch)) for branch in pending) + "\n")
    count += 1

for width in range(1,5):
    m = width//2
    n = width-m
    cutoff_upper = tail**width
    for (a,c), left in entries[m].items():
        for (b,d),right in entries[n].items():
            if a&b or c+d > charge_cap:
                continue
            possible = processed_to_pending.get(a|b)
            if not possible:
                continue
            allowed = [
                (pending, prod(path(p) for p in pending))
                for pending in possible
                if c+d+sum(charge_of(p) for p in pending) <= charge_cap
            ]
            if not allowed:
                continue
            lower = LOW/(cutoff_upper*max(value for _,value in allowed))
            right_axis = axes[n][b,d]
            for g,roots in left:
                lo = bisect_left(right_axis,lower/g)
                hi = bisect_left(right_axis,R/g)
                for h,others in right[lo:hi]:
                    if roots and roots[-1] >= others[0]:
                        continue
                    pending = tuple(row for row,upper in allowed if g*h*cutoff_upper*upper >= LOW)
                    if pending:
                        write_record(roots+others,a|b,c+d,g*h,pending)

# When five slots are open, exactly five leaves have been
# processed and all five components are one-leaf chains.
# Partition the five leaf labels, rather than prime values,
# into a singleton and two pairs, so each join is unique.
size_by_mask = defaultdict(int)
by_mask = [defaultdict(list) for _ in range(3)]
for width in (1,2):
    for key, values in entries[width].items():
        mask, charge = key
        by_mask[width][mask].append((charge, values, axes[width][key]))
        if width == 1:
            size_by_mask[mask] += len(values)

lower = LOW/tail**5
for union,pending_set in processed_to_pending.items():
    if () not in pending_set:
        continue
    masks = sorted((m for m in leaf_index.values() if m&union),key=lambda m: (size_by_mask[m],m))
    assert len(masks) == 5
    singleton = masks[0]
    left = masks[1]|masks[4]
    right = masks[2]|masks[3]
    for e, singletons, _ in by_mask[1][singleton]:
        for c, left_pairs, _ in by_mask[2][left]:
            for d, right_pairs, axis in by_mask[2][right]:
                if e+c+d > charge_cap:
                    continue
                for gs,sroot in singletons:
                    for gl,lroots in left_pairs:
                        scale = gs*gl
                        lo = bisect_left(axis, lower/scale)
                        hi = bisect_left(axis, R/scale)
                        for gr,rroots in right_pairs[lo:hi]:
                            write_record(tuple(sorted(sroot+lroots+rroots)), union,
                                         e+c+d, scale*gr, ((),))
print("prefix checkpoints",count,flush=True)
checkpoint.seek(0)
shutil.copyfileobj(checkpoint, stdout)
