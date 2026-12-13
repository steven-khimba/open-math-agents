from full import *
from full_bad import constraints
def allimages(t,p):
    a,b,c=t
    r=roots(p,4)
    for x in range(p):
        for z in r[(-a*x**4-b)*pow(c,-1,p)%p]:yield x,1,z
    for z in r[-a*pow(c,-1,p)%p]:yield 1,0,z
def project(t,xyz,p):
    a,b,c=t;x,y,z=xyz
    if y==0:return None
    h=pow(y,-1,p)
    return (-a*c*(x*h)**2%p,-a*c*c*x*h*(z*h)**2%p)
def check(t,data):
    ds=[]
    for i,(a,b,c) in enumerate(rotations(t)):
        d=a*b*c*c
        if d not in data:continue
        k,S=constraints((a,b,c),data,(-i)%3)
        ds.append((i,d,k,S))
    if not ds:return
    for q in range(11,4000,2):
        if any(q%j==0 for j in range(3,isqrt(q)+1,2)):continue
        if q%4==3 and (q+1)%7: continue
        tests=[]
        for i,d,k,S in ds:
            N=1+sum(len(roots(q,2)[(x**3+d*x)%q]) for x in range(q))
            h=gcd(N,k)
            if h<3:continue
            G,orders,gens=data[d];good=set()
            for n,T in S:
                P=mul(n,reduction(G,q),q,d)
                for m,H in zip(T,gens):P=add(P,mul(m,reduction(H,q),q,d),q,d)
                good.add(mul(N//h,P,q,d))
            tests.append((i,d,N//h,good))
        if not tests:continue
        if not any(all(mul(M,project(rotations(t)[i],rotations(xyz)[i],q),q,d) in good for i,d,M,good in tests) for xyz in allimages(t,q)):
            return q,tests
if __name__=='__main__':
    rows=[ast.literal_eval(l.split(' unresolved')[0]) for l in open('full.log') if 'unresolved' in l]
    data=getdata({a*b*c*c for t in rows for a,b,c in rotations(t)})
    for t in rows:
        print(t,check(t,data),flush=True)
