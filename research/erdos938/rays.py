"""Enumerate all positive rational rescalings of the recorded #938 triples."""
from math import gcd,isqrt
from pathlib import Path
import csv
root=Path(__file__).parent
def deficient(n):
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p:yield p
            while n%p==0:n//=p
        p+=1 if p==2 else 2
    if n>1:yield n

def multipliers(bound):
    for b in range(1,bound+1):
        if b**3>bound:break
        if any(b%(p*p)==0 for p in range(2,isqrt(b)+1)):continue
        for a in range(1,isqrt(bound//b**3)+1):
            yield a*a*b**3

def icbrt(n):
    b=int(n**(1/3))
    while (b+1)**3<=n:b+=1
    while b**3>n:b-=1
    return b

def obstruction(a,b,c):
    cut=int((c-1)**.2)
    while (cut+1)**5<c:cut+=1
    while cut**5>=c:cut-=1
    for v in range(1,cut+1):
        z=v**3
        u=isqrt((c-1)//z)
        q=u*u*z
        if q==b:q=(u-1)**2*z
        if q>a:return q
    for u in range(1,cut+1):
        z=u*u
        v=icbrt((c-1)//z)
        if v<=cut:break
        q=z*v**3
        if q==b:q=z*(v-1)**3
        if q>a:return q
    return None

def main():
    rows={tuple(map(int,r)) for r in csv.reader((root/'triples.csv').open())}
    ratios={(b//gcd(b,d),d//gcd(b,d)) for a,b,c,d in rows}
    answers=[]
    for u,v in sorted(ratios):
        need=set(p for n in (u-v,u,u+v) for p in deficient(n))
        top=(4*u-1)//(v*v)
        candidates=[g for g in multipliers(top) if all(g%p==0 for p in need)]
        counts=[0,0,0]
        for g in sorted(candidates):
            a,b,c,d=g*(u-v),g*u,g*(u+v),g*v
            if obstruction(a,b,c) is not None:continue
            ns=sum(isqrt(t)**2==t for t in (a,b,c))
            counts[ns]+=1
            answers.append((a,b,c,d,ns,u,v,g))
        print(u,v,'upper',top,'need',sorted(need),'candidates',len(candidates),'by squares',counts,flush=True)
    answers.sort()
    assert {q[:4] for q in answers if q[0]<=10**16}==rows
    with (root/'rays.csv').open('w') as f:
        print('first,middle,last,gap,squares,u,v,g',file=f)
        for q in answers:print(*q,sep=',',file=f)
    print('total',len(answers),'without squares',sum(q[4]==0 for q in answers))
    print('least without squares',next((q for q in answers if q[4]==0),None))
    print('largest',answers[-1])
if __name__=='__main__':main()
