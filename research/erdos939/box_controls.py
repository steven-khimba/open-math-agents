"""Brute-force checks on the exponent lift at selected primes."""
from fermat_lift import *
from itertools import product
rows=[list(map(int,l.split())) for l in open('boxlift.log')]
assert len(rows)==len(set(map(tuple,rows)))==12010
assert len([l for l in rows if 2*l[0]*l[1]>10**7])==2700+sum(1 for l in rows if 2*l[0]*l[1]>10**8)
def brute(row,r):
    q,p,k,s,t,*e=row
    mods=[r*r]+[l for l in aux(r) if l not in (q,p)]

    def valid(m,a,b,c):
        x,y,z=[pow(h,g,m) for h,g in zip((2,q,p),(a,b,c))]
        if m==r*r:
            terms=[(x,s*y,t*z),(x*y,s,t*z),(x*z,s,t*y),(x,s,t*y*z)][k]
            u,v=[n for n in terms if n%r]
            return pow(u,r-1,m)==pow(v,r-1,m)
        return (x+s*y+t*z,x*y+s+t*z,x*z+s+t*y,x+s+t*y*z)[k]%m==0
    return not any(all(valid(m,*v) for m in mods) for v in (tuple(x+L*i for x,i in zip(e,d)) for d in product(range(r),repeat=3)))
cases={}
for row in rows:
    q,p,k,s,t,*e=row
    for i,r in enumerate((q,p),1):
        if r not in [11,13,17,31] or (k,i) in cases:continue
        cases[k,i]=(row,i)
for pair in [(67,83),(73,89),(7,13),(17,71)]:
    row=next(row for row in rows if tuple(row[:2])==pair)
    cases[pair]=(row,2 if pair==(7,13) else 1)
for row,i in cases.values():
    r=row[i-1]
    result=brute(row,r)
    print(row,i,result)
    assert result==test(row,i)
print('direct comparisons',len(cases),'above prior radical limit',sum(2*l[0]*l[1]>10**7 for l in rows))
