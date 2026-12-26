"""Finite controls for the quotient and signed-factor statements, Python 3."""
from math import gcd, prod
from fractions import Fraction as F
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")

def primes(n):
    flags=bytearray([1])*(n+1)
    for i in range(2,n+1):
        if flags[i]:
            yield i
            for j in range(i*i,n+1,i):
                flags[j]=0

# Check the analytic margin by an upper bound on log(1+t).
eta,alpha=F(4999,10000),F(558,1000)
t=(1-eta)/(1-alpha)-1
n=50000
low=(1-F(1,n))*prod(1-F(1,q*(q-1)) for q in primes(n))
high=eta/2+t-t**2/2+t**3/3
assert high<low and 1/alpha<F(1793,1000)
print("bound on small factors",float(high),"Artin lower bound",float(low))

V=(-pow(25,-1,128))%128
assert V==87 and {(V%(1<<i))%3 for i in (0,1,6)}=={0,1,2}
def signed(p):
    return [1+2**p+s*2**((p+1)//2) for s in (-1,1)]
signed_count=0
for p in primes(500):
    if p<=5:continue
    roots=signed(p)
    for h in signed(p*p):
        d=gcd(h,4**p+1)
        assert d in roots
        roots.remove(d)
        z=h//d-1
        assert z&-z==1<<((p+1)//2)
    assert not roots
    signed_count+=1
print("signed pairs",signed_count)
# Compare the two labelled tallies including all intermediate levels.
lines=Path('check_raw_triple.log').read_text().splitlines()
replay=Path('replay_raw_triple.log').read_text().splitlines()
assert [line.split()[::2] for line in lines]==[line.split() for line in replay]
assert len(lines)==236 and lines[-2]=='236 43 229'
assert lines[-1]=='total 27269758 163611610'
print("matched labelled counts",len(lines)-1,"levels")
count=0
for q in primes(205):
    if q==2:continue
    if len({pow(2,j,q) for j in range(q-1)})!=q-1:continue
    for z in range(2,q):
        residues=[(1+(z-1)*pow(2,-j,q))%q for j in range(2*(q-1))]
        assert residues.count(0)==2
    for d in range(1,151):
        for r in range(3,126,2):
            # Divide before reducing, even for q dividing 2^d+1.
            m=q*(2**d+1)
            y=(pow(2,d*r,m)+1)//(2**d+1)
            if y%q==1:
                assert d*(r-1)%(q-1)==0
                count+=1
print("forced order examples",count)
