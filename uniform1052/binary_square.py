"""Exclude net indegree two with one repeated origin and optional pair."""
from exact_core import check
from square import F,Counter,screen,gap

def test(pair):
    stats=Counter()
    bases=screen(6,pair,stats)
    assert stats['max prefix H'] < 2**41
    stats['bases']=len(bases)
    for q in sorted(bases):
        if not pair:
            check(q,stats)
            continue
        for h in range(2):
            C=0
            A=F(3**h,q*q)
            while A<=1:
                A*=2
                C+=1
            if pair:A*=F(4,3)
            if A>=2:
                stats['overshoot']+=1
                continue
            if q==3:
                assert not pair and C==4 and F(10,9)*F(6,5)*F(8,7)*F(12,11)<A
                stats['small']=1
                continue
            stats['searches']+=1
            banned={q}|({3,5} if pair else set())
            gap(q,(A,banned,int(pair)-h,C+2*int(pair)),stats)
    print('pair',pair,stats,flush=True)
if __name__=='__main__':
    test(False)
    test(True)
