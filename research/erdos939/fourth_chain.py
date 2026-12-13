from adjacent_mw import F,reduction,qs,roots,gcd
def points(q,d):
    return [None]+[(x,y) for x in range(q) for y in roots(q)[(x**3+d*d*x)%q]]
def add(P,Q,q,d):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%q==0:return None
    s=(3*x*x+d*d)*pow(2*y,-1,q)%q if x==u else (y-v)*pow(x-u,-1,q)%q
    a=(s*s-x-u)%q
    return a,(s*(x-a)-y)%q
def mul(n,P,q,d):
    V=None
    while n:
        if n&1:V=add(V,P,q,d)
        P=add(P,P,q,d);n//=2
    return V
from math import prod
from subprocess import run
d=10
Q=(F(5),F(25))
def double(P):
    x,y=P
    u=(x*x-d*d)**2/(4*y*y)
    return u,(3*x*x+d*d)*(x-u)/(2*y)-y
B=double(Q)
def factors(n):
    k=2
    while k*k<=n:
        if n%k==0:
            yield k
            while n%k==0:n//=k
        k+=1
    if n>1:yield n
def cert(p):
    for q in qs:
        if d%q==0:continue
        L=points(q,d)
        if len(L)%p:continue
        H={mul(p,x,q,d) for x in L}
        H|={add(x,(0,0),q,d) for x in H}
        if reduction(Q,q) not in H:return q
def data(limit):
    gp=f"""d={d};E=ellinit([0,0,0,d^2,0]);Q=[5,25];B=ellmul(E,Q,2);
print(ellrank(E)[2]," ",elltors(E)[1])
forprime(q=3,{limit},if(d%q,C=ellinit(E[1..5],q);print(q," ",ellcard(C)," ",if(denominator(B[1])%q,ellorder(C,B),1))))
"""
    p=run(['gp','-fq'],input=gp,text=True,capture_output=True,check=True)
    assert not p.stderr,p.stderr
    lines=p.stdout.splitlines()
    assert lines[0]=='1 2'
    return [tuple(map(int,l.split())) for l in lines[1:]]
def depth_one(q,r):
    # Work up to the last addition modulo q^2. The last two points
    # reduce to opposites. Test equality with the opposite modulo q^2.
    if r==1:return B[0].denominator%(q**3)!=0 and B[0].denominator%(q*q)==0
    m=q*q
    P=reduction(B,m)
    assert P
    V=P
    for bit in bin(r-1)[3:]:
        V=add(V,V,m,d)
        if bit=='1':
            if V[0]%q==P[0]%q:
                assert V==P
            V=add(V,P,m,d)
    assert V[0]%q==P[0]%q and (V[1]+P[1])%q==0
    return V!=(P[0],-P[1]%m)
def chain(limit):
    M=5
    for p in (5,):
        R=reduction(B,p)
        assert R and R[1]
        print('start',p,R)
    proof={}
    candidates=data(limit)
    change=True
    while change:
        change=False
        for q,N,r in candidates:
            if M%q==0 or M%r:continue
            if N%(2*r):continue
            # m must be a unit at the prime divisors of N not killed by 2M.
            for l in factors(N//gcd(N,2*M)):
                if l not in proof:proof[l]=cert(l)
                if not proof[l]:break
            else:
                if not depth_one(q,r):continue
                print('forced',q,N,r)
                M*=q;change=True
    print('certs',proof)
    print('factors',len(list(p for p in candidates if M%p[0]==0))+1,'bits',M.bit_length())
    return M
if __name__=='__main__':chain(5000)
