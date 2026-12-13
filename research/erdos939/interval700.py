"""Enumerate the interval 601 to 700, retaining every inconclusive result."""
from interval400 import check,B,paired
def classify(D,t):
    if t==(1,-641,1):
        try:
            return 'paired' if paired.paired(t,641,(0,1),30,[10457,12637,12689,20681]) else None
        finally:paired.V.qs=paired.qs
    if t[1:]==(-1,1):
        if B.rankzero(t):return 'rank'
        return 'split' if B.split(D,omit=tuple(p for p,v in B.primepowers(D) if p>=11)) else None
    return check(D,t)
if __name__=='__main__':
    B.T.rank={}
    rows=[(D,t) for D,t in B.patterns(700) if D>=601]
    unresolved=[]
    for D,t in rows:
        result=classify(D,t)
        print('result',D,t,result,flush=True)
        if result is None:unresolved.append((D,t))
    print('coverage',len(rows),'unresolved',unresolved)
