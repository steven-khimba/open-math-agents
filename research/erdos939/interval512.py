"""Reproduce the two intervals with the stronger tests at 337 and 377."""
import beyond as B
import paired
def check(D,t):
    if B.rankzero(t):return 'rank'
    if t[1:]==(-1,1):return 'split' if B.split(D) else None
    if t==(1,-337,1):
        try:
            ok=paired.paired(t,337,(0,1),limit=30,split=[5521,6217,6733])
        finally:paired.V.qs=paired.qs
        return 'paired' if ok else None
    if t==(1,-29,13):
        from triple377 import run
        return 'triple' if run() else None
    forced={2:0,**{p:i for i,u in enumerate(t) for p,v in B.primepowers(abs(u)) if p!=2}}
    return 'joint' if B.mw(t,forced) else None
if __name__=='__main__':
    B.T.rank={}
    rows=[(D,t) for D,t in B.patterns(512) if D>=401]
    unresolved=[]
    for D,t in rows:
        result=check(D,t)
        print('result',D,t,result,flush=True)
        if result is None:unresolved.append((D,t))
    print('coverage',len(rows),'unresolved',unresolved)
