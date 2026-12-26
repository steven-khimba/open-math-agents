from check_whole import *
def cutoff(H,r,q):
    # all t>=1,h>=0 s.t. 2^t q^h > H+1. sum 4/(2^t q^h)
    d=1;s=F(2*r,H)
    while 2*d<=H+1:
        s+=F(8,d*2**(((H+1)//d).bit_length()))
        d*=q
    return s+F(4*q,d*(q-1))
def explore(q,blocked=(),limit=1000000,maxH=10**11,omit=False):
    stack=[((),(),(),F(1))]
    total=0; mx=0; best=F(1);bestrow=()
    while stack:
        X,R,P,A=stack.pop()
        total+=1
        H=8
        while cutoff(H,len(R),q)>=1-A/2:H*=2
        mx=max(mx,H)
        if A>best:
            best=A
            bestrow=X
        if H>maxH or total>limit:break
        last=X[-1] if X else 1
        if H<=last:continue
        for l in range(len(R)+1):
            for sub in combinations(R,l):
                if any(z%p==0 for p in blocked for z in sub): continue
                d=2*prod(sub)
                while d<=H+1:
                    k=d;d*=q
                    while k<=last+1:k*=2
                    while k<=H+1:
                        y=k-1
                        k*=2
                        if A*(y+1)>=2*y:continue
                        p=base(y)
                        if not p or p in P or (p==q and (y==q or omit)):continue
                        stack.append((X+(y,),tuple(z for z in R if z not in sub)+(() if p==q else (y,)),P+(p,),A*F(y+1,y)))
    else:
        print("done",end=' ')
    print(q,blocked,omit,total,mx,float(2-best),bestrow,flush=True)
if __name__=='__main__':
    for q in [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
        explore(q,[3],limit=10000)
