"""Rigorous rational tangent strips. No floating point in pruning."""
from math import isqrt
from fractions import Fraction
from time import perf_counter
from runpy import run_path
mod=run_path('dec19-geometry-screen.py')
S=1<<112

def strip(L,R,start,stop,H):
    X=isqrt((L+R)//2)
    assert 2*X*X==L+R and X*X-L<2*X-1 and start>=2
    hits=[]; lanes=checks=blocks=0
    for B in range(start,stop+1,H):
        blocks+=1
        h=min(H-1,stop-B)
        assert 3*h<=2*B
        # F/S <= f(B)=X/B^(3/2) < (F+1)/S
        F=isqrt((X*S)**2//B**3)
        T=2*B*S
        slope=Fraction(-3*F,T).limit_denominator(H)
        p,q=slope.numerator,slope.denominator
        # For a possible hit, |a-f(B+i)| < 2/B^(3/2).
        # Tangent remainder in [0, (15/8)*f(B)*(h/B)^2].
        margin=(2*S+isqrt(B**3)-1)//isqrt(B**3)
        rem=(15*(F+1)*h*h+8*B*B-1)//(8*B*B)
        base=2*B*q*F
        delta=(-3*F*q-p*T)*h
        lo=base+min(0,delta)-2*B*q*margin
        hi=base+max(0,delta)+2*B*q*(margin+rem+1)
        # z=q*a-p*i. Each possible integer z selects one i modulo q.
        inv=pow(-p,-1,q)
        for z in range(-(-lo//T),hi//T+1):
            lanes+=1
            for i in range(z*inv%q,h+1,q):
                checks+=1
                a=(z+p*i)//q
                v=a*a*(B+i)**3
                if L<v<R and v!=X*X:hits.append((B+i,a))
    return sorted(hits),blocks,lanes,checks

for row,B,N,H in [('control42',4,9997,1),('row9',200000000001,200000,100),('row10',100000000001,200000,6),('row9',4000000000000,200000,2500),('row10',100000000000000,200000,10000)]:
    L,R=mod['ROWS'][row]
    t=perf_counter()
    hits,blocks,lanes,checks=strip(L,R,B,B+N-1,H)
    took=perf_counter()-t
    t=perf_counter()
    ref=mod['brute'](L,R,B,B+N-1)
    elapsed=perf_counter()-t
    assert hits==ref
    print(row,B,N,H,blocks,lanes,checks,hits,round(took,4),round(elapsed,4),flush=True)
# Plant non-square products near both ends of a block and in the middle.
for B,H,a in [(200000000001,100,482500000000000),(100000000000001,10000,369000000000000)]:
    for i in [0,1,H//2,H-1]:
        v=a*a*(B+i)**3
        X=isqrt(v)
        assert X*X!=v
        if v-X*X>X:X+=1
        L,R=X*X-X-1,X*X+X+1
        hits=strip(L,R,B,B+H-1,H)[0]
        assert (B+i,a) in hits and hits==mod['brute'](L,R,B,B+H-1)
print('8 planted controls passed',flush=True)
for row,B,H in [('row9',4000000000000,2500),('row10',100000000000000,10000)]:
    L,R=mod['ROWS'][row]
    N=10**9
    t=perf_counter()
    hits,blocks,lanes,checks=strip(L,R,B,B+N-1,H)
    print(row,B,N,H,blocks,lanes,checks,hits,round(perf_counter()-t,4),flush=True)
