"""Exact shrinking-target samples, D=23. Default X=m^5, H=m."""
from math import isqrt
D=23
def squarefree_cores(N):
    sieve=bytearray([1])*(N+1)
    for k in range(2,isqrt(N)+1):
        sieve[k*k::k*k]=bytes(N//(k*k))
    return [b for b in range(2,N+1) if sieve[b]]
def below(x,q,X,p,r):
    # X^p (x−sqrt(q))^r < 1 evaluated in Z[sqrt(q)].
    a,b=1,0
    for _ in range(r):
        a,b=x*a+q*b,a+x*b
    c=X**p
    return (c*a-1)**2 < c*c*b*b*q

def sample(X,p,r):
    stop=2*X
    cap=1
    while cap**3<stop**2:cap+=1
    cores=squarefree_cores(cap)
    # Keep only integer x just above a multiple of the fixed stride.
    targets={}
    for u in range(isqrt(X**2//D**3),isqrt(stop**2//D**3)+1):
        q=u*u*D**3
        x=isqrt(q)+1
        if X<=x<stop and below(x,q,X,p,r):
            assert x not in targets and (x-1)**2<q<x*x
            targets[x]=q
    remaining=set(targets)
    # Directly enumerate every potential intruder by its integer square root.
    for b in cores:
        if b==D:continue
        d=b**3
        for a in range(isqrt((X-2)**2//d)+1,isqrt((stop-1)**2//d)+1):
            t=isqrt(a*a*d)
            remaining.discard(t+1)
            remaining.discard(t+2)
    # Independently inspect every target, using the largest admissible multiple.
    for x,q in targets.items():
        clear=all(isqrt((x*x-1)//b**3)**2*b**3<=(x-2)**2 for b in cores if b!=D)
        assert clear==(x in remaining)
        if clear:
            defect=q+(x-2)**2-2*(x-1)**2
            assert defect==2-(x*x-q) and max(abs(defect)-2,0)**r * X**p <= (4*X)**r
    return len(targets),len(remaining),sum(x*x-targets[x]==2 for x in remaining)
def run(m):
    X=m**5
    targets,clean,exact=sample(X,1,5)
    print(f'X={X} H={m} targets={targets} clean={clean} exact={exact}')
if __name__=='__main__':
    for m in (5,8,10,12,16):run(m)
