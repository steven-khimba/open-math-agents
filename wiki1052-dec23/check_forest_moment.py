"""Independent finite tests for ForestMoment.md. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import product
from math import prod, factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

def primes(n):
    flags=bytearray([1])*(n+1)
    for i in range(2,n+1):
        if flags[i]:
            yield i
            for j in range(i*i,n+1,i):
                flags[j]=0

# Bound the omitted tail by the telescoping sum over all integers > n.
n=100000
A=prod(1-F(1,p*(p-1)) for p in primes(n))
l=sum(F(1,j*2**j) for j in range(1,51))
theta_lower=A*(1-F(1,n))/(l+F(1,2**50))
c,b=F(53949,100000),F(32303,100000)
assert c<theta_lower
x=(1-b)*l
margin=c*sum(x**i/factorial(i) for i in range(1,16))-b
# K=2^64 suffices since 64*b>20
assert 64*b>20 and margin>2*c/2**20
print("theta lower bound",float(theta_lower),"strict beta",float(b),"margin lower bound",float(margin))

# All increasing labelled forests through seven nodes and every unary marking.
# Cut the underlying tree at marked vertices. Check disjointness and clipping.
count=0
for n in range(1,8):
    for par in product(*(range(-1,j) for j in range(n))):
        deg=[par.count(i) for i in range(n)]
        unary=[i for i in range(n) if deg[i]==1]
        leaves=[i for i in range(n) if not deg[i]]
        h=[10+(i*7+par[i])%21 for i in range(n)]
        for flags in product((0,1),repeat=len(unary)):
            marks={i for i,t in zip(unary,flags) if t}
            assert sum(min(10,r-10) for r in h)<=sum(h[i] for i in leaves)+10*(len(unary)-len(marks))+10*len(marks)
            def nearest(i):
                while i!=-1 and i not in marks:
                    i=par[i]
                return i
            parents=[nearest(par[i]) for i in marks]
            used=set()
            for u in marks:
                if parents.count(u)>1:
                    continue
                region={i for i in range(n) if nearest(i)==u}
                assert not used.intersection(region)
                used.update(region)
                for cap in (10,20,40):
                    assert sum(min(cap,h[i]) for i in region)>=min(cap,sum(h[i] for i in region))
            assert 2*sum(parents.count(i)<=1 for i in marks)>=len(marks)
            count+=1
print("forests with unary markings",count)
