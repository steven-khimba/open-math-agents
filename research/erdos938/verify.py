"""Cross-check the C++ sweep and the two local inequalities using integer arithmetic."""
import csv, subprocess
from math import gcd,isqrt,prod
from itertools import combinations
from pathlib import Path
base=Path(__file__).resolve().parent
def read(lines):
    return [tuple(map(int,row)) for row in csv.reader(lines)]
def factors(n):
    p=2
    while p*p<=n:
        v=0
        while n%p==0:
            n//=p
            v+=1
        if v:
            yield p,v
        p+=1 if p==2 else 2
    if n>1:yield n,1
def direct(r):
    vals=[n for n in range(1,(r+2)**2+1) if all(v>=2 for _,v in factors(n))]
    return [(x,y,z,y-x) for x,y,z in zip(vals,vals[1:],vals[2:]) if x<=r*r and x+z==2*y]
for r in (1,41,42,84,400):
    output=subprocess.check_output([base/'enumerate',str(r)],text=True)
    assert direct(r)==read(output.splitlines())
data=read((base/'triples.csv').read_text().splitlines())
assert [sum(row[0]<=10**i for row in data) for i in [12,14,15,16]]==[10,18,21,31]
groups={}
for a,x,c,d in data:
    assert x-a==c-x==d>0
    fs=[dict(factors(n)) for n in (a,x,c)]
    assert all(v>=2 for f in fs for v in f.values())
    kernels=tuple(prod(p for p,v in f.items() if v%2) for f in fs)
    assert kernels.count(1)==1
    # Search all representations in the open interval by direct integer square roots.
    b=1
    while b**3<c:
        m=isqrt(a//(b**3))+1
        while m*m*b**3<c:
            assert m*m*b**3==x
            m+=1
        b+=1
    g=gcd(x,d)
    S=a*x*c
    R=prod(p for p in set().union(*fs) if (S//g**3)%p==0)
    assert S%(g**2*R**2*prod(kernels))==0 and S**2%(g**5*R**4)==0
    groups.setdefault(kernels,[]).append((x,d))
n=0
for group in groups.values():
    for (x,d),(y,e) in combinations(group,2):
        if x*e!=y*d:
            assert isqrt(x*y)**3<=2*(x*e-y*d)**2
            n+=1
print('Verified',len(data),'triples;',len(groups),'kernel tuples;',n,'nonproportional pairs.')
