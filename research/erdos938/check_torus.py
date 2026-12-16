"""Replay all residue, lifting and scaled coefficient tests in the two-coordinate proof."""
from torus import choices,good,families
from moments import mul,power
from slope import hermite,seek
from lift import check
from itertools import product
from collections import Counter

def audit():
    tally=Counter()
    for groups in families():
        for ds in product(*(list(choices(n)) for b,n in groups)):
            d=sum((len(b)-1)*a for (a,_),(b,n) in zip(ds,groups))
            if d<4:continue
            L=[1]
            for (b,n),(a,r) in zip(groups,ds):
                L=mul(L,power(b,r))
            if not good(L): continue
            if groups[0][1]==92:
                tally['single']+=1
                assert not seek(d)
            elif any(n==46 and a==0 and len(b)==2 for ((b,n),(a,r)) in zip(groups,ds)):
                tally['pure']+=1
                assert len(L)-1-24<=22
            else:
                assert d==4 and all(n==23 and a==1 for ((b,n),(a,r)) in zip(groups,ds))
                tally['four']+=1
    hermite()
    for groups in families():
        if not all(n==23 for b,n in groups):continue
        h=[1]
        for b,n in groups:h=mul(h,b)
        assert h==h[::-1] and len(h)==5
        rank=check(h)
        tally['quartics']+=1
        if rank is not None:
            assert rank==44
            tally['full_rank']+=1
    print(dict(tally))
    assert tally['full_rank']==13
if __name__=='__main__':audit()
