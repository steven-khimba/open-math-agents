"""Sorted enumeration of the whole q group with arbitrary exponent."""
from square import F,lib,Counter,screen,core,gap
def check(q,stats):
    C=(q*q).bit_length()
    T=F(2**C,q*q)
    stack=[(2,F(1),(),C,None,0)]
    while stack:
        seen,A,R,c,e,spent=stack.pop()
        stats['states']+=1
        if A==T:
            assert e is not None and c==0
            if spent!=e-2:continue
            assert e==2,(q,e,R,spent)
            data=core(q,e,False)
            assert data and data[0]==T and data[2]==0 and data[3]==C
            stats['matches']+=1
            gap(q,data,stats)
            print('excluded',q,e,R,spent,flush=True)
            continue
        if not c: continue
        H=int(F(c)/(1-A/T))+1
        stats['core H']=max(stats['core H'],H)
        if H<=seen:continue
        if e is None:
            k=spent+2
            x=q**k
            while x<=H:
                if x>seen:
                    B=A*F(x+1,x)
                    w=1 if k%2==0 else ((q+1)&-(q+1)).bit_length()-1
                    if B<=T and w<=c:stack.append((x,B,R,c-w,k,spent))
                x*=q
                k+=1
        if c<=int(e is None):continue
        debt=e-spent-2 if e else H.bit_length()
        for p,children,h,w in lib['next_vertices'](q,debt,{q},R,seen,H):
            if w>c-int(e is None):continue
            B=A*F(p+1,p)
            if B<=T:
                stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),c-w,e,spent+h))
    return True
if __name__=='__main__':
    stats=Counter()
    for i,q in enumerate(sorted(screen(6,False,Counter()))):
        if i%50==0:print(i,q,stats,flush=True)
        check(q,stats)
    print('complete',stats)
