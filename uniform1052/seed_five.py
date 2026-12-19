"""Screen q when the binary seed pays the simple 5."""
from chain import *
from math import isqrt
def intervals():
    stats=Counter()
    # include forced 5 -> 3 separately, residual ceiling 5/4
    stack=[(2,F(1),())]
    L=F(5,4)
    while stack:
        seen,A,R=stack.pop()
        stats['prefix']+=1
        H=int(F(2*len(R)+14+24)/(1-A/L))+1
        lo=max(524289,16*((seen+3)//2)+1)
        hi=min(2**24-1,((H+2)//2)**2)
        if lo<=hi:
            for i in range(len(R)+1):
                for sub in combinations(R,i):
                    P=prod(sub)
                    t=4*P
                    while t<lo:t*=2
                    while t<2*hi:
                        j=(t//P).bit_length()-1
                        V=t*A/L
                        low=max(lo,int(V)+1,t-2*j*(isqrt(t)+1))
                        high=min(hi,t-1)
                        if low<=high:yield low,high
                        t*=2
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,0,{3,5},R,seen,H):
                B=A*F(p+1,p)
                if B<L:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p]))))
    print(stats)
def generate():
    W=[]
    for a,b in sorted(intervals()):
        if W and a<=W[-1][1]+1:W[-1][1]=max(W[-1][1],b)
        else:W.append([a,b])
    print(len(W),sum(b-a+1 for a,b in W),W[:5])
    return W
if __name__=='__main__':generate()

def bases():
    with open('/tmp/seedfive1052.txt','w') as f:
        n=0
        for a,b in generate():
            for q in range(a,b+1):
                if lib['could_be_prime'](q):
                    n+=1
                    print(q,file=f)
        print(n)
