"""Combine the reduction at 514 and the two exact tests for 577 with ordinary tests."""
from interval400 import check,B,paired
from central import central
def classify(D,t):
    if D==514 and t==(514,-1,1):
        # See factor-descent.md. Requires the prior bound D >= 513.
        return 'prior-257'
    if D==583 and t==(583,-1,1):
        # Dropping the condition at 11 enlarges the set of possible images.
        return 'split' if B.split(D,omit=(11,)) else None
    if D==577:
        if t==(1,-577,1):
            try:
                return 'paired' if paired.paired(t,577,(0,1),30,[1109,9041,9241]) else None
            finally:paired.V.qs=paired.qs
        B.T.primes=[577]
        assert 577 in B.T.curves(t)
        return 'central' if central(577)[0]>0 else None
    return check(D,t)
if __name__=='__main__':
    B.T.rank={}
    rows=[(D,t) for D,t in B.patterns(600) if D>=513]
    unresolved=[]
    for D,t in rows:
        result=classify(D,t)
        print('result',D,t,result,flush=True)
        if result is None:unresolved.append((D,t))
    print('coverage',len(rows),'unresolved',unresolved)
