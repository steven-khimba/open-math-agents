"""Large fifth simple prime with 3, 5, 7, 13 already present."""
from fractions import Fraction as F
from check_four_simple import factor, primes, restricted_product, target

def goal(a,q):
    return target(a)/factor(q,1)

def check():
    N = 10**6
    bases = primes(N)
    base = F(1014618,10**6)
    assert restricted_product(bases,N,{})*factor(31,4)/factor(31) < base
    cap = F(10156221,10**7)
    reserve17 = F(10156034,10**7)
    reserve37 = F(10156157,10**7)
    assert restricted_product(bases,N,{29:(41,)}) < cap
    assert restricted_product(bases,N,{29:(41,),17:(89,149,251)}) < reserve17
    assert restricted_product(bases,N,{29:(41,),37:(31,179,401)}) < reserve37
    loss = factor(17,5)/factor(17,4)
    assert factor(251,3)/factor(251) < loss
    for p in bases:
        if p >= 109:
            break
        if all(any((p**e+1)%r == 0 for r in (3,5,7,13)) for e in (2,3)):
            assert (p**3+1)%5 or any((p**3+1)%r == 0 for r in (3,7,13))
    assert all((p*p+1)%13 or (p*p+1)%5 == 0
               for p in bases if p < 109 and p != 31)
    assert all((p**3+1)%13 or any((p**3+1)%r == 0 for r in (3,5,7))
               for p in bases if p < 43)
    assert (11**4+1)%13 and (11**5+1)%3 == 0
    assert factor(17,4) < factor(109)
    assert (43**2+1)%25 == 0
    assert all((p*p+1)%5 for p in bases if p<47 and p not in (17,23,37,43))
    assert base*factor(37)*factor(109) < goal(16,55000)
    assert base < goal(18,1021)

    for a,q,extra in ((22,50000,F(1)),(20,55000,factor(109,3))):
        limit = goal(a,q)
        assert base*factor(109)*extra < limit
        for p in (19,29,41):
            assert base*factor(31)*extra*factor(p,3)/factor(p) < limit
        for p in (89,149):
            assert cap*extra*factor(p,3)/factor(p) < limit
        assert reserve17*extra < limit
        for p,k in ((37,3),(179,2),(401,2)):
            assert cap*extra*loss*factor(p,k+1)/factor(p,k) < limit
        assert reserve37*extra*loss < limit

    for p in (11,19,29,41,59,61,71,79,89):
        assert base*factor(31)*factor(109,3)*factor(p,3)/factor(p) < goal(16,55000)

    limit = goal(24,10**8)
    for p in (19,29,41):
        assert base*factor(31)*factor(47)*factor(p,3)/factor(p) < limit
    for p in (89,149):
        assert cap*factor(223)*factor(p,3)/factor(p) < limit
    assert reserve17*factor(223) < limit
    for p,k in ((37,3),(179,2),(401,2)):
        assert cap*factor(223)*loss*factor(p,k+1)/factor(p,k) < limit
    assert reserve37*factor(223)*loss < limit
    for p in (11,19,29,41,59,61,71,79,89,101):
        assert base*factor(31)*factor(223)*factor(p,3)/factor(p) < goal(16,10**8)
    assert 11**2+1 == 2*61 and 19**2+1 == 2*181 and 29**2+1 == 2*421
    assert 31**2+1 == 2*13*37 and 41**2+1 == 2*29**2
    assert 59**2+1 == 2*1741 and 61**2+1 == 2*1861
    assert 89**2+1 == 2*17*233 and 149**2+1 == 2*17*653
    assert 251**2+1 == 2*17**2*109
    assert 179**2+1 == 2*37*433 and 401**2+1 == 2*37*41*53
    print("Five-simple large-q supplier bounds verified")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
