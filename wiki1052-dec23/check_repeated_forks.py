"""Finite graph checks of the list decomposition in RepeatedForks."""
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")

def check(n,edges):
    out=[set() for _ in range(n+1)]
    for x,y in edges:
        out[x].add(y)
    reach={0}
    for _ in range(n):
        reach.update(set().union(*(out[x] for x in reach)))
    marked={x for x in reach if len(out[x])>=2}|{0}
    seen=marked.copy()
    starts=set().union(*(out[x] for x in marked))
    marks=marked|starts
    cycle=False
    for v in sorted(starts):
        visited=set()
        while v not in seen:
            seen.add(v)
            visited.add(v)
            if not out[v]:
                break
            v,=out[v]
        else:
            cycle|=v in visited
            marks.add(v)
    assert seen==reach
    kept={(x,y) for x,y in edges if x in reach-marks and y not in marks}
    first={y for x,y in kept}
    last={x for x,y in kept}
    assert len(kept)==len(first)==len(last)
    for x,y in edges:
        if x in reach and (x,y) not in kept:
            assert x not in last and y not in first
    reached=reach-first
    for _ in range(n):
        reached.update({y for x,y in kept if x in reached})
    assert reached==reach
    return cycle,len(kept),len(reach)-1-len(kept)

n=4
possible=[(x,y) for x,y in permutations(range(n+1),2) if y]
cycles=links=paths=0
for mask in range(1<<len(possible)):
    res=check(n,[e for j,e in enumerate(possible) if mask>>j&1])
    cycles+=res[0]
    links+=res[1]
    paths+=res[2]
print(1<<len(possible),'graphs;',cycles,'repeat traces;',links,'internal links;',paths,'lists')
