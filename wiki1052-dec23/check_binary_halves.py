"""Finite controls for the half-factor argument and largest-prime exclusions."""
import json
from pathlib import Path
from math import gcd,isqrt
from subprocess import run

assert __debug__
def smallprime(x):
    return x>1 and all(x%k for k in range(2,isqrt(x)+1))

def half(g,s):
    return 2**g+1+s*2**((g+1)//2)

def val(x,q):
    assert q>1 and x>0
    v=0
    while x%q==0:
        v+=1
        x//=q
    return v

tests=0
for p in range(3,444,2):
    if not smallprime(p): continue
    for g in (1,p,3,7):
        d=g*p
        c=-1 if p%8 in (3,5) else 1
        assert gcd(half(d,1),half(d,-1))==1
        assert half(d,1)*half(d,-1)==4**d+1
        for s in (-1,1):
            z,r=divmod(half(d,s),half(g,s*c))
            assert r==0 and z%3==(2 if p%8 in (5,7) else 1)
            tests+=1
print('Half quotients checked',tests)

known={73:3,37:73,19:37,7:13,11:43,13:103,17:67,31:61,79:157}
fixed={7,11,13,17,19,23,29,31,37,43,61,67,73,79,103,127,157}
for q,b in known.items():
    assert ((729 if b==3 else b)+1)%q==0
rows=[json.loads(line) for line in Path(__file__).with_name('binary_halves.txt').read_text().splitlines()]
assert [r[0] for r in rows]==[p for p in range(11,443) if smallprime(p) and p%8 in (1,3)]
primes=sorted({q for _,*paths in rows for path in paths for q in path}|{10169,43249589})
assert all(isinstance(q,int) and q>5 for q in primes)
cmd=''.join(f'print(isprime({q}))\n' for q in primes)
result=run(['gp','-q','-f'],input=cmd,text=True,capture_output=True,check=True)
assert not result.stderr and result.stdout.split()==['1']*len(primes)
print('PARI isprime checks',len(primes),'largest bit length',max(primes).bit_length())

def follow(p,path):
    b=2
    x=4**p
    for q in path:
        h=val(x+1,q)
        assert h>=1
        if b==2:
            assert q>p and pow(2,2*p,q)==q-1
        parent=b
        b,x=q,q**h
    return parent,b,x

for p,*paths in rows:
    parent,q,x=follow(p,paths[0])
    if len(paths)==1:
        assert (q in fixed and x!=q) or (x%3==2 and q not in (11,17,23,29,47,59))
    else:
        assert len(paths)==2
        if paths[1]:
            other,r,_=follow(p,paths[1])
            assert r==q
        else:
            other=known[q]
        assert other!=parent
print('Excluded largest primes in classes 1 and 3 mod 8',len(rows))
for q in (10169,43249589):
    assert val(4**41+1,q)==1 and q%3==2
P=43249589
assert P%8==5 and P%3==2
print('Lower bound on m when 5 divides m',25*41*10169*P*(8*P+1)*(20*P+1))
