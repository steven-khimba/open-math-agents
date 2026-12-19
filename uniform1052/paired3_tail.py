"""Large entry deletion estimate, exact rational arithmetic."""
from pair_chain import F, isqrt, forest
from sympy import primerange, isprime
if not __debug__:raise RuntimeError('Assertions required')
Q=1<<19
def upper():
    forest()
    H=sum(F(1,j) for j in range(1,150))
    assert H<7
    rest=F(150,Q-1)
    assert rest+2*H/999+F(2,1000**2)<F(1,64)
    worst=(0,0)
    for p in primerange(7,1000):
        if 3*p**3<=4*Q:continue
        n=(3*p**3//(2*Q)).bit_length()+2
        y=max(p,isqrt(4*p*Q//3))
        t=rest+F(1,p*p)+F(1,y*y)+H/(y-1)
        m=0
        while n:
            m+=1
            if isprime(2*m*p-1):
                t+=F(1,m*p-1)
                n-=1
        worst=max(worst,(t,p))
    print('Q',Q,'peak',worst)
    assert worst[0]<F(1,64)
if __name__=='__main__':upper()
