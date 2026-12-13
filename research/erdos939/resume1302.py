import beyond as B
from math import prod
from ast import literal_eval
import sys
def mw(t,forced):
    b={2:5,3:2,5:1,7:1,11:1,13:1}
    return B.solve(t,forced,limit=113,bound=b)
def classify(D,t):
    if B.rankzero(t):return 'rank'
    if t[1:]==(-1,1):
        return 'split' if B.split(D) else None
    forced={2:0,**{p:i for i,u in enumerate(t) for p,v in B.primepowers(abs(u)) if p!=2}}
    return 'joint' if mw(t,forced) else None
if __name__=='__main__':
    B.T.rank={}
    B.mw=mw
    rows=[(D,t) for D,t in B.patterns(1302) if D>=1131]
    unresolved=[]
    for D,t in rows:
        result=classify(D,t)
        print('result',D,t,result,flush=True)
        if result is None:unresolved.append((D,t))
    print('coverage',len(rows),'unresolved',unresolved)
