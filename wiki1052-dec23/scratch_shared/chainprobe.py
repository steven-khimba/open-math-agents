from check_whole import *
def test(q,H,blocked=(),emin=2):
    @lru_cache(None)
    def score(x):
        if x>H:return 2/(x-1)
        p=base(x)
        if not p or (p==q and x<q**emin):return 0
        if p in blocked or p==q:return 1/x
        return 1/x+max([2/H]+[score(y) for y in range(2*x-1,H+1,2*x)])
    roots=[]
    for h in range(30):
        d=q**h
        for t in range(1,50):
            x=d*2**t-1
            if x>1 and score(x):roots.append((x,score(x)))
    print(q,emin,sum(y for x,y in roots),prod((1+y) for x,y in roots),sorted(roots)[:10])
for q in [3,5,7,11,13,17,19,23,29,31,37,41]:
    test(q,10000,[3],3)
