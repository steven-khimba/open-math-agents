from math import isqrt
def test(H,mode):
    ps=[p for p in range(7,H+2) if all(p%d for d in range(2,isqrt(p)+1))]
    masks=[]
    for p in ps:
        b=(1<<p)-1
        for j in range(p-1):b &= ~(1<<((1-pow(2,j,p))%p))
        masks.append(b)
    front=[(2,g,masks,True) for g in (5,9) if mode=='adj' or g==mode]
    count=len(front)
    for d in range(2,401):
        nex=[]
        for x,k,v,last in front:
            y=x+(1<<k)
            u=[]
            for p,b in zip(ps,v):
                t=b&~(1<<((1-y)%p))
                if not t:break
                u.append(t)
            else:
                for g in ((1,) if last else (1,5,9)) if mode=='adj' else (1,mode):
                    nex.append((y,k+g,u,g>1))
        count+=len(nex)
        if not nex:return d,count
        if len(nex)>10000:return None
        front=nex
for m in (5,9,'adj'):
 for h in (60,):
    t=test(h,m)
    print({5:"no9",9:"no5","adj":"separated"}[m],*t)
    if t and t[1]<50000:break
