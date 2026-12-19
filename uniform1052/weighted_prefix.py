"""Common low simple prefix for unpaired chains and forks."""
from chain import F,lib,Counter
def prefixes():
    stack=[(2,F(1),())]
    while stack:
        seen,A,R=stack.pop()
        b=len(R)
        # tail harmonic charges to terminal and to larger leaf, stem + seed
        H=int(F(2*b+42)/(1-A/2))+1
        lo=max(83,(seen+3)//2)
        hi=min((H+2)//2,2**38-1)
        if lo<=hi:yield lo,hi,A,R
        if H>seen:
            for p,ch,_,_ in lib['next_vertices'](3,0,set(),R,seen,H):
                B=A*F(p+1,p)
                if B<2:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in ch]+[p]))))
if __name__=='__main__':
    P=list(prefixes())
    print(len(P),Counter(len(r) for _,_,_,r in P))
    for k in range(6,39,4):
        print(k,Counter(len(r) for _,hi,_,r in P if hi>=2**k))
