"""Finite cut replay and independent checks of the factor and size inequalities."""
from collections import Counter
from math import gcd,prod
from fractions import Fraction
from check_nested133 import audit,val
from sympy import factorint
number=146361946186458562560000
blocks={int(p):int(p**e) for p,e in factorint(number).items()}
a=val(number)
counts=Counter()

def test(top,low,strict,V,U,T,H,I,M,B,t,Q,m,S,O,Nin,R,L,J,A,G,b,c,y,k,n,d,result,common):
    if strict or k!=1: return
    P=set(top[1:-1])
    F=set(low[1:-1])
    ab=lambda rows:prod(Fraction(blocks[i]+1,blocks[i]) for i in rows)
    delta=ab(P)-1
    lower=ab(F)
    Y=gcd(Nin,lower.numerator)
    gap=lower.numerator-lower.denominator
    Aout=lower.numerator//Y
    K=O//gcd(O,lower.denominator)
    u,v=val(K),val(Aout)
    beta=a+1-u-v
    assert u>=2 and v>=len(F) and beta>=0
    assert val(A)==v
    N,Z=c//gcd(c,b*y),b*y//gcd(c,b*y)
    assert Z>N and (Z-N)%K==0
    E=Fraction(O,Nin)*lower
    g=gcd(R,E.numerator-E.denominator)
    assert g<=gap<Aout*Y
    j=2**v
    h=gcd(g,Z**j)
    forced=Y*Z**j//h
    assert forced*Aout>Z**j>K**j
    target=(Fraction(O,Nin)-1)/E*(1-Fraction(N,Z)**j)
    assert target*forced*Aout*h==N*gap*((Z**j-N**j)//(Z-N))
    assert number*2*forced>3*2**(a+beta)*Y*K**j*delta.denominator
    counts['pairs']+=1
    if number*2<=3*2**(a+beta)*Y*K**j:
        counts['size obstruction']+=1
    assert gap%g==0
    if delta.numerator*Aout<N*(gap//g)*Z**(j-1):
        counts['geometric size obstruction']+=1
    ladder=prod((Z**(2**i)+N**(2**i))//2 for i in range(v))
    assert ladder*2**v*(Z-N)==Z**j-N**j
    if delta.numerator*(Aout//2**v)%ladder:
        counts['odd factors obstruction']+=1
    if len(P)==1: counts['singleton upper']+=1
    if beta==0: counts['all odd rows covered']+=1

audit(number,observe=test)
print(dict(counts))
trials=0
for Z in range(5,200,2):
    for N in range(Z-4,0,-4):
        if gcd(N,Z)!=1: continue
        chain=1
        for i in range(7):
            f=(Z**(2**i)+N**(2**i))//2
            assert f>1 and f%2 and gcd(f,chain)==1
            if i<2:
                for p in factorint(f):
                    assert (p-1)%(2**(i+1))==0
            chain*=f
            assert chain*2**(i+1)*(Z-N)==Z**(2**(i+1))-N**(2**(i+1))
            trials+=1
print("Coprime ladder steps",trials)
for u in range(2,257):
    for v in range(1,257):
        assert u*2**v>=2*(u+v-1)
print("Binary mass checks passed")
