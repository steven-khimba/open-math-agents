"""Small exact checks for the layer digit bounds, independent via integer division."""
from math import gcd,prod
from collections import Counter
from sympy import factorint,divisors,n_order
stats=Counter()

def weight(d,b,F,U):
    fac=factorint(d)
    p=min(fac)
    g=b*(d//prod(fac))
    x=1<<g
    H=g*(p-1)
    w=(U*F).bit_count()
    if len(fac)%2:
        assert U%(x+1) and (F*(x+1)-1)%x**p==0
        assert 2*w>=H-U.bit_length()
        stats['odd support tests']+=1
    else:
        n=prod(q-1 for q in fac)
        R=x**n+x**(n-1)-F
        assert 0<R<=4*x**(n-p)
        assert w>=H-2-U.bit_length()
        stats['even support tests']+=1

for b in (1,2,3,4,8,17):
    F={}
    for d in range(1,501,2):
        F[d]=(2**(b*d)+1)//prod(F[e] for e in divisors(d) if e!=d)
        if d==1: continue
        x=2**(b*(d//prod(factorint(d))))
        for U in (1,2,3,7,9,13,31,255,2**19-1,2**137+1):
            if gcd(U,x+1)==1: weight(d,b,F[d],U)

for a in range(1,161):
    Y=2**a+1
    fac=factorint(Y)
    for c in divisors(a):
        if not c%2: continue
        b=a//c
        orders={r:int(n_order(2**b,r))//2 for r in fac}
        F={}
        moved=lost=1
        for d in divisors(c):
            F[d]=(2**(b*d)+1)//prod(F[e] for e in divisors(d) if e!=d)
            actual=prod(int(r**t) for r,t in fac.items() if orders[r]==d)
            common=gcd(F[d],actual)
            U=actual//common
            delta=F[d]//common
            moved*=U
            lost*=delta
            stats['actual factors']+=1
            stats['gains']+=U>1
            stats['losses']+=delta>1
            if d>1:
                g=b*(d//prod(factorint(d)))
                assert gcd(U,1+2**g)==1
                weight(d,b,F[d],U)
        assert moved==lost and c%moved==0
print(dict(stats))
