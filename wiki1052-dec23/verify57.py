"""Recompute the finite hits from scratch by trial division."""
from math import prod
from pathlib import Path
from ast import literal_eval
if not __debug__:raise RuntimeError('Enable assertions')
def powers(n):
    p=2
    while p*p<=n:
        x=1
        while n%p==0:
            x*=p
            n//=p
        if x>1:yield p,x
        p+=1
    if n>1:yield n,n
def h(x):return (x+1)//((x+1)&-(x+1))
seen=[]
for a,line in enumerate(Path(__file__).with_name('fixed57hi.log').read_text().splitlines(),1):
    index,count,maximum,hits=line.split(maxsplit=3)
    assert int(index)==a
    for blocks in literal_eval(hits):
        n=(1<<a)*prod(blocks)
        pp=dict(powers(n))
        assert sorted(list(pp.values())[1:])==list(blocks)
        assert prod(x+1 for x in pp.values())==2*n
        Y=(1<<a)+1
        V=prod(x for p,x in pp.items() if Y%p==0)//Y
        H=prod(h(x) for p,x in pp.items() if p>2 and Y%p)
        print(n,a,V,H,V*H)
        assert V*H<=116278125
        seen.append(n)
assert a>=28 and sorted(seen)==[6,60,90,87360,146361946186458562560000]
