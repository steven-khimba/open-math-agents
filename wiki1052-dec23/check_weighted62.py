"""Exact vertex test for the three-row certificate."""
from fractions import Fraction as Q
from itertools import combinations

def lines(D):
    a,b,c,d=D
    # forms A*x+B*s+C >= 0
    return [(0,-b*d,a*c-1),(0,b*d,-a*c-1),(b*c,0,-a*c-1),
            (b*c,-b*d,-1),(-2*b*c,b*d,a*c-1)]

def minimum(cases,upper=Q(3)):
    choices=[lines(D) for D in cases]
    walls={(1,0,-1),(-1,1,0),(0,1,-2),(0,-1,upper)}
    for rows in choices:
        walls.update(rows)
    best=None
    for (a,b,c),(d,e,f) in combinations(walls,2):
        det=a*e-b*d
        if not det: continue
        x,s=b*f-c*e,c*d-a*f
        if det<0: x,s,det=-x,-s,-det
        if not det<=x<=s or not 2*det<=s<=upper*det: continue
        if best and s>=best[0]*det: continue
        if all(any(A*x+B*s+C*det>=0 for A,B,C in rows) for rows in choices):
            best=(Q(s,det),Q(x,det))
    return best

if __name__=='__main__':
    cases=[(1,1,2,1),(2,1,1,1),(3,2,4,3),(3,2,3,2),(5,3,3,2),(5,3,7,5)]
    best=minimum(cases)
    assert best[0]==Q(5,2)
    print("Exact interval cover verified for 2 <= s < 5/2.")

    cases.extend([(8,5,14,9),(3,2,5,3),(8,5,11,7)])
    best=minimum(cases)
    assert best[0]==Q(416,165)
    print("Nine degree choices give minimum s =",best[0],"at x =",best[1])
    total=0
    H=32
    for u in range(H//2+1):
        for v in range(H//2+1):
            delta=H-u-v
            for p in range(delta+1):
                for r in range(delta-p+1):
                    q=delta-p-r
                    W=[12*p, 8*(H+p+u)-12*(H+p),
                       8*q,6*(2*H-r)-8*(2*H-r-v),6*r]
                    assert sum(W)==0
                    cost=sum(max(0,-w) for w in W)+max(sum(W[j:]) for j in range(6))
                    assert cost<=16*delta
                    total+=1
    print('Pair inequality verified on',total,'grid configurations.')
