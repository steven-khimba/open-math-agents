"""A long interval without markers. Search in relative word coordinates."""
from functools import lru_cache
from itertools import product, groupby
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")

m=225
R=1<<31
H=1<<147
counts=Counter()
patterns=Counter()
types=Counter()
qs=[q for q in range(3,62,2) if all(q%p for p in range(2,q))]
# Normalise each old prefix z to (1+z)/2^m. The initial ones
# exclude every power of two in this coordinate.
full=tuple((1<<q)-1 for q in qs)
init=tuple(u-sum(1<<v for v in {pow(2,j,q) for j in range(q-1)}) for q,u in zip(qs,full))
@lru_cache(maxsize=200000)
def extend(arm,j):
    w,last,masks=arm
    if (j-last)%4!=1:return None
    r=[]
    for a,q,u in zip(masks,qs,full):
        bit=1<<((1+w)%q)
        if not (a & ~bit):return None
        r.append((u if j-last>=48 else a)&~bit)
    return (w+(1<<j),j,tuple(r))

def run(row,j,paid):
    counts[j]+=1
    if j==225:
        k=0
        for w,_,_ in row:
            if w>>90&((1<<61)-1):
                assert (w+1)%(1<<151)==0
                k+=1
        assert sum(1+w%H for w,_,_ in row)==R+k*H
        types[k]+=1
    if j==319:
        shapes=[]
        for w,_,_ in row:
            shape=tuple(len(list(g)) for _,g in groupby(format(w,'0319b')[::-1]))
            assert w&1
            shapes.append(shape)
        assert sum(s[:2]==(31,256) and 3<=len(s)<=4 and s[2]>=29 for s in shapes)==1
        assert sum(s[0]>=316 for s in shapes)==3
        patterns[tuple(sorted(shapes))]+=1
        return
    c=[1+w for w,_,_ in row]
    carry=sum(c)-R
    if j>=m:
        # X(R-s)+X^2 Q=0
        Q=sum(c[i]*c[k] for i in range(4) for k in range(i))-R*sum(c)
        carry-=Q<<m
    assert carry%(1<<j)==0
    par=(carry>>j)&1
    items=[extend(a,j) for a in row]
    choices=[]
    for i,(_,last,_) in enumerate(row):
        opts=[]
        if j-last!=5 or not paid:opts.append(0)
        if items[i]:opts.append(1)
        if not opts:return
        choices.append(opts)
    for bits in product(*choices):
        if sum(bits)%2!=par:continue
        if any(c[i]==c[i+1] and bits[i]<bits[i+1] for i in range(3)):continue
        nextpaid=paid+sum(not bits[i] and j-row[i][1]==5 for i in range(4))
        if nextpaid<=1:
            run(tuple(items[i] if v else row[i] for i,v in enumerate(bits)),j+1,nextpaid)

run(((0,-1,init),)*4,0,0)
for j in range(320): print(j,counts[j])
assert sum(counts.values())==143638 and counts[225]==873 and counts[319]==11
assert pow(2,10,11)==1 and all(pow(2,k,11)!=1 for k in range(1,10))
print("prefix classes",sorted(types.items()))
for p,n in sorted(patterns.items()):print("runs",p,n)
