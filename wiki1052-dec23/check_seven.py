"""Verify the earlier 73 tests, then both one-exception lists."""
from ast import literal_eval
from pathlib import Path
from math import prod
from sympy import factorint
from check_nineteen import prime, first, simple, clash, lucas

def lines(name):
    return Path(__file__).with_name(name+'.txt').read_text().splitlines()

def verify(name,J):
    pool=[]
    masks=[]
    available=3*73**J
    for line in lines(name+'_paths'):
        d,h,paths=line.split(' ',2)
        d,h=int(d),int(h)
        left,right=literal_eval(paths.replace('] [','],['))
        p=left[0]
        assert d>0 and available%d==0 and p==4*d*h+1 and prime(p)
        assert p>73 and p not in pool
        first(d,p)
        if right:
            assert right[0]==p
            clash(p,left[1:],right[1:])
        else:
            assert name=='occupied'
            for x,q in zip(left,left[1:-1]):
                assert q>5
                simple(x,q)
            q=left[-1]
            # Known suppliers of 19, 37 and 73 are 37, 73 and 3.
            assert q in (19,37,73) and left[-2]!={19:37,37:73,73:3}[q]
            assert (left[-2]+1)%q==0
        pool.append(p)
        masks.append(0)
        available*=p
    roots=len(pool)
    for line in lines(name+'_seven'):
        t,j,h,*indices=map(int,line.split())
        assert t in (1,3) and 0<=j<=J and 1<=h<=20000
        assert len(indices)==len(set(indices)) and all(0<=i<len(pool) for i in indices)
        factors=[73]*j+[pool[i] for i in indices]+([3] if t==3 else [])
        d=prod(factors)
        p=4*d*h+1
        assert p>73 and p not in pool and p%7==6
        small=[int(q) for q,v in factorint(4*h).items() for _ in range(v)]
        assert all(prime(q) for q in small)
        lucas(p,factors+small)
        first(d,p)
        if name=='large' and len(pool)==5:
            clash(p,[7],[1621,811,7])
            mask=0
        else:
            mask=1<<len(pool)
        for i in indices:
            mask |= masks[i]
        masks.append(mask)
        pool.append(p)
    worst=min((sum(1 for m in masks if not (m & (1<<i))),i)
              for i in range(roots,len(pool)))
    print(name, 'roots',roots,'total',len(pool),'minimum remaining and index',worst)
    assert worst[0]>=1210

verify('occupied',2)
verify('large',31)
