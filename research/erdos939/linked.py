"""Synchronise the support of the three quotient denominators."""
from full import *
from full_bad import plus
from excess import primepowers
from math import lcm,prod
def square(n):return n>=0 and isqrt(n)**2==n
def required_odd(t):
    a,b,c=t
    # T=(0,0) contributes class d, with d*(-ac) in class -bc
    return not square(-a*c) and not square(-b*c)
def character(G,d):
    x=G[0].numerator*G[0].denominator
    return not square(x) and not square(x*d)
def seeds(B,d):
    M=1
    H=plus(B,B,d)
    for p,e in primepowers(abs(d)):
        if p==2:continue
        L=reduction(H,p)
        if L and L[1]:M*=p
    return M
def order(P,q,d,N):
    r=N
    for p,e in primepowers(N):
        while r%p==0 and mul(r//p,P,q,d) is None:r//=p
    return r
@lru_cache(None)
def sat(G,d,l):
    for q in qs:
        if d%q==0:continue
        L=points(q,d%q)
        if len(L)%l:continue
        H={mul(l,x,q,d) for x in L}
        R=reduction(G,q)
        if R not in H and add(R,(0,0),q,d) not in H:return q
def run(t,data,lim=150):
    curves={}
    for i,(a,b,c) in enumerate(rotations(t)):
        d=a*b*c*c
        if d not in data:continue
        G,orders,gens=data[d]
        if orders!=[2]:continue
        B=plus(G,G,d)
        curves[i]=(d,G,B,seeds(B,d),required_odd((a,b,c)))
    if len(curves)<2:return
    steps=[];used=set()
    while True:
        change=False
        for q in qs:
            if q>lim:break
            if prod(t)%q==0 or q in used:continue
            R={}
            for i,(d,G,B,M,odd) in curves.items():
                N=len(points(q,d%q))
                r=order(reduction(B,q),q,d,N)
                R[i]=(r,N)
            for i,(d,G,B,M,odd) in curves.items():
                r,N=R[i]
                if M%r:continue
                proof={l:sat(G,d,l) for l,_ in primepowers(N//gcd(N,2*M))}
                if all(proof.values()):break
            else:continue
            steps.append((i,q,M,proof,R))
            used.add(q)
            for j,(r,N) in R.items():
                d,G,B,K,odd=curves[j]
                if odd and r%2==0:return j,steps
                if K%r:change=True
                curves[j]=(d,G,B,lcm(K,r),odd)
        if not change:return
def scan(lower,upper):
    L=[ast.literal_eval(l.split(' ',1)[1]) for l in open('excess.log') if l[0].isdigit() and lower<=int(l.split()[0])<=upper]
    data=getdata({a*b*c*c for t in L for a,b,c in rotations(t)})
    n=0
    for t in L:
        res=run(t,data)
        if res:
            n+=1
            print(t,res,flush=True)
    print('excluded',n,'of',len(L))
if __name__=='__main__':scan(801,1302)
