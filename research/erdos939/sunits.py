"""Stream the published von Känel–Matschke tables. No local data file needed."""
from math import gcd,prod,isqrt
from hashlib import sha256
from subprocess import Popen,PIPE
import re
URL='https://bmatschke.github.io/solving-classical-diophantine-equations/s-unit-equation/'
S=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)
def check(path,n,smooth):
    h=sha256()
    mx=0;cnt=0;hits=[]
    sqfree=bytearray([1])*10000001
    if not smooth:
        for i in range(2,3163):
            sqfree[i*i::i*i]=bytes(10000000//(i*i))
    with Popen(['curl','-fsSL',URL+path],stdout=PIPE) as p:
        for line in p.stdout:
            h.update(line)
            if line.startswith(b'#'):continue
            r,a,b,c=map(int,re.fullmatch(rb'(\d+): (\d+) \+ (\d+) = (\d+) \([^)]*\)\s*',line).groups())
            assert a+b==c and 0<a<=b and gcd(a,b)==1
            if smooth:assert prodS%r==0
            else:assert r<=10000000 and sqfree[r]
            z=a*b*c
            assert z%r==0 and pow(r,z.bit_length(),z)==0
            if z%(r**4)==0:hits.append((a,b,c))
            cnt+=1;mx=max(mx,c)
        assert p.wait()==0
    assert cnt==n and hits==[]
    print(path,cnt,'max c',mx,'4-full',len(hits),'sha256',h.hexdigest(),flush=True)
prodS=prod(S)
if __name__=='__main__':
    check('solutions_uptoRadical_10000000.txt',432408,False)
    check('solutions_'+'_'.join(map(str,S))+'.txt',1663449,True)
