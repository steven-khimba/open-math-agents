"""Whole-power forest, Delta at most 12. See DefectTwelve.md.
Use Python 3.10+ without -O. A full Lucas check certifies the prime factors used.
"""
from functools import cache
from pathlib import Path
from math import gcd, prod
from collections import Counter
import re

if not __debug__:
    raise RuntimeError('Assertions must be enabled')

def trial(n):
    assert n>0 and n%2==1
    parts={}
    d=3
    while d*d<=n:
        while n%d==0:
            parts[d]=parts.get(d,1)*d
            n//=d
        d+=2
    if n>1: parts[n]=n
    return parts

def v2(n):
    return (n & -n).bit_length()-1

# Maximise the upper bound for the sum of coefficient popcounts plus one.
@cache
def grow(budget,values,avoid):
    result=prod(values)
    for e in range(2,budget+1):
        if gcd(e,avoid)>1: continue
        d=e.bit_count()
        c=1+(e-1).bit_count()-d
        assert c>=0
        for i,t in enumerate(values):
            after=tuple(sorted(values[:i]+values[i+1:]+(d*t+c,)))
            result=max(result,grow(budget//e,after,avoid))
    return result

def leaves(budget,values=(),start=2,avoid=1):
    best=grow(budget,values,avoid) if values else 0
    for e in range(start,budget+1):
        if gcd(e,avoid)>1 or len(trial(2*e-1))!=1: continue
        v=1+(e-1).bit_count()
        best=max(best,leaves(budget//e,values+(v,),e+1,avoid*(2*e-1)))
    return best

def records(filename):
    text=Path(__file__).with_name(filename).read_text()
    for line in text.splitlines():
        m=re.fullmatch(r'(\d+) \[([0-9, ]+)\] \[([0-9, ]+)\]',line)
        assert m
        x=int(m[1])
        qs=[int(q) for q in m[2].split(',')]
        es=[int(e) for e in m[3].split(',')]
        assert len(qs)==len(es) and qs==sorted(set(qs)) and min(es)>0
        yield x,{q:q**e for q,e in zip(qs,es)}

def lucas():
    proven={2}
    for p,row in records("defect_primes.txt"):
        assert p>2 and p not in proven and set(row)<=proven and prod(row.values())==p-1
        # Find an element of order p-1. The p-1 distinct powers are units.
        for g in range(2,p):
            if pow(g,p-1,p)==1 and all(pow(g,(p-1)//q,p)!=1 for q in row):
                proven.add(p)
                break
        assert p in proven
    return proven

def load_factors():
    table={1:{}}
    proven=lucas()
    for x,row in records("defect_whole_factors.txt"):
        assert x not in table and x%2==1 and set(row)<=proven
        assert prod(row.values())==x
        table[x]=row
    print('Lucas primes including 2',len(proven))
    return table

def forests(table,a,limit,counters):
    def visit(todo,inside,D,extra):
        counters['visited']+=1
        if D<<extra>2**limit: return
        if not todo:
            delta=a+1-len(inside)
            if delta!=extra+(D-1).bit_length(): return
            yield delta,D,dict(inside)
            return
        q,x=todo[-1]
        if q in inside: return
        # A full power can be followed only if no earlier payment to q was cut.
        if D%q:
            t=v2(x+1)
            children=tuple(table[(x+1)>>t].items())
            yield from visit(todo[:-1]+children,inside|{q:x},D,extra+t-1)
        yield from visit(todo[:-1],inside,D*x,extra)
    yield from visit(tuple(table[2**a+1].items()),{},1,0)

def residual(D,inside,stats):
    required=set(trial(D))
    def rec(num,den,b,last,used):
        stats['visited']+=1
        if num==den:
            if b==0 and required<=used.keys(): yield used
            return
        if num<den or b==0: return
        # The denominator of remaining abundance divides the remaining product.
        need=(required-used.keys())|set(trial(den))
        if len(need)>b or need.intersection(inside) or need.intersection(used): return
        lo=max(last+1,(num-1)//(num-den))
        hi=b*den//(num-den)+b
        if lo>hi or (lo+1)**b*den<lo**b*num:return
        if b==1:
            if den%(num-den):return
            hi=lo=den//(num-den)
            if lo<=last:return
        stats['max_bound']=max(stats['max_bound'],hi)
        for x in range(lo|1,hi+1,2):
            if (x+1)**b*den<x**b*num:break
            t=v2(x+1)
            if t>b or len(need)>b-t+1:continue
            if (t==b)!=((x+1)*den==x*num):continue
            factors=trial(x)
            if len(factors)!=1: continue
            q=next(iter(factors))
            if q in used or q in inside or (q in required and x==q):continue
            if q not in need and len(need)>b-t:continue
            g=gcd(num*x,den*(x+1))
            yield from rec(num*x//g,den*(x+1)//g,b-t,x,used|{q:x})
    b=(D-1).bit_length()
    yield from rec(2**b,D,b,1,{})

def main():
    limit=12
    W=leaves(2**limit)
    top=max(limit-1,3+(limit-1)+(W-1)-1)
    print('coefficient bound',W,'largest exponent',top)
    assert (W,top)==(216,228)
    table=load_factors()
    results=[]
    forest_count=Counter()
    stage1=Counter()
    stage2=Counter()
    for a in range(1,top+1):
        for d,D,f in forests(table,a,limit,stage1):
            forest_count[d]+=1
            for z in residual(D,f,stage2):
                full={2:2**a}|f|z
                n=prod(full.values())
                assert prod(x+1 for x in full.values())==2*n
                # Check that all omitted transfers actually go to split primes.
                reached={2}
                while True:
                    after=reached|{q for q,w in full.items() if q!=2 and
                                    any((full[v]+1)%w==0 for v in reached)}
                    if after==reached:break
                    reached=after
                if reached!={2}|set(f):continue
                results.append(n)
                print('solution',n,'a',a,'defect',d,'transfer',D,'forest',sorted(f.values()))
    print('factorisations',len(table)-1,'forest search',dict(stage1))
    print('completed by defect',dict(sorted(forest_count.items())))
    print('residual search',dict(stage2))
    assert sorted(results)==[6,60,90,87360,146361946186458562560000]

if __name__=='__main__':
    main()
