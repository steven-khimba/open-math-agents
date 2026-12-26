"""Exhaustive small directed graphs. Decoder sees graph, seeds and bits only."""
from itertools import product, permutations
from math import prod
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()
vertices=(3,5,7,11)
pairs=list(permutations(vertices,2))

def walk(graph,roots,domain=None,code=None):
    seen=set(roots)
    accepted=set(roots)
    todo=sorted(roots)
    bits=[]
    while todo:
        q=todo.pop(0)
        for r in sorted(graph[q]-seen):
            seen.add(r)
            keep=r in domain if domain is not None else code[len(bits)]
            bits.append(keep)
            if keep:
                accepted.add(r)
                todo.append(r)
    if code is not None: assert bits==code
    return accepted,bits,seen

for mask in range(1<<len(pairs)):
    graph={q:set() for q in vertices}
    for i,(q,r) in enumerate(pairs):
        if (mask>>i)&1: graph[q].add(r)
    signatures={}
    for flags in product((False,True),repeat=len(vertices)):
        A={q for q,flag in zip(vertices,flags) if flag}
        reach={q:walk(graph,{q},A)[0] for q in A}
        src=set()
        rep=set()
        for q in A:
            comp={r for r in A if r in reach[q] and q in reach[r]}
            if q!=min(comp) or any(q in reach[r] for r in A-comp): continue
            (src if len(comp)==1 else rep).add(q)
        assert src==A-set().union(*(graph[q] for q in A))
        assert prod(rep)**2*prod(src)<=prod(A)
        roots=rep|src
        B,bits,seen=walk(graph,roots,A)
        assert A==B==walk(graph,roots,code=bits)[0]
        outside=set().union(*(graph[q] for q in A))-A
        assert bits.count(False)==len(outside) and bits.count(True)==len(A-roots)
        sig=(prod(rep),prod(src),tuple(bits))
        assert sig not in signatures
        signatures[sig]=A
        counts["support cases"]+=1
        counts["nontrivial source component"]+=bool(rep)
        counts["outside and cycle source"]+=bool(rep and outside)
    counts["graphs"]+=1
print(dict(counts))
