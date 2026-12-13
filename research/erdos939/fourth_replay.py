"""Replay the divisibility certificate using GP p-adic arithmetic."""
from subprocess import run
from math import gcd,prod
from ast import literal_eval
lines=open('fourth_chain.log').readlines()
rows=[tuple(map(int,l.split()[1:])) for l in lines if l.startswith('forced ')]
cert=literal_eval(next(l[6:] for l in lines if l.startswith('certs ')))
code="""E=ellinit([100,0]);Q=[5,25];B=ellmul(E,Q,2);
print([ellrank(E)[2],elltors(E)[1],lift(Mod(B,5))])
check(l,p)={my(C=ellinit([100,0],p),T=[0,0],V=Set([[0]]));for(x=0,p-1,for(y=0,p-1,if(ellisoncurve(C,[x,y]),V=setunion(V,Set([lift(ellmul(C,[x,y],l))])))));print([isprime(l),isprime(p),setsearch(V,lift(Mod(Q,p))),setsearch(V,lift(elladd(C,Q,T)))])};
depth(p,r)={my(C=ellinit([100,0],p),D=ellinit([100,0],O(p^12)),V=ellmul(D,[5+O(p^12),25+O(p^12)],2*r));print([isprime(p),ellcard(C),ellorder(C,B),valuation(V[1],p),padicprec(V[1],p)>0])};
"""
for l,p in cert.items():
    assert p not in [2,5]
    code+=f'check({l},{p})\n'
M=5
for q,N,r in rows:
    assert q>5 and M%q and M%r==0
    k=N//gcd(N,2*M)
    for l in cert:
        while k%l==0:k//=l
    assert k==1
    code+=f'depth({q},{r})\n'
    M*=q
p=run(['gp','-fq'],input=code,capture_output=True,text=True,check=True)
assert not p.stderr,p.stderr[:1000]
out=[literal_eval(l) for l in p.stdout.splitlines()]
assert out.pop(0)==[1,2,[1,4]]
for _ in cert:assert out.pop(0)==[1,1,0,0]
for q,N,r in rows:
    got=out.pop(0)
    assert got==[1,N,r,-2,1],(q,got)
assert not out and len(rows)==157 and (M//5)**2>10**974+22
print('GP verified',len(cert),'saturation primes and',len(rows),'good reduction and depth tests')
print('M',M)
