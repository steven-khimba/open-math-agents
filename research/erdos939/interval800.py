from interval400 import check,B,paired
def classify(D,t):
    if t==(1,-259,3):
        from triple777 import run
        return "triple" if run() else None
    if t==(2,-353,1):
        try:return 'paired' if paired.paired(t,353,(1,2),30,[3413,6301,18089]) else None
        finally:paired.V.qs=paired.qs
    if t[1:]==(-1,1):
        if B.rankzero(t):return 'rank'
        if D==706:return 'prior-353'
        return 'split' if B.split(D,omit=(11,13)) else None
    return check(D,t)
if __name__=='__main__':
    B.T.rank={}
    rows=[(D,t) for D,t in B.patterns(800) if D>=701]
    unresolved=[]
    for D,t in rows:
        result=classify(D,t)
        print('result',D,t,result,flush=True)
        if result is None:unresolved.append((D,t))
    print('coverage',len(rows),'unresolved',unresolved)
