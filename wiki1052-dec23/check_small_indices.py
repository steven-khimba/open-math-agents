"""Verify exclusions of arbitrary prime divisors of m, independently of their rank."""
from pathlib import Path
import json
from math import isqrt
from subprocess import run

assert __debug__
def smallprime(x):
    return x>1 and all(x%k for k in range(2,isqrt(x)+1))

def power(x,q):
    assert x>0 and x%q==0
    z=1
    while x%q==0:
        x//=q
        z*=q
    return z

rows=[json.loads(line) for line in Path(__file__).with_name('small_indices.txt').read_text().splitlines()]
indices={p for p in range(11,1523) if smallprime(p) and p%8 in (1,3)}
missing=indices-{p for p,*paths in rows}-{11,19}
assert not missing and smallprime(1523) and 1523%8==3
assert [p for p,*paths in rows]==sorted(indices-missing-{11,19})
known={73:3,37:73,19:37,7:13,11:43,13:103,17:67,31:61,79:157}
for q,b in known.items():assert ((729 if b==3 else b)+1)%q==0
primes={q for _,*paths in rows for path in paths for q in path}

primes.update((2113,446477,17859077,229,457))
assert all(isinstance(q,int) and q>5 for q in primes)
cmd=''.join(f'print(isprime({q}))\n' for q in sorted(primes))
result=run(['gp','-q','-f'],input=cmd,text=True,capture_output=True,check=True)
assert not result.stderr and result.stdout.split()==['1']*len(primes)
print('PARI isprime checks',len(primes),'largest bit length',max(primes).bit_length())

def forbidden(index,q):
    assert q>29 and q%3==2
    assert pow(4,index,q)==q-1 and pow(4,index,q*q)!=q*q-1

def follow(p,path):
    b=2
    x=4**p
    for q in path:
        old=b
        x=power(x+1,q)
        if b==2:
            assert q>p
            if q%3==2:
                assert q>29 and x==q and len(path)==1
            else:
                assert q%8==5
        b=q
    return old,b,x

for p,*paths in rows:
    parent,q,x=follow(p,paths[0])
    if len(paths)==1:
        assert x%3==2 and q not in (11,17,23,29,47,59)
    else:
        assert len(paths)==2 and not paths[1] and parent!=known[q]
print('Directly checked indices',len(rows))

# 19 forces 457 into m, already excluded above.
assert 457 in indices-missing and power(4**19+1,457)==457
assert (4**19+1)%229==0 and (457+1)%229==0
# 11 forces 2113^2 into m.
assert power(4**11+1,2113)==2113 and (2113+1)%7==0
assert power(2113**2+1,446477)==446477 and 446477%3==2
forbidden(2113**2,17859077)
print('Excluded 11 and 19 independently of larger factors')
print('All primes below 1500 covered by the certificate or the residue restrictions')
