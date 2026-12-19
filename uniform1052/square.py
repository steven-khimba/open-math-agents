"""One repeated base of net indegree two, with optional closed pair."""
from pair_gap import lib,F
from math import isqrt,prod,gcd
from itertools import combinations
from collections import Counter
import sys
if not __debug__: raise RuntimeError('Assertions required')
from sympy import factorint
from functools import cache
@cache
def prime(p):
    if p==2:return True
    assert p>2 and p%2
    for r in factors(p-1):
        assert any(pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//r,p)-1,p)==1 for a in range(2,1000))
    return True
@cache
def factors(n):
    f={int(p):int(e) for p,e in factorint(n).items()}
    assert prod(p**e for p,e in f.items())==n
    assert all(e>0 and prime(p) for p,e in f.items())
    return f

def screen(E,pair,stats):
    ceiling=F(3,2) if pair else F(2)
    banned={3,5} if pair else set()
    candidates={q for q in range(3,201,2) if q not in banned and lib['could_be_prime'](q)}
    stack=[(2,F(1),(),int(pair))]
    while stack:
        seen,A,R,d=stack.pop()
        b=len(R)
        stats['prefix']+=1
        H=int(F(2*b+12+2*E+2*d)/(1-A/ceiling))+1
        stats["max prefix H"]=max(stats["max prefix H"],H)
        lo=max(201,(seen+3)//2)
        hi=(H+2)//2
        if lo<=hi:
            assert b+E+6<=lo//2
            for i in range(b+1):
                for subset in combinations(R,i):
                    for extra in range(d+1):
                        P=prod(subset)*3**extra
                        for j in range((lo*lo).bit_length()-P.bit_length()-1,(2*hi*hi).bit_length()-P.bit_length()+2):
                            t=isqrt((P<<j) if j>=0 else (P>>-j))
                            for q in range(max(lo,t-i-E-6),min(t,hi)+1):
                                if q%2 and lib['could_be_prime'](q):
                                    candidates.add(q)
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,d,banned,R,seen,H):
                B=A*F(p+1,p)
                if B<ceiling:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c))
    return candidates

def core(q,e,pair):
    occupied={3,5} if pair else set()
    occupied.add(q)
    d=int(pair)
    debt=e-2
    stack=[q**e]
    A=F(4,3) if pair else F(1)
    cost=2 if pair else 0
    while stack:
        x=stack.pop()
        A*=F(x+1,x)
        if A>=2:return
        for p,m in factors(x+1).items():
            if p==2:cost+=m
            elif p==q:
                debt-=m
                if debt<0:return
            elif pair and p==3:
                d-=m
                if d<0:return
            elif m>1 or p in occupied:return
            else:
                occupied.add(p)
                stack.append(p)
    if debt==0:return A,occupied,d,cost

def gap(q,data,stats,minimum=1):
    A,banned,d,cost=data
    stack=[(2,A,(),d,2,cost)]
    while stack:
        seen,A,R,d,m,cost=stack.pop()
        stats['gap states']+=1
        a=max(minimum,cost-1,(q*q-1).bit_length()-1)
        T=F(2<<a,(1<<a)+1)
        assert A<T,(q,seen,R,A,T)
        H=int(F(2*len(R)+8+2*d+2*m)/(1-A/T))+1
        stats['max H']=max(stats['max H'],H)
        if H<=seen: continue
        for c in range(d+1):
            for p,children,h,w in lib['next_vertices'](q,m,banned,R+((3,) if c else ()),seen,H):
                if 3 in banned and (3 in children)!=bool(c): continue
                B=A*F(p+1,p)
                if B<2:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c,m-h,cost+w))

def test(E,pair):
    stats=Counter()
    candidates=screen(E,pair,stats)
    print('pair',pair,'max exponent',E,'candidates',len(candidates),'max q',max(candidates),flush=True)
    for q in sorted(candidates):
        for e in range(2,E+1):
            data=core(q,e,pair)
            if data:
                stats['core '+str(e)]+=1
                gap(q,data,stats)
    print(stats,flush=True)
if __name__=='__main__':
    for pair in (True,False):test(int(sys.argv[1]),pair)
