"""Dyadic windows for a direct seed factor at a small final base."""
from chain import *
from math import isqrt
def refine(t,V,roots,seen,lo,hi,stats):
    H=256*(isqrt(t)+1)
    stack=[(V,roots,max(seen,2*isqrt(lo)-2))]
    while stack:
        V,R,y=stack.pop()
        stats['extensions']+=1
        if V>=hi:continue
        pos=max(y,int(V/(hi-V)))
        # if no more binary rows up to H
        upper=min(hi,int(V)+2+(2*len(R)+8)*t//H)
        lower=max(lo,int(V)+1)
        if lower<=upper:yield lower,upper
        if pos>=H:continue
        for p,children,c,_ in lib['next_vertices'](3,0,set(),R,pos,H):
            stack.append((V*F(p+1,p),tuple(sorted([x for x in R if x not in children]+[p])),p))
def windows():
    stack=[(2,F(1),())]
    stats=Counter()
    while stack:
        seen,A,R=stack.pop()
        stats['prefix']+=1
        H=int(F(2*len(R)+14+78)/(1-A/2))+1
        stats['H']=max(stats['H'],H)
        lo=max(524289,16*((seen+3)//2)+1)
        hi=min(((H+2)//2)**2,2**78)
        if lo<=hi:
            for i in range(len(R)+1):
                for sub in combinations(R,i):
                    P=prod(sub)
                    t=4*P
                    while t<lo:t*=2
                    while t<2*hi:
                        cost=(t//P).bit_length()-1
                        if cost>78:break
                        low=max(lo,int(t*A/2)+1,t-2*cost*(isqrt(t)+1))
                        high=min(hi,t-1)
                        if low<=high:
                            if t<2**53:yield low,high
                            else:yield from refine(t,t*A/2,tuple(x for x in R if x not in sub),seen,low,high,stats)
                        t*=2
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,0,set(),R,seen,H):
                B=A*F(p+1,p)
                if B<2:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p]))))
    print(stats)
def merge():
    out=[]
    for a,b in sorted(windows()):
        if not out or a>out[-1][1]+1:out.append([a,b])
        else:out[-1][1]=max(out[-1][1],b)
    return out
if __name__=='__main__':
    W=merge()
    with open('/tmp/fermatfast1052.txt','w') as f:
        for a,b in W: print(a,b,file=f)
    print(len(W),sum(b-a+1 for a,b in W),W[-1])
    for s in range(25,65,5):
        print(s,sum((b-1)//(4<<s)-(a-2)//(4<<s) for a,b in W))

def verify(start):
    W=merge()
    print('intervals',len(W),'integers',sum(b-a+1 for a,b in W))
    stats=Counter()
    for s in range(start,76):
        step=4<<s
        for a,b in W:
            k=(a-2)//step+1
            k+=(step-k)%3
            for q in range(1+k*step,b+1,3*step):
                assert q%3==2 and q%step==1
                stats['tests']+=1
                if pow(2,1<<s,q)==q-1:
                    print('hit',s,q,flush=True)
                    stats['hits']+=1
    print(start,stats)
