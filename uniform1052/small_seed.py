from replay import factor
from collections import Counter
def binary(a,q):
    stack=[2**a]
    R=Counter()
    while stack:
        x=stack.pop()
        for p,m in factor(x+1).items():
            if p==2:continue
            R[p]+=m
            if p!=q and R[p]==1:stack.append(p)
    return R
def seeds(cap):
    for a in range(1,cap):
        for q in binary(a,None):
            B=binary(a,q)
            d=B.pop(q)
            if d in (1,2) and all(v==1 for v in B.values()):yield a,q,d,set(B)
if __name__=='__main__':
    for s in seeds(20):print(s)

def verify():
    from ratio import fixed_end,core_screen,F,isqrt,lib
    for a,q,d,B in seeds(20):
        if d==2:
            if q==3:
                assert F(10,9)*F(6,5)*F(8,7)*F(12,11)<F(16,9)
            else:
                assert q==5 and {3,7,41}<=B
                assert F(26,25)*F(20,19)**4<F(32,25)
            continue
        C=q.bit_length()
        if q==7:
            assert {3,5,13}<=B
            # r cannot be 3 or 5
            r=7
        else:r=max(3,isqrt((2*q*q)//(2**C))+1)
        while core_screen(q,0,False,C,r):
            assert r<q,(a,q,r)
            if r not in B and lib['could_be_prime'](r):
                assert fixed_end(q,r) is None,(a,q,r,fixed_end(q,r))
            r+=1
        print('pass',a,q,r,flush=True)
if __name__=='__main__':verify()
