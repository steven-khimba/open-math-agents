from math import prod
from sympy import factorint
def v(n): return (n&-n).bit_length()-1
def odd(n): return n>>v(n)
def F(x,r): return (x**r+1)//(x+1)
if not __debug__: raise RuntimeError
rows=checks=switched=easy=paired=0
for p in range(3,112,2):
    b=max(v(p-1),v(p+1))
    for e in range(2,106):
        if (p**e).bit_length()>105:break
        Q=factorint(odd(p**e+1))
        U=prod(odd(q+1)**f for q,f in Q.items())
        if e%2==0:
            assert U**3>=odd(p**e+1)**2
            continue
        rows+=1
        E=factorint(e); s=min(E)
        B=2**(b-1)
        V=1
        for r,J in E.items():
            direct=r%4==1 or (p%4==1)==((p+1)%r!=0)
            for i in range(1,J+1):
                x=p**(r**(i-1))
                if direct:
                    A=F(x,r)//(r if (p+1)%r==0 else 1)
                    easy+=1
                elif r!=s:
                    A=F(x**s,r)//F(x,r)
                    if A%r==0:
                        switched+=1
                        A=F(x**s,r)//r
                elif (J-i)%2:
                    A=F(x,r)*F(x**r,r)//(r*r if (p+1)%r==0 else 1)
                    paired+=1
                else: continue
                loss=2*B if not direct and r==s else B
                assert any(A%q==0 and loss*odd(q+1)>=r**i for q in Q),(p,e,r,i,A)
                V*=max(1,r**i/loss)
                checks+=1
        assert U>=V and U*(2*B)**sum(E.values())*s>=e
print(rows,'odd rows',checks,'individual checks',easy,'direct',switched,'switches',paired,'pairs')
# Check the congruence estimate beyond the factorisation range.
count=0
for r in range(3,90,2):
    h=v(r-1)
    for i in range(1,9):
        for k in range(1,201):
            q=2*k*r**i+1
            b=max(2,v(q+1)-h+1)
            assert odd(q+1)*2**(b-1)>=r**i
            count+=1
print(count,'congruence checks')
