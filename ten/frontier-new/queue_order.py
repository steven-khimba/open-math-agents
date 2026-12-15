"""Best-first deletion with a verifiable threshold cut, using exact fractions."""
from fractions import Fraction
from heapq import heappop, heappush
from itertools import permutations
from math import prod

def defect(s):
    v=prod((Fraction(x+1,x) for x in s),start=Fraction(1,2))
    assert v<1
    return v.denominator-v.numerator

def solve(rows):
    root=tuple(sorted(rows))
    heap=[(defect(root),len(root),root)]
    parent={root:None}
    peak=0
    expanded=set()
    while heap:
        value,_,s=heappop(heap)
        if value>peak:
            peak=value
            cut=expanded.copy()
        if not s:
            path=[]
            while parent[s] is not None:
                p=parent[s]
                path.append(next(iter(set(p)-set(s))))
                s=p
            assert max(defect(path[:i]) for i in range(len(path)+1))==peak
            assert root in cut or defect(root)>=peak
            assert () not in cut
            for t in cut:
                for i in range(len(t)):
                    u=t[:i]+t[i+1:]
                    assert u in cut or defect(u)>=peak
            return peak,path,len(expanded),len(cut)
        expanded.add(s)
        for i in range(len(s)):
            child=s[:i]+s[i+1:]
            if child not in parent:
                parent[child]=s
                heappush(heap,(defect(child),len(child),child))

if __name__=='__main__':
    for s,target in [([3],1),([3,5],1),([5,9],2),([3,5,7,13],3),
                     ([3,7,11,13,19,37,79,109,157,313,625],2389),
                     ([7,41,81],17),([41,49,81,125],89)]:
        result=solve(s)
        assert result[0]==target
        if len(s)<6:
            assert min(max(defect(p[:i]) for i in range(len(s)+1))
                       for p in permutations(s))==target
        print(s,result)
